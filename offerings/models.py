from django.db import models
from core.models import Believer

class OfferingCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True,
                                   max_length=500)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
BANKING_OPTIONS = [
    ('NMB', 'NMB Bank'),
    ('CRDB', 'CRDB Bank'),
    ('NBC', 'NBC Bank'),
    
]

# Create your models here.
class Offering(models.Model):
    category = models.ForeignKey(OfferingCategory, on_delete=models.CASCADE)
    believer = models.ForeignKey(Believer, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)
    description = models.TextField(max_length=100, blank=True)
    payment_method = models.CharField(max_length=20, choices=[('mobile', 'Mobile Money'), ('bank', 'Bank')], default='mobile')
    bank_name = models.CharField(max_length=50, choices=BANKING_OPTIONS, blank=True, null=True)
    complition_status = models.CharField(max_length=10, default="inprogress")

    def __str__(self):
        return f"{self.believer} - {self.amount}"
    
class Transaction(models.Model):
    offering = models.ForeignKey(Offering, on_delete=models.SET_NULL, null=True)
    sender_phone_number = models.CharField(max_length=12, blank=False, null=False, default="000000000")
    transaction_id = models.CharField(max_length=100, unique=True)
    date = models.DateTimeField(auto_now_add=True)
    transaction_status = models.CharField(max_length=50)

    def __str__(self):
        return f"Transaction {self.transaction_id} for {self.offering}"