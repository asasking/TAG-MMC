from celery import shared_task
from .models import Offering, Transaction
import requests
import hmac
import hashlib
import json
from django.conf import settings

def generate_checksum(payload, secret_key):
    """
    Generates a checksum for ClickPesa API requests.
    Canonicalizes by sorting keys alphabetically and using compact JSON.
    """
    # Exclude checksum from the payload if it's there
    data_to_hash = {k: v for k, v in payload.items() if k not in ['checksum', 'checksumMethod']}
    
    # Sort keys alphabetically
    sorted_payload = {k: data_to_hash[k] for k in sorted(data_to_hash.keys())}
    
    # Create compact JSON string (no whitespace)
    json_payload = json.dumps(sorted_payload, separators=(',', ':'))
    
    # Generate HMAC-SHA256 hex digest
    return hmac.new(secret_key.encode(), json_payload.encode(), hashlib.sha256).hexdigest()


def authorize():
    url = "https://api.clickpesa.com/third-parties/generate-token"
    headers = {
        "client-id": settings.CLICKPESA_CLIENT_ID,
        "api-key": settings.CLICKPESA_API_KEY
    }
    try:
        response = requests.post(url, headers=headers)
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass
    return None


@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def submit_mobile_offering(self, payload):
    """
    Celery task to process mobile offering submission.
    """
    try:
        transaction_id = payload.get('transaction_id')
        transaction = Transaction.objects.get(transaction_id=transaction_id)
        offering = transaction.offering

        # Get authorization token
        auth_data = authorize()
        if not auth_data or not auth_data.get('success'):
            raise Exception("Failed to authorize with ClickPesa")

        token = auth_data.get('token')
        headers = {
            "Authorization": f"Bearer {token}" if not token.startswith('Bearer') else token,
            "Content-Type": "application/json"
        }

        # Prepare base payload for ClickPesa
        clickpesa_payload = {
            "amount": payload['amount'],
            "currency": "TZS",
            "orderReference": payload['orderReference'],
            "phoneNumber": payload['phoneNumber'],
        }
        
        # Add checksum (assuming API Key is used as secret if not specified otherwise)
        # Usually ClickPesa provides a specific Checksum Key, but we'll use API Key as fallback
        checksum = generate_checksum(clickpesa_payload, settings.CLICKPESA_API_KEY)
        clickpesa_payload['checksum'] = checksum

        # 1. Preview USSD Push Request
        preview_url = "https://api.clickpesa.com/third-parties/payments/preview-ussd-push-request"
        preview_payload = clickpesa_payload.copy()
        preview_payload['fetchSenderDetails'] = True
        
        # Recalculate checksum for preview because fetchSenderDetails was added
        preview_payload['checksum'] = generate_checksum(preview_payload, settings.CLICKPESA_API_KEY)
        
        preview_response = requests.post(preview_url, json=preview_payload, headers=headers)
        
        if preview_response.status_code == 200:
            # 2. Initiate USSD Push Request
            initiate_url = "https://api.clickpesa.com/third-parties/payments/initiate-ussd-push-request"
            
            # Recalculate checksum for initiate if needed (but it should be same as initial if fields are same)
            initiate_response = requests.post(initiate_url, json=clickpesa_payload, headers=headers)
            
            if initiate_response.status_code == 200:
                # Update status to processing
                transaction.transaction_status = 'processing'
                transaction.save()
                
                offering.complition_status = 'processing'
                offering.save()
            else:
                transaction.transaction_status = 'failed'
                transaction.save()
                raise Exception(f"Initiate failed: {initiate_response.text}")
        else:
            transaction.transaction_status = 'failed'
            transaction.save()
            raise Exception(f"Preview failed: {preview_response.text}")


    except Transaction.DoesNotExist:
        pass # Log error
    except Exception as exc:
        raise self.retry(exc=exc)

@shared_task
def submit_bank_offering(offering_id):
    """
    Celery task to process bank offering submission.
    For now, it just simulates processing and updates the status.
    """
    try:
        offering = Offering.objects.get(id=offering_id)
        # Simulate some processing logic here (e.g., verifying bank details)
        
        # Update status to completed after processing
        offering.complition_status = 'completed'
        offering.save()
    except Offering.DoesNotExist:
        pass # Log error