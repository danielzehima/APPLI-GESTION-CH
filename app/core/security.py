from flask import abort, request
from app.routes import paiement
from app.services.paiement_service import PaiementService
from config import Config
from app.core.rate_limit import rate_limit

def verifier_webhook_secret(request):
    secret = request.headers.get("X/webhook/cinetpay/9f4d7c2a-secret")

    if secret != Config.CINETPAY_WEBHOOK_SECRET:
        abort(403)

@paiement.route("/webhook/cinetpay", methods=["POST"])
def webhook_cinetpay():
    rate_limit(request.remote_addr)

    verifier_webhook_secret(request)
    PaiementService.traiter_webhook_cinetpay(request.json)

    return "", 200
