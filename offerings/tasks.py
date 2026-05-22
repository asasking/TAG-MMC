from celery import shared_task
from .models import Offering, Transaction

@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def submit_offering(self, data):
    import uuid

    """
    Celery task to process offering submission.
    """
    try:
        # Simulate offering processing logic here
        # For example, you could save the offering to the database
        # or perform any necessary calculations.
        target_transaction = Transaction.objects.get(transaction_id=data['transaction_id'])
        target_transaction.update(
            transaction_status=data['transaction_status']
        )
        return "Offering submitted successfully!"
    except Exception as exc:
        # Log the exception and retry the task
        raise self.retry(exc=exc)