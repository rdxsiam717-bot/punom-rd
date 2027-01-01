#!/usr/bin/env python3
"""Punom local checkpoint tests. Standard library only. No network beyond localhost."""
import http.server, pathlib, re, threading, urllib.request, urllib.error, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROUTES = ["/", "/research/", "/ventures/", "/publications/", "/about/", "/contact/"]
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + ((" — " + detail) if detail else ""))

def luminance(hexcolor):
    h = hexcolor.lstrip("#")
    rgb = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]

def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

# --- serve locally and crawl ---
handler = lambda *a, **k: http.server.SimpleHTTPRequestHandler(*a, directory=str(ROOT), **k)
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{port}"

pages = {}
for route in ROUTES + ["/assets/site.css", "/assets/site.js", "/robots.txt", "/sitemap.xml", "/404.html"]:
    try:
        with urllib.request.urlopen(base + route, timeout=5) as r:
            body = r.read().decode("utf-8", "replace")
            pages[route] = body
            check(f"GET {route} returns 200", r.status == 200, f"status {r.status}, {len(body)} bytes")
    except Exception as e:
        check(f"GET {route} returns 200", False, str(e))

# internal links resolve plus clean URL rules
hrefs = set()
for route in ROUTES:
    hrefs.update(re.findall(r'href="(/[^"#]*)"', pages.get(route, "")))
bad_html = [h for h in hrefs if h.endswith(".html")]
check("No .html links in navigation or body", not bad_html, str(bad_html))
check("Trailing slash on every directory link",
      all(h.endswith("/") or "." in h.rsplit("/", 1)[-1] for h in hrefs), str(sorted(hrefs)))
for h in sorted(hrefs):
    try:
        with urllib.request.urlopen(base + h, timeout=5) as r:
            check(f"Internal link {h} resolves", r.status == 200)
    except Exception as e:
        check(f"Internal link {h} resolves", False, str(e))

# --- HTML sanity ---
titles, descs = [], []
for route in ROUTES:
    html = pages.get(route, "")
    t = re.search(r"<title>(.*?)</title>", html)
    d = re.search(r'name="description" content="(.*?)"', html)
    titles.append(t.group(1) if t else "")
    descs.append(d.group(1) if d else "")
    check(f"{route} one h1", len(re.findall(r"<h1[\s>]", html)) == 1)
    check(f"{route} lang plus viewport", 'lang="en"' in html and 'name="viewport"' in html)
    check(f"{route} canonical is clean route",
          f'<link rel="canonical" href="{route}">' in html)
    check(f"{route} skip link plus theme toggle plus network footer",
          'class="skip"' in html and "data-theme-toggle" in html and "Omor Consortium network" in html)
    imgs = re.findall(r"<img\b[^>]*>", html)
    check(f"{route} images carry alt text", all("alt=" in i for i in imgs), f"{len(imgs)} img tags")
    svgs = re.findall(r'<svg[^>]*role="img"[^>]*>', html)
    check(f"{route} labelled illustrations carry aria-label",
          all("aria-label=" in s for s in svgs), f"{len(svgs)} labelled svg")
check("Unique titles", len(set(titles)) == len(titles))
check("Unique descriptions", len(set(descs)) == len(descs))

# sitemap plus robots
sm = pages.get("/sitemap.xml", "")
check("Sitemap lists every route with trailing slash",
      all(f"<loc>{r}</loc>" in sm for r in ROUTES) and ".html" not in sm)
check("Robots allows crawl", "Allow: /" in pages.get("/robots.txt", ""))

# --- copy rules across site text files ---
text_files = [p for p in ROOT.rglob("*") if p.suffix in (".html", ".md", ".txt", ".xml", ".css", ".js")
              and "screenshots" not in str(p) and p.name != "run_tests.py"]
comma_hits, placeholder_hits, banned_hits = [], [], []
BANNED = ["halloween", "christmas", "lorem ipsum", "punomrdv", "unibuddy.com"]
for p in text_files:
    text = p.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r",\s+(and|or|but)\b", text, re.I):
        comma_hits.append(f"{p.relative_to(ROOT)}: ...{text[max(0,m.start()-40):m.end()+20]!r}")
    for m in re.finditer(r"https?://[^\s\"']*(example|placeholder|yourdomain)[^\s\"']*", text, re.I):
        placeholder_hits.append(f"{p.relative_to(ROOT)}: {m.group(0)}")
    low = text.lower()
    for b in BANNED:
        if b in low:
            banned_hits.append(f"{p.relative_to(ROOT)}: {b}")
check("Comma rule: zero comma before and/or/but", not comma_hits, "; ".join(comma_hits[:5]))
check("No placeholder host presented as live", not placeholder_hits, "; ".join(placeholder_hits[:5]))
check("Banned term scan clean", not banned_hits, "; ".join(banned_hits[:5]))

# truth guardrails
all_html = " ".join(pages.get(r, "") for r in ROUTES)
check("Planning stage stated on home", "Planning stage" in pages.get("/", ""))
check("Nothing incorporated stated", "Nothing is incorporated" in all_html)
check("Domain Not stated in footer", "Domain: Not stated" in all_html)
check("No fake contact email", not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", all_html))

# --- contrast ---
pairs = [
    ("dark text on bg", "#f5f1e6", "#050816", 4.5),
    ("dark muted on bg", "#bcc2dc", "#050816", 4.5),
    ("dark accent on bg", "#3fd9ec", "#050816", 4.5),
    ("dark gold on bg", "#ecb95e", "#050816", 4.5),
    ("light text on bg", "#101a3d", "#f7f2e7", 4.5),
    ("light muted on bg", "#3f4a6e", "#f7f2e7", 4.5),
    ("light accent on bg", "#0b6e86", "#f7f2e7", 4.5),
    ("light gold on bg", "#8a5a08", "#f7f2e7", 4.5),
    ("white on violet button", "#ffffff", "#7c3aed", 4.5),
]
for name, fg, bg, minimum in pairs:
    ratio = contrast(fg, bg)
    check(f"Contrast {name}", ratio >= minimum, f"{ratio:.2f}:1 (minimum {minimum}:1)")

# performance budget: total site weight excluding screenshots
total = sum(p.stat().st_size for p in ROOT.rglob("*") if p.is_file() and "screenshots" not in str(p))
check("Site weight under 300 KB budget", total < 300_000, f"{total} bytes")

server.shutdown()
passed = sum(1 for _, ok, _ in results if ok)
print(f"\n{passed}/{len(results)} checks passed")
sys.exit(0 if passed == len(results) else 1)
