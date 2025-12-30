from flask import Blueprint, make_response
from flask_login import login_required, current_user
from app.services.export_service import ExportService

export_bp = Blueprint(
    "export",
    __name__,
    url_prefix="/export"
)

@export_bp.route("/factures/csv")
@login_required
def factures_csv():
    data = ExportService.export_factures_csv(
        current_user.entreprise_id
    )

    response = make_response(data)
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = (
        "attachment; filename=factures.csv"
    )

    return response


@export_bp.route("/factures/excel")
@login_required
def factures_excel():
    data = ExportService.export_factures_excel(
        current_user.entreprise_id
    )

    response = make_response(data)
    response.headers["Content-Type"] = (
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response.headers["Content-Disposition"] = (
        "attachment; filename=factures.xlsx"
    )

    return response
