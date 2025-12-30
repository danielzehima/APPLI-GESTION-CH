from flask_login import login_required, current_user
from flask import render_template
from app.services.dashboard_service import DashboardService
from flask import Blueprint, render_template
from flask_login import login_required

dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/dashboard"
)

@dashboard_bp.route("/")
@login_required
def index():
    entreprise_id = current_user.entreprise_id

    stats = DashboardService.stats_entreprise(entreprise_id)
    ca_mois = DashboardService.chiffre_affaires_par_mois(entreprise_id)
    repartition = DashboardService.repartition_devis(entreprise_id)

    return render_template(
        "dashboard/index.html",
        stats=stats,
        ca_mois=ca_mois,
        repartition=repartition
    )
