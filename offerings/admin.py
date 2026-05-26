from django.contrib import admin
from . models import OfferingCategory, Offering, Transaction
# Register your models here.

admin.site.register(OfferingCategory)
admin.site.register(Offering)
admin.site.register(Transaction)