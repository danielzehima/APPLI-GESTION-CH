from app.extensions import db
from app.models import Paiement, Devis
from app.routes import devis
from app.services.cinetpay_service import CinetPayService
from app.services.permissions import PermissionError
from app.services.facture_service import FactureService

class PaiementService:

    @staticmethod
    def initier_paiement(devis, user):
        if devis.entreprise_id != user.entreprise_id:
            raise PermissionError("Entreprise invalide")

        if devis.etat != "envoye":
            raise ValueError("Le devis n'est pas payable")

        cinetpay = CinetPayService.creer_paiement(
            montant=devis.montant,
            description=f"Paiement devis #{devis.id}",
            return_url="https://tonsite.com/paiement/success",
            notify_url="https://tonsite.com/webhook/cinetpay"
        )

        paiement = Paiement(
            reference=cinetpay["reference"],
            montant=devis.montant,
            devis_id=devis.id,
            entreprise_id=user.entreprise_id
        )

        db.session.add(paiement)
        db.session.commit()

        return cinetpay["payment_url"]
 
 
@staticmethod
def confirmer_paiement(reference):
    paiement = Paiement.query.filter_by(reference=reference).first()

    if paiement.statut == "confirme":
        devis.etat = "paye"

    FactureService.creer_facture_depuis_devis(devis)

    

# après paiement confirmé


@staticmethod
def traiter_webhook_cinetpay(payload):
    transaction_id = payload.get("transaction_id")

    if not transaction_id:
        return

    paiement = Paiement.query.filter_by(reference=transaction_id).first()
    if not paiement:
        return

        # 🔒 Idempotence : déjà confirmé → on sort
    if paiement.statut == "confirme":
        return

        # 🔐 Vérification OFFICIELLE CinetPay
    verification = CinetPayService.verifier_transaction(transaction_id)
    if not verification:
        return

    if verification["status"] != "ACCEPTED":
        paiement.statut = "refuse"
        db.session.commit()
        return

    # 🔐 Vérification montant
    if float(verification["amount"]) != paiement.montant:
        paiement.statut = "suspicion"
        db.session.commit()
        return

     
    paiement.statut = "confirme"

    devis = Devis.query.get(paiement.devis_id)
    devis.etat = "paye"

    db.session.commit()
        


  



   