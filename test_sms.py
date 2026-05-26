import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MMC_MANAGEMENT.settings')

# 2. Boot up Django's registry
django.setup()

from django.conf import settings

sms_api_key = settings.SMS_API_KEY
sms_secret_key = settings.SMS_SECRET_KEY

def send_sms(phone_number, message):
    import requests
    from requests.auth import HTTPBasicAuth

    body = {
    "source_addr": "TAG-MMC",
    "schedule_time": "",
    "encoding": "0",
    "message": message,
    "recipients": [
        {
            "recipient_id": 1,
            "dest_addr": phone_number
        },
        {
            "recipient_id": 2,
            "dest_addr": phone_number
        }
    ]
    }

    username = sms_api_key
    password = sms_secret_key
    url = "https://apisms.beem.africa/v1/send"
    response = requests.post(url, json=body, auth=HTTPBasicAuth(username, password))


    # This is a placeholder function to simulate sending an SMS.
    # In a real implementation, you would integrate with an SMS gateway API.
    print(f"Sending SMS to {phone_number}: {message}")
    if response.status_code == 200:
        print("SMS sent successfully!")
    else:
        print("SMS sending failed. Status code:", response.status_code)
        print("Response:", response.text)

if __name__ == "__main__":
    # Ensure phone number is passed cleanly as a string to avoid dropping leading zeroes
    send_sms("255657330778", "Hello, this is a test SMS from MMC Management System.")