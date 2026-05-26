from django import template
from offerings.models import OfferingCategory, BANKING_OPTIONS

register = template.Library()

@register.simple_tag
def get_active_offering_categories():
    return OfferingCategory.objects.filter(is_active=True).order_by('name')

@register.simple_tag
def get_banking_options():
    return BANKING_OPTIONS
