from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import OfferingForm

@login_required
def submit_offering(request):
    if request.method == 'POST':
        form = OfferingForm(request.POST)
        if form.is_valid():
            offering = form.save(commit=False)
            offering.believer = request.user
            offering.save()
            messages.success(request, 'Sadaka yako imewasilishwa kwa mafanikio!')
            return redirect('core:home')