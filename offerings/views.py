from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .forms import OfferingForm
import uuid

from .models import Transaction


from .tasks import submit_mobile_offering

@login_required
@require_http_methods(["GET", "POST"])
def submit_offering(request):
    if request.method == 'POST':
        form = OfferingForm(request.POST)
        payment_method = request.POST.get('payment_method')
        sender_phone_number = request.POST.get('phone_number', '').strip()
        
        # Format phone number: 07xxx -> 2557xxx
        if payment_method == 'mobile':
            if sender_phone_number.startswith('0'):
                sender_phone_number = '255' + sender_phone_number[1:]
        else:
            sender_phone_number = '000000000'

        if form.is_valid():
            offering = form.save(commit=False)
            offering.believer = request.user
            offering.payment_method = payment_method
            if payment_method == 'bank':
                offering.bank_name = request.POST.get('bank_name')
            
            # Initial status is 'inprogress' as per model default, 
            # but we want it to eventually be 'processing' for mobile
            offering.save()
            
            order_reference = str(uuid.uuid4()).replace('-', '').upper()[:20]  # Generate a unique order reference
            transaction = Transaction.objects.create(
                offering=offering,
                transaction_id=order_reference,
                sender_phone_number=sender_phone_number,
                transaction_status='pending',
            )
            
            if payment_method == 'mobile':
                # Trigger Celery task
                payload = {
                    'amount': str(int(offering.amount)), # ClickPesa might expect string/int
                    'orderReference': order_reference,
                    'phoneNumber': sender_phone_number,
                    'transaction_id': transaction.transaction_id,
                }
                submit_mobile_offering.delay(payload)
                messages.success(request, 'Ombi la malipo limetumwa kwenye simu yako. Tafadhali kamilisha malipo.')
            else:
                messages.success(request, 'Sadaka yako imewasilishwa kwa mafanikio!')
            
            return redirect('core:home')
        else:
            messages.error(request, 'Kuna makosa kwenye fomu yako. Tafadhali jaribu tena.')
            return redirect('core:home')
    
    return redirect('core:home')

