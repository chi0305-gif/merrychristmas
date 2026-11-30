"""把 index.html 與 config.js 合併成單一檔案，輸出 dist/dede-quest.html 與 .txt（內容相同）。"""
import pathlib
root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
cfg = (root / "config.js").read_text(encoding="utf-8")
tag = '<script src="config.js"></script>'
assert tag in html
out = html.replace(tag, "<script>\n" + cfg + "\n</script>")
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
