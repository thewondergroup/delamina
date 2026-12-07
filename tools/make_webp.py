"""Make lighter WebP copies of every photo at several widths (run again after adding photos).

    python3 tools/make_webp.py

Writes images/w/<name>-<width>.webp. build.py picks them up automatically."""
import glob
import os

from PIL import Image

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(here, "images", "w")
os.makedirs(out, exist_ok=True)
made = 0
for src in sorted(glob.glob(os.path.join(here, "images", "*.jpg")) + glob.glob(os.path.join(here, "images", "thumb", "*.jpg"))):
    thumb = os.sep + "thumb" + os.sep in src
    name = ("thumb-" if thumb else "") + os.path.splitext(os.path.basename(src))[0]
    im = Image.open(src).convert("RGB")
    widths = [w for w in ((400, 760) if thumb else (480, 900, 1400, 2000)) if w < im.width] + [im.width]
    for w in sorted(set(min(w, 2000) for w in widths)):
        dst = os.path.join(out, f"{name}-{w}.webp")
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            continue
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dst, "WEBP", quality=80 if w <= 760 else 72 if w <= 900 else 68, method=6)
        made += 1
print("made", made, "files")
