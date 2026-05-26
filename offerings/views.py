from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .forms import OfferingForm
import uuid

from .models import Transaction


@login_required
@require_http_methods(["GET", "POST"])
def submit_offering(request):
    sender_phone_number  = request.GET.get('phone_number', '000000000')
    if request.method == 'POST':
        form = OfferingForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']
            sender_phone_number = form.cleaned_data.get('sender_phone_number', sender_phone_number)
            
            offering = form.save(commit=False)
            offering.believer = request.user
            offering.save()
            order_reference = str(uuid.uuid4())
            Transaction.objects.create(
                believer=request.user,
                amount=offering.amount,
                date=offering.date,
                transaction_id=order_reference,
                sender_phone_number = sender_phone_number,
                transaction_status='pending',
            )
            amount = str(amount)
            # build the payload for the clickpesa task , 
            payload = {
                "amount": amount,
                "orderReference": order_reference,
                "phoneNumber": sender_phone_number,
                "fetchSenderDetails": True,
            }
            messages.success(request, 'Sadaka yako imewasilishwa kwa mafanikio!')
            return redirect('core:home')