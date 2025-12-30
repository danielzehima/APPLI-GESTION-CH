from flask import Blueprint, jsonify, redirect, request, url_for, flash
from app.services.paiement_service import PaiementService
from flask_login import login_required, current_user
from app.services.devis_service import DevisService, PermissionError
from app.models import Devis

paiement_bp = Blueprint(
    "paiement",
    __name__,
    url_prefix="/paiement"
)

@paiement_bp.route("/initier/<int:devis_id>/<string:methode>")
def initier(devis_id, methode):
    try:
        PaiementService.initier_paiement(devis_id, methode)
        flash("Paiement initié avec succès", "success")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("devis.liste_devis"))

@paiement_bp.route("/confirmer/<string:reference>")
def confirmer(reference):
    try:
        PaiementService.confirmer_paiement(reference)
        flash("Paiement confirmé", "success")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("devis.liste_devis"))



@paiement_bp.route("/payer/<int:devis_id>")
@login_required
def payer(devis_id):
    devis = Devis.query.get_or_404(devis_id)
    url = PaiementService.initier_paiement(devis, current_user)
    return redirect(url)


@paiement_bp.route("/webhook/cinetpay", methods=["POST"])
def webhook_cinetpay():
    payload = request.get_json(silent=True) or {}

    PaiementService.traiter_webhook_cinetpay(payload)

    return jsonify({"status": "received"}), 200

