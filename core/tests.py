from django.test import TestCase, Client
from django.urls import reverse
from core.models import Believer, BelieverPhonenumber

class RegistrationTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.register_url = reverse('core:register')

    def test_registration_with_phone_number(self):
        data = {
            'username': 'testuser',
            'first_name': 'Test',
            'last_name': 'User',
            'gender': 'M',
            'phone_number': '0712345678',
            'password1': 'testpassword123',
            'password2': 'testpassword123',
        }
        response = self.client.post(self.register_url, data)
        
        # Check if registration was successful (redirect to home)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('core:home'))
        
        # Verify user was created
        user = Believer.objects.get(username='testuser')
        self.assertIsNotNone(user)
        
        # Verify phone number was created
        phone = BelieverPhonenumber.objects.get(believer=user)
        self.assertEqual(phone.phone_number, '0712345678')

    def test_registration_missing_phone_number(self):
        data = {
            'username': 'testuser2',
            'first_name': 'Test',
            'last_name': 'User',
            'gender': 'M',
            'password1': 'testpassword123',
            'password2': 'testpassword123',
        }
        response = self.client.post(self.register_url, data)
        
        # Should stay on register page with errors
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'phone_number', 'This field is required.')

    def test_registration_duplicate_phone_number(self):
        # Create a user with a phone number first
        user1 = Believer.objects.create_user(username='user1', password='password123')
        BelieverPhonenumber.objects.create(believer=user1, phone_number='0712345678')
        
        data = {
            'username': 'user2',
            'first_name': 'Test',
            'last_name': 'User',
            'gender': 'M',
            'phone_number': '0712345678', # Duplicate
            'password1': 'testpassword123',
            'password2': 'testpassword123',
        }
        response = self.client.post(self.register_url, data)
        
        # Should stay on register page with errors
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'phone_number', 'Namba hii ya simu tayari imeshasajiliwa.')
