import requests
from requests.auth import HTTPBasicAuth
from django.conf import settings
from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def send_sms_task(self, data):
    """
    Celery task to send SMS via Beem Africa API.
    """
    url = "https://apisms.beem.africa/v1/send"
    
    username = settings.SMS_API_KEY
    password = settings.SMS_SECRET_KEY

    try:
        response = requests.post(
            url, 
            json=data, 
            auth=HTTPBasicAuth(username, password),
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as exc:
        logger.error(f"Error sending SMS: {exc}")
        # Retry the task in case of network issues
        raise self.retry(exc=exc)


