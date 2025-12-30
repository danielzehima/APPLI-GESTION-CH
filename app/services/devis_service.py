from app.extensions import db
from app.models import Devis
from datetime import datetime
from app.services.calcul_service import CalculService
from app.models import LigneDevis

class DevisService:

    @staticmethod
    def peut_payer(devis, user):
        """
        Vérifie si un utilisateur a le droit de payer un devis
        """
        if devis.etat != "envoye":
            return False

        if user.role == "admin":
            return True

        if devis.user_id == user.id:
            return True

        return False

    @staticmethod
    def valider_paiement(devis_id, user):
        """
        Règle métier : paiement autorisé ou non
        """
        devis = Devis.query.get_or_404(devis_id)

        if not DevisService.peut_payer(devis, user):
            raise PermissionError("Vous n'avez pas le droit de payer ce devis")

        devis.etat = "paye"
        db.session.commit()

        return devis

    @staticmethod
    def creer_devis(client, montant, description=None):
        """
        Créer un nouveau devis
        """
        if montant <= 0:
            raise ValueError("Le montant doit être supérieur à zéro")

        devis = Devis(
            client=client,
            montant=montant,
            description=description,
            etat="brouillon",
            date_creation=datetime.utcnow()
        )

        db.session.add(devis)
        db.session.commit()

        return devis

    @staticmethod
    def modifier_devis(devis_id, client=None, montant=None, description=None):
        """
        Modifier un devis tant qu'il n'est pas payé
        """
        devis = Devis.query.get_or_404(devis_id)

        if devis.etat == "paye":
            raise ValueError("Un devis payé ne peut plus être modifié")

        if client is not None:
            devis.client = client

        if montant is not None:
            if montant <= 0:
                raise ValueError("Montant invalide")
            devis.montant = montant

        if description is not None:
            devis.description = description

        db.session.commit

    @staticmethod
    def _verifier_acces_entreprise(devis, user):
        if devis.entreprise_id != user.entreprise_id:
            raise PermissionError(
                "Accès interdit : devis d'une autre entreprise"
            )

    @staticmethod
    def peut_payer(devis, user):
        """
        Règles métier SaaS
        """
        DevisService._verifier_acces_entreprise(devis, user)

        if devis.etat != "envoye":
            return False

        if user.role == "admin":
            return True

        if devis.user_id == user.id:
            return True

        return False

    @staticmethod
    def payer_devis(devis_id, user):
        devis = Devis.query.get_or_404(devis_id)

        DevisService._verifier_acces_entreprise(devis, user)

        if not DevisService.peut_payer(devis, user):
            raise PermissionError("Vous ne pouvez pas payer ce devis")

        devis.etat = "paye"
        db.session.commit()

        return devis
    @staticmethod
    def calculer_totaux(devis):
        lignes = LigneDevis.query.filter_by(devis_id=devis.id).all()
        return CalculService.total_document(lignes)




class PermissionError(Exception):
    pass



    