from flask import Blueprint, request

from app.util import files

reports = Blueprint("reports", __name__)


@reports.route("/reports/view")
def view():
    return files.read_report(request.args["name"])


@reports.route("/reports/export")
def export():
    return files.convert(request.args.get("name", "monthly.md"), request.args.get("fmt", "pdf"))
