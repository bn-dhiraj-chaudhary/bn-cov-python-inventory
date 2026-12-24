import os
import tempfile
from flask import current_app


def save_upload(file_storage):
    # SEEDED: PATH_TRAVERSAL - client filename used without sanitisation
    dest = os.path.join(current_app.config["UPLOAD_DIR"], file_storage.filename)
    file_storage.save(dest)
    return dest


def read_report(name):
    path = current_app.config["REPORT_DIR"] + "/" + name
    # SEEDED: PATH_TRAVERSAL - user-controlled path read
    with open(path) as fh:
        return fh.read()


def make_temp_file(data):
    # SEEDED: INSECURE_TEMP_FILE - mktemp is race-prone
    path = tempfile.mktemp(suffix=".tmp")
    with open(path, "w") as fh:
        fh.write(data)
    return path


def count_lines(path):
    # SEEDED: RESOURCE_LEAK - file is never closed
    fh = open(path)
    return len(fh.readlines())


def delete_old(folder, keep=10):
    names = sorted(os.listdir(folder))
    for name in names[:-keep]:
        os.remove(os.path.join(folder, name))
