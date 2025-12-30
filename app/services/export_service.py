import csv
import io
from openpyxl import Workbook
from app.models import Facture, Devis

class ExportService:

    @staticmethod
    def export_factures_csv(entreprise_id):
        output = io.StringIO()
        writer = csv.writer(output)

        writer.writerow([
            "Numéro", "Date", "Montant", "Client"
        ])

        factures = Facture.query.filter_by(
            entreprise_id=entreprise_id
        ).all()

        for f in factures:
            writer.writerow([
                f.numero,
                f.date_emission.strftime("%d/%m/%Y"),
                f.montant,
                f.devis.client
            ])

        return output.getvalue()

    @staticmethod
    def export_factures_excel(entreprise_id):
        wb = Workbook()
        ws = wb.active
        ws.title = "Factures"

        ws.append(["Numéro", "Date", "Montant", "Client"])

        factures = Facture.query.filter_by(
            entreprise_id=entreprise_id
        ).all()

        for f in factures:
            ws.append([
                f.numero,
                f.date_emission.strftime("%d/%m/%Y"),
                f.montant,
                f.devis.client
            ])

        output = io.BytesIO()
        wb.save(output)
        return output.getvalue()
