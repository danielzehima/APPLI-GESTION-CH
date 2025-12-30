from flask_login import login_required, current_user
from flask import render_template,redirect, url_for, flash,Blueprint
from app.models import Devis
from app.services.pdf_service import PDFService
from app.services.email_service import EmailService

devis_bp = Blueprint(
    "devis",
    __name__,
    url_prefix="/devis"
)

@devis_bp.route("/")
@login_required
def liste_devis():
    devis = Devis.query.all()
    return render_template("devis/liste.html", devis=devis)

@devis_bp.route("/<int:devis_id>")
@login_required
def detail(devis_id):
    devis = Devis.query.get_or_404(devis_id)

    # sécurité multi-entreprise
    if devis.entreprise_id != current_user.entreprise_id:
        raise PermissionError("Accès interdit")

    return render_template("devis/detail.html", devis=devis)



@devis_bp.route("/<int:devis_id>/envoyer")
@login_required
def envoyer_devis(devis_id):
    devis = Devis.query.get_or_404(devis_id)

    if devis.entreprise_id != current_user.entreprise_id:
        flash("Accès interdit", "danger")
        return redirect(url_for("devis.detail", devis_id=devis_id))

    pdf = PDFService.generer_devis_pdf(devis)
    EmailService.envoyer_devis(devis, pdf)

    flash("Devis envoyé par email", "success")
    return redirect(url_for("devis.detail", devis_id=devis_id))




