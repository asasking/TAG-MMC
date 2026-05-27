from django.core.cache import cache
from django.conf import settings

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def get_login_attempts_cache_key(ip):
    return f'login_attempts_{ip}'

def increment_login_attempts(request):
    ip = get_client_ip(request)
    key = get_login_attempts_cache_key(ip)
    attempts = cache.get(key, 0)
    cache.set(key, attempts + 1, 1800)  # 30 minutes lockout

def reset_login_attempts(request):
    ip = get_client_ip(request)
    key = get_login_attempts_cache_key(ip)
    cache.delete(key)

def is_locked_out(request):
    ip = get_client_ip(request)
    key = get_login_attempts_cache_key(ip)
    attempts = cache.get(key, 0)
    return attempts >= 3  # Failure limit of 3 attempts
