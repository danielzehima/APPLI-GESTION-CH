from app.services.facture_service import FactureService
from app.services.dashboard_service import DashboardService
from app.models import Devis
from app.extensions import db


def test_stats_dashboard(app):
    # 1️⃣ Créer un devis valide (selon le modèle réel)
    devis = Devis(
        entreprise_id=1,
        etat="paye"
    )
    db.session.add(devis)
    db.session.commit()

    # 2️⃣ Créer la facture via le service métier
    facture = FactureService.creer_facture_depuis_devis(devis)

    # ⚠️ Sécurité : forcer un montant si nécessaire
    facture.montant = 15000
    db.session.commit()

    # 3️⃣ Appeler le dashboard
    stats = DashboardService.stats_entreprise(1)

    # 4️⃣ Vérifications
    assert stats["total_factures"] == 1
    assert stats["chiffre_affaires"] == 15000
