from flask_mail import Message
from flask import render_template
from app.extensions import mail
import logging

class EmailService:

    @staticmethod
    def envoyer_devis(devis, pdf_bytes):
        subject = f"Devis #{devis.id} – {devis.entreprise.nom}"

        html = render_template(
            "emails/devis.html",
            devis=devis
        )

        msg = Message(
            subject=subject,
            recipients=[devis.client_email],
            html=html
        )

        msg.attach(
            filename=f"devis_{devis.id}.pdf",
            content_type="application/pdf",
            data=pdf_bytes
        )

        mail.send(msg)
        logging.info(f"Devis {devis.id} envoyé par email")
