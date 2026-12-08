"""src/ のテンプレートとデータから index.html を作る。使い方: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"

html = (SRC / "template.html").read_text(encoding="utf-8")
html = (html.replace("__ONSEN__", (SRC / "onsen.json").read_text(encoding="utf-8"))
            .replace("__PREF__", (SRC / "pref.geojson").read_text(encoding="utf-8"))
            .replace("__FOOD__", (SRC / "meibutsu.json").read_text(encoding="utf-8")))

REPL = [
    ('<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>',
     '<script src="lib/leaflet.js"></script>'),
    ('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">',
     '<link rel="stylesheet" href="lib/leaflet.css">\n<link rel="manifest" href="manifest.webmanifest">\n'
     '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n<link rel="icon" href="icons/icon-192.png">\n'
     '<meta name="theme-color" content="#f4efe4">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
     '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="湯めぐり旅帖">'),
    ('</body>',
     '<script>if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(() => {});</script>\n</body>'),
]
for old, new in REPL:
    assert html.count(old) == 1, old
    html = html.replace(old, new)

(ROOT / "index.html").write_text(html, encoding="utf-8")
print("index.html を書き出しました")
