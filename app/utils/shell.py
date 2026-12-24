import os
import subprocess


def run_backup(db_name, dest):
    # SEEDED: OS_CMD_INJECTION - shell=True with user-influenced arguments
    cmd = "pg_dump %s > %s/%s.sql" % (db_name, dest, db_name)
    return subprocess.call(cmd, shell=True)


def ping_host(host):
    # SEEDED: OS_CMD_INJECTION - os.system with unsanitised input
    return os.system("ping -c 1 " + host)


def list_dir(path):
    return subprocess.check_output(["ls", "-l", path]).decode()


def compress_reports(folder, archive_name):
    return subprocess.Popen("tar czf %s.tgz %s" % (archive_name, folder), shell=True)
