from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from .forms import LoginForm, RegisterForm
from .models import Believer

# ============================================================
# AUTHENTICATION VIEWS
# ============================================================

@require_http_methods(["GET", "POST"])
def login_view(request):
    """Handle user login"""
    # Redirect if already authenticated
    if request.user.is_authenticated:
        return redirect('core:home')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            # Redirect to next page or home
            next_page = request.GET.get('next', 'core:home')
            return redirect(next_page)
        else:
            # Form errors are handled in the form
            for error in form.non_field_errors():
                messages.error(request, error)
    else:
        form = LoginForm()

    context = {
        'form': form,
        'page_title': 'Ingia',
    }
    return render(request, 'auth/login.html', context)


@require_http_methods(["GET", "POST"])
def register_view(request):
    """Handle user registration"""
    # Redirect if already authenticated
    if request.user.is_authenticated:
        return redirect('core:home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Automatically log in the user after registration
            login(request, user)
            messages.success(request, 'Karibu! Akaunti yako imefungulwa.')
            return redirect('core:home')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()

    context = {
        'form': form,
        'page_title': 'Jisajili',
    }
    return render(request, 'auth/register.html', context)


@login_required(login_url='core:login')
def logout_view(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'Umefungua kwa kutoka.')
    return redirect('core:login')


# ============================================================
# PROTECTED VIEWS
# ============================================================

@login_required(login_url='core:login')
def home(request):
    """Dashboard - requires authentication"""
    context = {
        'user': request.user,
    }
    return render(request, 'home.html', context)


@login_required(login_url='core:login')
def profile_view(request):
    """User profile view"""
    context = {
        'page_title': 'Akaunti Yangu',
    }
    return render(request, 'profile.html', context)


def about_view(request):
    """About page"""
    context = {
        'page_title': 'Kuhusu Sisi',
    }
    return render(request, 'about.html', context)


def services_view(request):
    """Services page"""
    context = {
        'page_title': 'Huduma zetu',
    }
    return render(request, 'services.html', context)