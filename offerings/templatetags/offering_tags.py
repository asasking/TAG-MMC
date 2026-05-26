from django import template
from offerings.models import OfferingCategory

register = template.Library()

@register.simple_tag
def get_active_offering_categories():
    return OfferingCategory.objects.filter(is_active=True).order_by('name')
