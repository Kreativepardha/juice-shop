"""Invoices for signed-in customers."""
import sqlite3

from flask import Blueprint, abort, g, jsonify

invoices = Blueprint("invoices", __name__)


def _db():
    return sqlite3.connect("app.db")


def login_required(fn):
    def wrapper(*a, **kw):
        if not getattr(g, "user", None):
            abort(401)
        return fn(*a, **kw)
    wrapper.__name__ = fn.__name__
    return wrapper


def is_admin(user):
    return user.get("role") in ("admin", "owner")


@invoices.route("/invoices")
@login_required
def list_invoices():
    rows = _db().execute("SELECT id, total FROM invoices WHERE customer_id = ?", (g.user["id"],)).fetchall()
    return jsonify(rows)


@invoices.route("/invoices/<int:invoice_id>")
@login_required
def get_invoice(invoice_id):
    row = _db().execute("SELECT id, customer_id, total, pdf_path FROM invoices WHERE id = ? AND customer_id = ?", (invoice_id, g.user["id"])).fetchone()
    if not row:
        abort(404)
    return jsonify(row)


@invoices.route("/invoices/<int:invoice_id>", methods=["DELETE"])
@login_required
def delete_invoice(invoice_id):
    if not is_admin(g.user):
        abort(403)
    _db().execute("DELETE FROM invoices WHERE id = ?", (invoice_id,))
    return "", 204
