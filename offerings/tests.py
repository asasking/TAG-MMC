from django.test import TestCase, Client
from django.urls import reverse
from .models import Offering, OfferingCategory, Transaction
from core.models import Believer
from unittest.mock import patch
import uuid

class OfferingSubmissionTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = Believer.objects.create_user(
            username='testuser', 
            password='testpassword',
            first_name='Test',
            last_name='User'
        )
        self.client.login(username='testuser', password='testpassword')
        self.category = OfferingCategory.objects.create(name='Tithe')

    @patch('offerings.views.submit_mobile_offering.delay')
    def test_submit_mobile_offering_phone_formatting(self, mock_task):
        url = reverse('offerings:submit_offering')
        data = {
            'category': self.category.id,
            'amount': 1000,
            'payment_method': 'mobile',
            'phone_number': '0712345678',
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, 302)
        
        # Check transaction
        transaction = Transaction.objects.first()
        self.assertEqual(transaction.sender_phone_number, '255712345678')
        
        # Check task call
        mock_task.assert_called_once()
        payload = mock_task.call_args[0][0]
        self.assertEqual(payload['phoneNumber'], '255712345678')
        self.assertEqual(payload['amount'], '1000')

    @patch('offerings.views.submit_mobile_offering.delay')
    def test_submit_bank_offering(self, mock_task):
        url = reverse('offerings:submit_offering')
        data = {
            'category': self.category.id,
            'amount': 5000,
            'payment_method': 'bank',
            'bank_name': 'NMB',
        }
        response = self.client.post(url, data)
        
        self.assertEqual(response.status_code, 302)
        
        # Check offering
        offering = Offering.objects.first()
        self.assertEqual(offering.payment_method, 'bank')
        self.assertEqual(offering.bank_name, 'NMB')
        
        # Check task not called
        mock_task.assert_not_called()
