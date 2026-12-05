"""Customer search for the support console."""
import sqlite3

from flask import Blueprint, jsonify, request

search = Blueprint("search", __name__)


@search.route("/support/users")
def find_users():
    term = request.args.get("q", "")
    conn = sqlite3.connect("app.db")
    rows = conn.execute("SELECT id, email FROM users WHERE email LIKE ?", ("%" + term + "%",)).fetchall()
    return jsonify(rows)
