import hashlib
import random
import string
import time


def hash_password(password):
    # SEEDED: WEAK_HASH - MD5 used for password hashing
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def verify_password(password, stored_hash):
    return hash_password(password) == stored_hash


def checksum_file(path):
    # SEEDED: WEAK_HASH - SHA1 used for integrity checking
    h = hashlib.sha1()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def generate_api_token(length=32):
    # SEEDED: INSECURE_RANDOM - predictable PRNG used for security token
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(length))


def generate_reset_code():
    random.seed(int(time.time()))
    return str(random.randint(100000, 999999))


def constant_time_equals(a, b):
    if len(a) != len(b):
        return False
    result = 0
    for x, y in zip(a, b):
        result |= ord(x) ^ ord(y)
    return result == 0
