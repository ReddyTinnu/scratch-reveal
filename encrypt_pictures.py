"""Lock your pictures behind the app's login.

Encrypts every picture in a folder (same layout as pictures/<who>/<category>/)
into vault/, which is safe to put in a public repo: without the username and
password the files are unreadable, and even the file names are hidden.

    pip install cryptography
    python encrypt_pictures.py <folder-with-originals> <username> <password>

Run it again whenever you add pictures or want a new password; it rebuilds
vault/ from scratch. Never commit the original pictures folder.
"""
import base64, hashlib, json, mimetypes, os, secrets, shutil, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ITER = 250_000
EXTS = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif")

def main(src, user, password):
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vault")
    salt = secrets.token_bytes(16)
    key = hashlib.pbkdf2_hmac("sha256", f"{user.strip().lower()}:{password}".encode(), salt, ITER, 32)
    aes = AESGCM(key)
    seal = lambda data: (lambda iv: iv + aes.encrypt(iv, data, None))(secrets.token_bytes(12))
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    items, seen = [], set()
    for dirpath, _, files in os.walk(src):
        for f in sorted(files):
            if not f.lower().endswith(EXTS) or f.lower() in seen:
                continue
            seen.add(f.lower())
            path = os.path.join(dirpath, f)
            name = secrets.token_hex(8) + ".bin"
            with open(path, "rb") as fh, open(os.path.join(out, name), "wb") as o:
                o.write(seal(fh.read()))
            rel = os.path.relpath(path, src).replace(os.sep, "/")
            items.append({"f": name, "p": "pictures/" + rel, "t": mimetypes.guess_type(f)[0] or "image/jpeg"})
    b64 = lambda b: base64.b64encode(b).decode()
    meta = {"v": 1, "salt": b64(salt), "iter": ITER,
            "check": b64(seal(b"beautiholic")),
            "list": b64(seal(json.dumps(items).encode()))}
    with open(os.path.join(out, "vault.json"), "w") as fh:
        json.dump(meta, fh)
    print(f"{len(items)} pictures locked into vault/")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
