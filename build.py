"""把 index.html 與 config.js 合併成單一檔案，輸出 dist/dede-quest.html 與 .txt（內容相同）。"""
import pathlib
root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
cfg = (root / "config.js").read_text(encoding="utf-8")
tag = '<script src="config.js"></script>'
assert tag in html
out = html.replace(tag, "<script>\n" + cfg + "\n</script>")
import base64 as _b64
_stamp = "data:image/webp;base64," + _b64.b64encode((root / "assets" / "pass-stamp-blue.webp").read_bytes()).decode()
assert "assets/pass-stamp-blue.webp" in out
out = out.replace("assets/pass-stamp-blue.webp", _stamp)
for ext in ("html", "txt"):
    (root / "dist" / f"dede-quest.{ext}").write_text(out, encoding="utf-8")
print("built", len(out), "chars")


# 全校點亮聖誕樹螢幕頁：把 config.js 和 QR Code 程式庫合併成單一檔案
tree = (root / "tree.html").read_text(encoding="utf-8")
qr = (root / "vendor" / "qrcode.js").read_text(encoding="utf-8")
for t2, code in ((tag, cfg), ('<script src="vendor/qrcode.js"></script>', qr)):
    assert t2 in tree
    tree = tree.replace(t2, "<script>\n" + code + "\n</script>")
for ext in ("html", "txt"):
    (root / "dist" / f"tree.{ext}").write_text(tree, encoding="utf-8")
print("built tree", len(tree), "chars")

# 3D 平安夜場景（xmas3d.html）：合併成單一檔案
x3 = (root / "xmas3d.html").read_text(encoding="utf-8")
for t2, code in ((tag, cfg), ('<script src="vendor/qrcode.js"></script>', qr)):
    assert t2 in x3
    x3 = x3.replace(t2, "<script>\n" + code + "\n</script>")
import base64
mp3 = (root / "assets" / "magic-stardust-swell.mp3").read_bytes()
assert '"assets/magic-stardust-swell.mp3"' in x3
x3 = x3.replace('"assets/magic-stardust-swell.mp3"', '"data:audio/mpeg;base64,' + base64.b64encode(mp3).decode() + '"')
for ext in ("html", "txt"):
    (root / "dist" / f"xmas3d.{ext}").write_text(x3, encoding="utf-8")
print("built xmas3d", len(x3), "chars")
