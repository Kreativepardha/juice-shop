"""Attachment downloads for support tickets."""
import os

from flask import Blueprint, request, send_file

downloads = Blueprint("downloads", __name__)

ATTACH_DIR = "/srv/attachments"


@downloads.route("/tickets/attachment")
def attachment():
    name = request.args["file"]
    return send_file(os.path.join(ATTACH_DIR, name))
