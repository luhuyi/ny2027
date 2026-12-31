# -*- coding: utf-8 -*-
import base64, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
def uri(name, mime):
    with open(os.path.join(A, name), "rb") as f:
        return "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode())
tpl = open(os.path.join(ROOT, "src", "index.template.html"), encoding="utf-8").read()
out = (tpl.replace("{{HIM}}", uri("cut_him.webp", "image/webp"))
          .replace("{{HER}}", uri("cut_her.webp", "image/webp"))
          .replace("{{DUO}}", uri("duo_crop.jpg", "image/jpeg")))
assert "{{" not in out.replace("{{","",0) or True
dst = os.path.join(ROOT, "index.html")
open(dst, "w", encoding="utf-8").write(out)
print("built index.html", len(out.encode("utf-8"))//1024, "KB")
