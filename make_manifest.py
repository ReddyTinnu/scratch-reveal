"""Scan pictures/<who>/<category>/ and write pictures/manifest.json.

Run this after you add or remove pictures, only if you host the app on a web
server. (When you use the in-app "Pictures" button, you don't need it.)
    python make_manifest.py
"""
import json, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pictures")
exts = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif")
os.makedirs(root, exist_ok=True)
images = []
for dirpath, _, files in os.walk(root):
    for f in sorted(files):
        if f.lower().endswith(exts):
            rel = os.path.relpath(os.path.join(dirpath, f), os.path.dirname(root))
            images.append({"src": rel.replace(os.sep, "/")})
with open(os.path.join(root, "manifest.json"), "w") as fh:
    json.dump({"images": images}, fh, indent=1)
print(f"{len(images)} pictures listed in pictures/manifest.json")
