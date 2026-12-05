"""Small helpers for generated reports."""
import os
import subprocess

REPORT_DIR = "/srv/reports"


def read_report(name):
    with open(os.path.join(REPORT_DIR, name)) as fh:
        return fh.read()


def convert(name, fmt):
    src = os.path.join(REPORT_DIR, name)
    return subprocess.run("pandoc %s -o /tmp/out.%s" % (src, fmt), shell=True, capture_output=True).stdout
