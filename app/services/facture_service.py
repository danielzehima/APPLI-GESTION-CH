from app.extensions import db
from app.models import Facture
from datetime import datetime,UTC
from app.extensions import db
from app.models import Facture
from app.models import LigneDevis, LigneFacture

class FactureService:

    @staticmethod
    def generer_numero_facture(entreprise_id):
        date = datetime.now(UTC).strftime("%Y%m")
        return f"FAC-{entreprise_id}-{date}"

    @staticmethod
    def creer_facture_depuis_devis(devis):
        numero = FactureService.generer_numero_facture(devis.entreprise_id)

        facture = Facture(
            numero=numero,
            devis_id=devis.id,
            entreprise_id=devis.entreprise_id,
            montant=devis.montant
        )

        db.session.add(facture)
        db.session.commit()

    @staticmethod
    def generer_numero_facture(entreprise_id):
        annee = datetime.now(UTC).year

        derniere = (
            Facture.query
            .filter_by(entreprise_id=entreprise_id, annee=annee)
            .order_by(Facture.compteur.desc())
            .first()
        )

        prochain_compteur = 1
        if derniere:
            prochain_compteur = derniere.compteur + 1

        numero = f"FAC-{entreprise_id}-{annee}-{prochain_compteur:04d}"

        return numero, annee, prochain_compteur

    @staticmethod
    def creer_facture_depuis_devis(devis):
        numero, annee, compteur = FactureService.generer_numero_facture(devis.entreprise_id)

        from app.services.devis_service import DevisService

        totaux = DevisService.calculer_totaux(devis)

        facture = Facture(
            numero=numero,
            devis_id=devis.id,
            entreprise_id=devis.entreprise_id,
            montant=totaux["total_ttc"],  # ✅ calcul métier
            annee=annee,
            compteur=compteur
        )
        lignes_devis = LigneDevis.query.filter_by(devis_id=devis.id).all()

        for ld in lignes_devis:
            lf = LigneFacture(
                facture_id=facture.id,
                description=ld.description,
                quantite=ld.quantite,
                prix_unitaire=ld.prix_unitaire,
                tva=ld.tva
            )
            db.session.add(lf)

        db.session.commit()
        db.session.add(facture)
        db.session.commit() 

        return facture
    



    