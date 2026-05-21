from django.db import models
from django.contrib.auth.models import(
     AbstractUser, BaseUserManager, PermissionsMixin
)
# Create your models here.
class BelieverManager(BaseUserManager):

    # Add any additional fields you want for the Believer model
    def _create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username field must be set')
        first_name = extra_fields.get('first_name', '')
        last_name = extra_fields.get('last_name', '')
        gender = extra_fields.get('gender', '')
        user = self.model(username=username, first_name=first_name, last_name=last_name, gender=gender, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_user(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(username, password, **extra_fields)
    
    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self._create_user(username, password, **extra_fields)

class Believer(AbstractUser, PermissionsMixin):   
    objects = BelieverManager()
    username = models.CharField(max_length=150, unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    gender = models.CharField(max_length=10, choices=[('M', 'Male'), ('F', 'Female')])
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Believer'
        verbose_name_plural = 'Believers'

class BelieverPhonenumber(models.Model):
    believer = models.ForeignKey(
        Believer,
        on_delete=models.CASCADE,
        related_name='phone_numbers')
    phone_number = models.CharField(max_length=20,
                                    unique=True)

    def __str__(self):
        return f'{self.phone_number}  - {self.believer.username}  '
    
class BelieverWhatsappPhonenumber(models.Model):
    believer = models.ForeignKey(
        Believer,
        on_delete=models.CASCADE,
        related_name='whatsapp_phone_numbers')
    whatsapp_phone_number = models.CharField(max_length=20,
                                    unique=True)

    def __str__(self):
        return f'{self.whatsapp_phone_number}  - {self.believer.username}  '
    
class AssistantPastor(models.Model):
    believer = models.ForeignKey(
        Believer,
        on_delete=models.CASCADE,
        related_name='assistant_pastors')
    
    def __str__(self):
        return f'{self.believer.username}  '
    
class Ursher(models.Model):
    believer = models.ForeignKey(
        Believer,
        on_delete=models.CASCADE,
        related_name='ursher')
    
    def __str__(self):
        return f'{self.believer.username}  '
    
    
    
