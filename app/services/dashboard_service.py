from app.models import Devis, Facture
from sqlalchemy import extract, func
from datetime import datetime


class DashboardService:

    @staticmethod
    def stats_entreprise(entreprise_id):
        total_devis = Devis.query.filter_by(
            entreprise_id=entreprise_id
        ).count()
        total_factures = Facture.query.filter_by(
            entreprise_id=entreprise_id
         ).count()

        chiffre_affaires = (
            Facture.query
            .with_entities(func.sum(Facture.montant))
            .filter_by(entreprise_id=entreprise_id)
            .scalar()
        ) or 0

        return {
            "total_devis": total_devis,
             "total_factures": total_factures,
            "chiffre_affaires": chiffre_affaires
        }

    @staticmethod
    def chiffre_affaires_par_mois(entreprise_id, annee=None):
        if not annee:
            annee = datetime.utcnow().year

        results = (
            Facture.query
            .with_entities(
                extract("month", Facture.date_emission).label("mois"),
                func.sum(Facture.montant).label("total")
            )
            .filter(
                Facture.entreprise_id == entreprise_id,
                extract("year", Facture.date_emission) == annee
            )
            .group_by("mois")
            .order_by("mois")
            .all()
        )

        data = {int(mois): float(total) for mois, total in results}
        return data

    @staticmethod
    def repartition_devis(entreprise_id):
        payes = Devis.query.filter_by(
            entreprise_id=entreprise_id,
            etat="paye"
        ).count()

        en_attente = Devis.query.filter(
            Devis.entreprise_id == entreprise_id,
            Devis.etat != "paye"
        ).count()

        return {
            "payes": payes,
            "en_attente": en_attente
        }
