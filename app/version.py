"""Build information for the orders service."""
from flask import Blueprint, jsonify

VERSION = "1.4.2"

meta = Blueprint("meta", __name__)


@meta.route("/version")
def version():
    """Return the running build version."""
    return jsonify(version=VERSION)
