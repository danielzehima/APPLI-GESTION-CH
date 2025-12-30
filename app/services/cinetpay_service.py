import requests
import uuid
import os

class CinetPayService:

    API_URL = "https://api-checkout.cinetpay.com/v2/payment"
    API_KEY = os.getenv("144048148266b393b34e1b27.81058933")
    SITE_ID = os.getenv("5877442")

    @staticmethod
    def creer_paiement(montant, description, return_url, notify_url):
        reference = str(uuid.uuid4())

        payload = {
            "apikey": CinetPayService.API_KEY,
            "site_id": CinetPayService.SITE_ID,
            "transaction_id": reference,
            "amount": montant,
            "currency": "XOF",
            "description": description,
            "return_url": return_url,
            "notify_url": notify_url
        }

        response = requests.post(CinetPayService.API_URL, json=payload)
        data = response.json()

        if data.get("code") != "201":
            raise Exception("Erreur CinetPay")

        return {
            "reference": reference,
            "payment_url": data["data"]["payment_url"]
        }
@staticmethod
def verifier_transaction(transaction_id):
    payload = {
            "apikey": CinetPayService.API_KEY,
            "site_id": CinetPayService.SITE_ID,
            "transaction_id": transaction_id
        }

    response = requests.post(
            CinetPayService.VERIFY_URL,
            json=payload,
            timeout=10
        )

    data = response.json()

    if data.get("code") != "00":
        return None

    return data["data"]

    
