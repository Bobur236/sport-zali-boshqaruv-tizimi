#!/usr/bin/env python3
"""FitZone bitta faylli ilovasi uchun CI tekshiruvi."""
from pathlib import Path
from html.parser import HTMLParser
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
REQUIRED = [
    '<meta charset="UTF-8">',
    'name="viewport"',
    'id="view"',
    'id="modalRoot"',
    'id="toastRoot"',
    "const DB_KEY = 'fitzone_db_v1'",
    "localStorage",
    "function viewDashboard",
    "function viewClients",
    "function viewSubscriptions",
    "function viewTrainers",
    "function viewSessions",
    "function viewPayments",
    "function viewReports",
    "function viewSettings",
    "data-action=\"new-client\"",
    "data-action=\"sell-sub\"",
    "data-action=\"new-payment\"",
    "function saveClientForm",
    "function saveSellForm",
    "function saveAttendance",
    "function exportJSON",
    "function openPalette",
]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr", "path", "circle", "rect",
        "line", "polyline", "polygon", "ellipse", "stop"}

errors = []
warnings = []

if not INDEX.exists():
    print("XATO: index.html topilmadi")
    sys.exit(1)

html = INDEX.read_text(encoding="utf-8")
size_kb = len(html.encode("utf-8")) / 1024
if size_kb < 100:
    errors.append(f"index.html juda kichik: {size_kb:.1f} KB")
if size_kb > 400:
    errors.append(f"index.html juda katta: {size_kb:.1f} KB (limit 400 KB)")

for item in REQUIRED:
    if item not in html:
        errors.append(f"majburiy element topilmadi: {item}")

if re.search(r"<script[^>]+src\s*=", html, re.I):
    errors.append("tashqi <script src=...> aniqlandi")
if re.search(r"<link[^>]+stylesheet", html, re.I):
    errors.append("tashqi CSS fayl aniqlandi")
if re.search(r'(?:src|href)\s*=\s*["\']http://', html, re.I):
    errors.append("xavfsiz bo'lmagan http:// havolasi aniqlandi")

# HTML teglari muvozanati
class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"ortiqcha yopilish </{tag}> qator {self.getpos()[0]}")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
            return
        # ba'zi implicit yopilishlarga yo'l qo'yamiz
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return
        self.errors.append(f"yopilmagan </{tag}> qator {self.getpos()[0]}")

checker = Checker()
checker.errors = []
checker.feed(html)
if checker.stack:
    for tag, pos in checker.stack[:10]:
        errors.append(f"yopilmagan <{tag}> qator {pos[0]}")
errors.extend(checker.errors)

# inline JavaScript sintaksisi
scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
if len(scripts) != 1:
    errors.append(f"bitta inline script kutilgan, topildi: {len(scripts)}")
else:
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(scripts[0])
        tmp = f.name
    try:
        result = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
        if result.returncode != 0:
            errors.append("JavaScript sintaksis xatosi:\n" + (result.stderr or result.stdout)[:800])
    except FileNotFoundError:
        warnings.append("node topilmadi, JS sintaksisi tekshirilmadi")

# sahifalar va handlerlar
for route in ["dashboard", "clients", "subscriptions", "trainers", "sessions", "payments", "reports", "settings"]:
    if f"data-route=\"{route}\"" not in html:
        errors.append(f"navigatsiya bandi yo'q: {route}")

for fn in ["function h(", "function saveDB(", "function closeModal(", "function render("]:
    if fn not in html:
        errors.append(f"asosiy funksiya topilmadi: {fn}")

if "onclick=" in html:
    warnings.append("inline onclick topildi (delegatsiya tavsiya etiladi)")

print(f"Fayl: index.html ({size_kb:.1f} KB, {html.count(chr(10)) + 1} satr)")
print(f"Inline JavaScript: {len(scripts)} blok")
print(f"Ogohlantirishlar: {len(warnings)}")
for w in warnings:
    print("  !", w)

if errors:
    print(f"\nXATOLAR: {len(errors)}")
    for e in errors:
        print("  -", e)
    sys.exit(1)

print("\nBarcha tekshiruvlar muvaffaqiyatli o'tdi.")
