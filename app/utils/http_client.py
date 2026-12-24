import requests

DEFAULT_TIMEOUT = 15


def fetch_url(url):
    # SEEDED: SSRF - fetches arbitrary user-supplied URL
    resp = requests.get(url, timeout=DEFAULT_TIMEOUT)
    return resp.text


def post_json(url, payload, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    # SEEDED: SSL_VERIFY_DISABLED - certificate validation turned off
    resp = requests.post(url, json=payload, headers=headers, verify=False, timeout=DEFAULT_TIMEOUT)
    resp.raise_for_status()
    return resp.json()


def download_file(url, dest):
    r = requests.get(url, stream=True, verify=False)
    with open(dest, "wb") as fh:
        for chunk in r.iter_content(8192):
            fh.write(chunk)
    return dest
