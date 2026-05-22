from django.db import models

# Create your models here.
class TextMessage(models.Model):
    slug = models.SlugField(unique=True,
                            max_length=255)
    sender = models.CharField(max_length=20)
    recipient = models.CharField(max_length=20)
    message = models.TextField()
    send_status = models.CharField(max_length=20, default='pending')
    delivery_status = models.CharField(max_length=20, default='pending')
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
            verbose_name = 'Text Message'
            verbose_name_plural = 'Text Messages'
    def __str__(self):
        return f'Message from {self.sender} to {self.recipient} at {self.timestamp}'
    
class WhatsappMessage(models.Model):
    slug = models.SlugField(unique=True,
                            max_length=255)
    sender = models.CharField(max_length=20)
    recipient = models.CharField(max_length=20)
    message = models.TextField()
    send_status = models.CharField(max_length=20, default='pending')
    delivery_status = models.CharField(max_length=20, default='pending')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'WhatsApp Message from {self.sender} to {self.recipient} at {self.timestamp}'
    class Meta:
            verbose_name = 'WhatsApp Message'
            verbose_name_plural = 'WhatsApp Messages'