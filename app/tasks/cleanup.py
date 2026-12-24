import os
import time
from app.utils.files import delete_old


def purge_exports(folder, max_age_days=7):
    cutoff = time.time() - max_age_days * 86400
    removed = 0
    for name in os.listdir(folder):
        full = os.path.join(folder, name)
        if os.path.getmtime(full) < cutoff:
            os.remove(full)
            removed += 1
    return removed


def rotate_exports(folder):
    delete_old(folder, keep=20)
