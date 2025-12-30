from flask import render_template, current_app
from weasyprint import HTML, CSS
import os

class PDFService:

    @staticmethod
    def generer_devis_pdf(devis):
        root = current_app.root_path

        logo_path = None
        signature_path = None

        if devis.entreprise.logo:
            logo_path = os.path.join(root, "static", devis.entreprise.logo)

        if devis.entreprise.signature:
            signature_path = os.path.join(root, "static", devis.entreprise.signature)

        html = render_template(
            "pdf/devis.html",
            devis=devis,
            logo_path=logo_path,
            signature_path=signature_path
        )

        css_path = os.path.join(
            root, "templates/pdf/pdf_base.css"
        )

        return HTML(string=html).write_pdf(
            stylesheets=[CSS(filename=css_path)]
        )
    
    @staticmethod
    def generer_facture_pdf(facture):
        html = render_template("pdf/facture.html", facture=facture)
        return HTML(string=html).write_pdf()

