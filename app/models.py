# app/models.py
print("models.py chargé")

from datetime import datetime
from app.extensions import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(50), default="user")  # admin | user
    entreprise_id = db.Column(
        db.Integer,
        db.ForeignKey("entreprise.id"),
        nullable=False
    )

class Devis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    entreprise_id = db.Column(db.Integer, nullable=False)
    client = db.Column(db.String(120))
    etat = db.Column(db.String(50))
    date_creation = db.Column(db.DateTime)
    

class Entreprise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(120))
    logo = db.Column(db.String(255))       # ex: uploads/logos/entreprise_1.png
    signature = db.Column(db.String(255))  # ex: uploads/signatures/signature_1.png

class Paiement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(120), unique=True, nullable=False)
    montant = db.Column(db.Float, nullable=False)
    statut = db.Column(db.String(50), default="en_attente")  
    methode = db.Column(db.String(50), default="cinetpay")

    devis_id = db.Column(db.Integer, db.ForeignKey("devis.id"))
    entreprise_id = db.Column(db.Integer, db.ForeignKey("entreprise.id"))

    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

class Facture(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False)

    entreprise_id = db.Column(db.Integer, nullable=False)
    annee = db.Column(db.Integer, nullable=False)
    compteur = db.Column(db.Integer, nullable=False)

    devis_id = db.Column(db.Integer, nullable=False)
    montant = db.Column(db.Float, nullable=False)
    date_emission = db.Column(db.DateTime, default=datetime.utcnow)

class LigneDevis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    devis_id = db.Column(db.Integer, db.ForeignKey("devis.id"), nullable=False)

    description = db.Column(db.String(255), nullable=False)
    quantite = db.Column(db.Float, nullable=False)
    prix_unitaire = db.Column(db.Float, nullable=False)

    tva = db.Column(db.Float, default=0)  # ex: 18 pour 18%

class LigneFacture(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    facture_id = db.Column(db.Integer, db.ForeignKey("facture.id"), nullable=False)

    description = db.Column(db.String(255))
    quantite = db.Column(db.Float)
    prix_unitaire = db.Column(db.Float)
    tva = db.Column(db.Float)
