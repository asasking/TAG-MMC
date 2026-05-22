from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from core.models import BelieverPhonenumber
from .tasks import send_sms_task
import logging

logger = logging.getLogger(__name__)

@require_http_methods(["POST"])
def send_sms_view(request):
    """
    View to handle sending SMS to filtered groups of believers.
    Expected POST parameters:
    - 'to': list of categories ('all', 'ushers', 'assistant_pastors')
    - 'message': the message content
    """
    recipient_categories = request.POST.getlist('to')
    message_content = request.POST.get('message')
    
    if not recipient_categories or not message_content:
        messages.error(request, 'Tafadhali chagua wapokeaji na uandike ujumbe.')
        return redirect(request.META.get('HTTP_REFERER', 'core:home'))

    phone_numbers = set()
    
    # Filtering logic based on categories
    if 'all' in recipient_categories:
        numbers = BelieverPhonenumber.objects.values_list('phone_number', flat=True)
        phone_numbers.update(numbers)
    else:
        if 'ushers' in recipient_categories or 'urshes' in recipient_categories:
            # Note: related_name in core/models.py is 'ursher'
            numbers = BelieverPhonenumber.objects.filter(
                believer__ursher__isnull=False
            ).values_list('phone_number', flat=True)
            phone_numbers.update(numbers)
            
        if 'assistant_pastors' in recipient_categories:
            # Note: related_name in core/models.py is 'assistant_pastors'
            numbers = BelieverPhonenumber.objects.filter(
                believer__assistant_pastors__isnull=False
            ).values_list('phone_number', flat=True)
            phone_numbers.update(numbers)

    if not phone_numbers:
        messages.warning(request, 'Hakuna namba za simu zilizopatikana kwa makundi uliyochagua.')
        return redirect(request.META.get('HTTP_REFERER', 'core:home'))

    # Build recipients list for Beem Africa API
    recipients = []
    for i, phone in enumerate(phone_numbers):
        # Basic formatting for Tanzanian numbers: ensure they start with 255
        formatted_phone = str(phone).strip()
        if formatted_phone.startswith('0'):
            formatted_phone = '255' + formatted_phone[1:]
        elif not formatted_phone.startswith('255') and len(formatted_phone) == 9:
             formatted_phone = '255' + formatted_phone
             
        recipients.append({
            "recipient_id": i,
            "dest_addr": formatted_phone
        })

    sms_data = {
        "source_addr": "INFO",
        "encoding": 0,
        "message": message_content,
        "recipients": recipients
    }

    try:
        send_sms_task.delay(sms_data)
        messages.success(request, f'Ujumbe umeratibiwa kutumwa kwa watu {len(phone_numbers)}.')
    except Exception as e:
        logger.error(f"Failed to queue SMS task: {e}")
        messages.error(request, 'Imeshindwa kuanzisha mchakato wa kutuma SMS.')

    return redirect(request.META.get('HTTP_REFERER', 'core:home'))