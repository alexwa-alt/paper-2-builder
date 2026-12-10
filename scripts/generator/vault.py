"""Encryption shared with the website (site/vault.js), so unreleased questions stay private in this public repository.

The key is PBKDF2-HMAC-SHA256(staff password, salt, iterations) -> AES-256-GCM. The salt, iteration count and a
password check live in site/data/staff/lock.json (public: none of them reveal the password). Encrypted data is
stored as nonce (12 bytes) + ciphertext. Workflows know the password from the SITE_PASSWORD secret.

Requests from the website (Generate, Review) are encrypted the same way, because workflow inputs are visible to
anyone on the repository's Actions tab. Two forms are accepted:
  version 1: base64(JSON {"v": 1, "data": base64(nonce + ciphertext)})
  version 2: "2." + base64(nonce + ciphertext), the plaintext usually gzip-compressed (about half the length, so
             more decisions fit in GitHub's limit on workflow inputs)

JSON files (the draft bank, the private questions) are gzip-compressed before encryption; seal_json and
unseal_json do both, and unseal_json also opens older files that were not compressed.
"""
import base64
import gzip
import hashlib
import json
import os
import secrets
import time

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CHECK_TEXT = "igcse-staff password check"
ITERATIONS = 310_000
MAX_REQUEST_AGE_S = 2 * 24 * 3600


class BadRequest(ValueError):
    pass


def derive_key(password, salt, iterations):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=32)


def seal(key, data):
    nonce = secrets.token_bytes(12)
    return nonce + AESGCM(key).encrypt(nonce, data, None)


def unseal(key, blob):
    return AESGCM(key).decrypt(blob[:12], blob[12:], None)


GZIP_MAGIC = b"\x1f\x8b"


def maybe_gunzip(data):
    """JSON never starts with the gzip header, so compressed and uncompressed plaintext can be told apart."""
    return gzip.decompress(data) if data[:2] == GZIP_MAGIC else data


def seal_json(key, obj):
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")
    return seal(key, gzip.compress(raw, mtime=0))


def unseal_json(key, blob):
    return json.loads(maybe_gunzip(unseal(key, blob)))


def b64(b):
    return base64.b64encode(b).decode("ascii")


def new_lock(password, token_text="", repo="", ref="main"):
    """A fresh lock.json: salt, iterations, password check and the encrypted GitHub token for the website."""
    salt = secrets.token_bytes(16)
    key = derive_key(password, salt, ITERATIONS)
    return {"version": 1, "salt": b64(salt), "iterations": ITERATIONS,
            "check": b64(seal(key, CHECK_TEXT.encode())),
            "token": b64(seal(key, token_text.encode())) if token_text else "",
            "repo": repo, "ref": ref}


def key_from_lock(lock, password=None):
    """The AES key for this lock, checked against the password check. Raises BadRequest if the password is wrong."""
    password = password if password is not None else os.environ.get("SITE_PASSWORD", "")
    if not password:
        raise BadRequest("SITE_PASSWORD is not set")
    key = derive_key(password, base64.b64decode(lock["salt"]), int(lock["iterations"]))
    try:
        ok = unseal(key, base64.b64decode(lock["check"])).decode() == CHECK_TEXT
    except Exception:  # noqa: BLE001 - AES-GCM refuses a wrong key
        ok = False
    if not ok:
        raise BadRequest("SITE_PASSWORD does not match the site's password (site/data/staff/lock.json)")
    return key


def open_request(key, text, kind):
    """Decrypt a request sent by the website and check its kind and age. kind may be one name or a tuple of allowed names
    (the request's own "kind" says which it was)."""
    kinds = (kind,) if isinstance(kind, str) else tuple(kind)
    text = text.strip()
    try:
        if text.startswith("2."):
            req = json.loads(maybe_gunzip(unseal(key, base64.b64decode(text[2:]))))
        else:
            env = json.loads(base64.b64decode(text))
            if env.get("v") != 1:
                raise ValueError("unexpected format")
            req = json.loads(maybe_gunzip(unseal(key, base64.b64decode(env["data"]))))
    except Exception as e:  # noqa: BLE001 - any failure means "not a request from the site"
        raise BadRequest("the request could not be opened (wrong password or damaged)") from e
    if req.get("kind") not in kinds:
        raise BadRequest(f"this is not a {' or '.join(kinds)} request")
    age = time.time() - float(req.get("sent", 0)) / 1000
    if not -600 < age < MAX_REQUEST_AGE_S:
        raise BadRequest("the request is too old; send it again from the site")
    return req


def seal_request(key, req, version=2):
    """The Python twin of Vault.seal in site/vault.js (used by tests and for running by hand)."""
    if version == 1:
        return b64(json.dumps({"v": 1, "data": b64(seal(key, json.dumps(req).encode()))}).encode())
    return "2." + b64(seal(key, gzip.compress(json.dumps(req).encode(), mtime=0)))
