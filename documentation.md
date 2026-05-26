Generate Authorization Token

Generates JWT Authorization token required for accessing ClickPesa APIs

code 
import requests

url = "https://api.clickpesa.com/third-parties/generate-token"

headers = {
    "client-id": "<client-id>",
    "api-key": "<api-key>"
}

response = requests.post(url, headers=headers)

print(response.text)

sample responce
{
  "success": true,
  "token": "Bearer token"
}
# preview the ussd push status
Preview USSD-PUSH request

Validates push details like phone number, amount, order-reference and verifies payment channels availability

 codes 

 import requests

url = "https://api.clickpesa.com/third-parties/payments/preview-ussd-push-request"

payload = {
    "amount": "<string>",
    "orderReference": "<string>",
    "phoneNumber": "<string>",
    "fetchSenderDetails": False,
    "checksum": "<string>"
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.text)

sample responce(200 ok)
{
  "activeMethods": [
    {
      "name": "<string>",
      "fee": 123,
      "message": 123
    }
  ],
  "sender": {
    "accountName": "Mathayo John",
    "accountNumber": "255712345678",
    "accountProvider": "TIGO-PESA"
  }
}

initiate ussd push requests 
Initiate USSD-PUSH request

Sends the USSD-PUSH request to customer’s mobile device for payment authorization


codes 

import requests

url = "https://api.clickpesa.com/third-parties/payments/initiate-ussd-push-request"

payload = {
    "amount": "<string>",
    "orderReference": "<string>",
    "phoneNumber": "<string>",
    "checksum": "<string>"
}
headers = {
    "Authorization": "Bearer <token>",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.text)

sample responce 
for a 200 status
{
  "id": "<string>",
  "channel": "<string>",
  "orderReference": "<string>",
  "collectedAmount": "<string>",
  "collectedCurrency": "<string>",
  "createdAt": "2023-11-07T05:31:56Z",
  "clientId": "<string>"
}