# -*- coding: utf-8 -*-
"""Export web-ready assets from cutouts / originals: assets/cut_him.webp, cut_her.webp, duo_crop.jpg"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")

# 1) cutouts -> webp with alpha (already 760px tall from cutout.py)
for n in ("him", "her"):
    im = Image.open(os.path.join(A, "cut_" + n + ".png")).convert("RGBA")
    out = os.path.join(A, "cut_" + n + ".webp")
    im.save(out, "WEBP", quality=86, method=5)
    print(out, im.size, os.path.getsize(out) // 1024, "KB")

# 2) duo crayon drawing -> crop (keep sun + "今天也要开心鸭" + the two of them + cat)
duo = Image.open(os.path.join(A, "duo.jpg")).convert("RGB")
w, h = duo.size
crop = duo.crop((0, 0, w, 2320))
crop = crop.resize((int(crop.width * 900 / crop.height), 900), Image.LANCZOS)
out = os.path.join(A, "duo_crop.jpg")
crop.save(out, "JPEG", quality=84, optimize=True, progressive=True)
print(out, crop.size, os.path.getsize(out) // 1024, "KB")
crop.resize((int(crop.width * 420 / crop.height), 420)).save(os.path.join(ROOT, "shots", "duo_check.png"))
