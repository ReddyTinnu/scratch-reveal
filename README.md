# Scratchaholic: Just One More

Scratch the silver foil to reveal a picture picked for you. Installable on phones ("Add to Home Screen").

## Add pictures
Upload images into `pictures/<who>/<category>/`:

    pictures/women/nature/sunset.jpg
    pictures/men/cars/red-car.jpg
    pictures/everyone/space/galaxy.jpg

- `<who>` is `women`, `men` or `everyone` (everyone is shown to all).
- `<category>` is any name; categories become the choices in onboarding.

On GitHub you can drag files into a folder with **Add file → Upload files**. Every push to `main`
rebuilds the picture list and redeploys the site automatically. Keep images under ~500 KB (JPG/WebP, about 1080×1350) so cards load fast.

## Install on a phone
- iPhone (Safari): Share → Add to Home Screen.
- Android (Chrome): menu → Install app.

## Run locally
`python3 -m http.server` in this folder, then open http://localhost:8000.
