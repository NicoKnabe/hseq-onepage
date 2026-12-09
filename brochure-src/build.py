# Regenera public/brochure.pdf desde brochure.html con Chrome headless (fuentes Inter locales en fonts/).
# Uso: python3 brochure-src/build.py
import os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "..", "public", "brochure.pdf")
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                "--virtual-time-budget=5000", "--print-to-pdf=" + out,
                "file://" + os.path.join(here, "brochure.html")], check=True, stderr=subprocess.DEVNULL)
print("ok", os.path.getsize(out) // 1024, "KB")
