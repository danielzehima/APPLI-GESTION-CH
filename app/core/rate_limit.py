import time
from flask import abort, request

from app.core.security import verifier_webhook_secret
from app.routes import paiement
from app.services.paiement_service import PaiementService

_REQUESTS = {}

def rate_limit(key, limit=10, window=60):
    """
    limit = requêtes max
    window = secondes
    """
    now = time.time()
    window_start = now - window

    history = _REQUESTS.get(key, [])
    history = [t for t in history if t > window_start]

    if len(history) >= limit:
        abort(429)

    history.append(now)
    _REQUESTS[key] = history
