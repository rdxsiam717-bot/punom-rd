#!/usr/bin/env python3
"""Punom site tests. Local crawl plus content, link, contrast, truth and base URL checks."""
import os, re, shutil, subprocess, sys, tempfile, threading, urllib.request, urllib.error
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urljoin, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUTES = ['./', 'research/', 'labs/', 'ventures/', 'prototypes/', 'publications/', 'careers/', 'about/', 'contact/']
FILES = ['index.html', 'research/index.html', 'labs/index.html', 'ventures/index.html',
         'prototypes/index.html', 'publications/index.html', 'careers/index.html',
         'about/index.html', 'contact/index.html', '404.html']
passed = failed = 0
failures = []

def check(name, ok, detail=''):
    global passed, failed
    if ok:
        passed += 1
    else:
        failed += 1
        failures.append(f'{name} {detail}')

def read(p, root=None):
    with open(os.path.join(root or ROOT, p), encoding='utf-8') as f:
        return f.read()

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

def luminance(hexcolor):
    h = hexcolor.lstrip('#')
    rgb = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]

def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)

def main():
    os.chdir(ROOT)
    server = ThreadingHTTPServer(('127.0.0.1', 0), Quiet)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{port}/'
    cfg = read('assets/site-config.js')
    m = re.search(r'baseUrl:\s*"([^"]+)"', cfg)
    check('config baseUrl present', bool(m))
    base_url = m.group(1).rstrip('/') if m else ''
    titles, descs = set(), set()
    for route in ROUTES:
        url = urljoin(base, route)
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                code, html = r.status, r.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            code, html = e.code, ''
        check(f'route {route} 200', code == 200, f'got {code}')
        check(f'route {route} one h1', html.count('<h1') == 1)
        check(f'route {route} lang', '<html lang="en"' in html)
        check(f'route {route} viewport', 'name="viewport"' in html)
        mm = re.search(r'<title>([^<]+)</title>', html)
        check(f'route {route} title', bool(mm))
        if mm:
            check(f'route {route} title unique', mm.group(1) not in titles)
            titles.add(mm.group(1))
        mm = re.search(r'name="description" content="([^"]+)"', html)
        check(f'route {route} description', bool(mm))
        if mm:
            check(f'route {route} description unique', mm.group(1) not in descs)
            descs.add(mm.group(1))
        route_path = '' if route == './' else route
        check(f'route {route} canonical from config',
              f'rel="canonical" data-route="{route_path}" href="{base_url}/{route_path}"' in html)
        check(f'route {route} og from config',
              f'property="og:url" data-route="{route_path}" content="{base_url}/{route_path}"' in html)
        check(f'route {route} jsonld from config', f'"url":"{base_url}/"' in html)
        check(f'route {route} config script loaded', 'assets/site-config.js' in html)
        check(f'route {route} share link', 'data-share' in html)
        body = html.split('<body>', 1)[1] if '<body>' in html else ''
        check(f'route {route} body has zero github.io links', 'github.io' not in body)
        check(f'route {route} theme toggle', 'id="theme-toggle"' in html)
        check(f'route {route} skip link', 'Skip to content' in html)
        check(f'route {route} logo wordmark two lines', 'RESEARCH AND DEVELOPMENT' in html and 'display:block;white-space:nowrap' in html)
        check(f'route {route} partner pill', 'Partner with us' in html)
        check(f'route {route} no root-relative refs', not re.search(r'(?:href|src)="/', html))
        check(f'route {route} no html links', not re.search(r'href="[^"]*\.html"', html))
        for href in re.findall(r'(?:href|src)="([^"#]+)"', html):
            if href.startswith(('http://', 'https://', 'mailto:')):
                continue
            target = urljoin(url, href)
            try:
                with urllib.request.urlopen(target, timeout=5) as r:
                    check(f'link {route} -> {href} resolves', r.status == 200)
            except Exception as e:
                check(f'link {route} -> {href} resolves', False, str(e))
            sub = urljoin(f'http://x/punom-rd/{route}', href)
            check(f'subpath {route} -> {href} contained', urlparse(sub).path.startswith('/punom-rd/'))
    nf = read('404.html')
    check('404 title', 'Page not found' in nf)
    check('404 home link', 'Back to home' in nf)
    home = read('index.html')
    markers = ['RESEARCH THAT BECOMES REAL PRODUCTS', 'Invent.', 'Prove.', 'Build.',
               'Explore research', 'Partner with Punom', 'Building from Bangladesh',
               'Focus areas in progress', 'Early-stage exploration', 'Ask about our work',
               'RESEARCH PILLARS', 'Four pillars. One applied mindset.',
               'AI and Software', 'Semiconductors', 'Energy and IoT', 'Robotics and Automation',
               'OUR APPROACH', 'Thoughtfully built for what comes', 'Join the conversation',
               'Venture studio', 'Publications and patents', 'Safety and ethics',
               'LABS AND PROTOTYPES', 'in planning.', 'PLANNING STAGE', 'Dhaka, Bangladesh',
               'Focus areas', 'Questions to explore', 'To collaboration', 'Based in Bangladesh',
               'PARTNER ENQUIRY', 'Partner enquiry.', 'Start a conversation']
    pos = -1
    for mk in markers:
        nxt = home.find(mk, pos + 1)
        check(f'home module order: {mk}', nxt > pos)
        pos = max(pos, nxt)
    check('home filter chips', home.count('data-filter=') == 4)
    check('home pillar categories', home.count('data-cat=') == 4)
    check('home hero svg scene', 'glass research lab' in home and 'sc-arm-g' in home)
    check('home labs svg scene', 'planned lab bench' in home)
    check('home no fake ratings', 'stars' not in home.lower())
    check('home no invented domain', 'punomrdv.com' not in home)
    about = read('about/index.html')
    check('about planning stage', 'Nothing is incorporated' in about)
    check('about Hamim planned shares', 'Hamim' in about and '2 percent' in about and '98 percent' in about)
    contact = read('contact/index.html')
    check('contact Not stated', 'Not stated' in contact)
    check('contact local only form', 'Nothing is sent' in contact)
    pubs = read('publications/index.html')
    check('publications honestly empty', 'Nothing published yet' in pubs)
    check('footer foundation independence', 'independent charity' in home)
    check('footer network names', 'Omor Consortium' in home and 'BijliBondhu' in home)
    shipped = []
    for dirpath, _, names in os.walk(ROOT):
        if 'screenshots' in dirpath:
            continue
        for n in names:
            if n.endswith(('.html', '.css', '.js', '.xml', '.txt', '.svg', '.md', '.py')):
                shipped.append(os.path.join(dirpath, n))
    bad = []
    for p in shipped:
        with open(p, encoding='utf-8') as f:
            text = f.read()
        for mm in re.finditer(r', (and|or|but)\b', text):
            bad.append(f'{os.path.relpath(p, ROOT)} near {text[max(0,mm.start()-25):mm.end()+15]!r}')
    check('comma rule zero violations', not bad, '; '.join(bad[:5]))
    alltext = '\n'.join(read(f) for f in FILES)
    for term in ['lorem', 'TODO']:
        check(f'no {term}', term.lower() not in alltext.lower())
    sm = read('sitemap.xml')
    for r in ROUTES:
        rp = '' if r == './' else r
        check(f'sitemap has {r} from config', f'<loc>{base_url}/{rp}</loc>' in sm)
    check('sitemap no html', '.html' not in sm)
    check('robots sitemap from config', f'Sitemap: {base_url}/sitemap.xml' in read('robots.txt'))
    css = read('assets/site.css')
    for token in ['#050a1e', '#faf7f0', 'Georgia', 'prefers-reduced-motion', 'min-height:44px',
                  '@media (max-width:640px)', 'min-width:2000px']:
        check(f'css has {token}', token in css)

    check('home no nav item active', 'aria-current="page"' not in home)
    check('research nav active correct', 'aria-current="page">Research' in read('research/index.html'))
    emoji_entities = ['&#128640;','&#128196;','&#128737;','&#128300;','&#128295;','&#128214;',
                      '&#129309;','&#127891;','&#9889;','&#9881;','&#128205;','&#8981;','&#9728;','&#9776;']
    check('zero emoji or stock glyph entities', not any(e in alltext for e in emoji_entities))
    check('line icon set present every page', all(read(f).count('class="ic') >= 11 for f in FILES))
    check('subpage hero visuals present', all('page-visual' in read(f) for f in FILES[1:9]))
    check('closing emphasis varies', all(f'close-{n}' in read(f'{n}/index.html') for n in
          ['research','labs','ventures','prototypes','publications','careers','about','contact']))
    check('network footer compact list', '<ul class="network">' in home and home.count('<li><b>') >= 13)
    check('stats label clean', 'Stage &mdash; planning' not in alltext)
    for token in ['backdrop-filter:blur(18px)','scroll-margin-top:96px','ul.network','page-hero-grid',
                   '#0891b2,#7c3aed 48%,#f59e0b','.float-card{width:min(248px']:
        check(f'css fix token {token}', token in css)
    js = read('assets/site.js')
    for token in ['punom-theme', 'data-filter', 'enquiry-form', 'mobile-nav', 'search-input',
                  'PUNOM_CONFIG', 'applyBaseUrl', 'data-share']:
        check(f'js has {token}', token in js)
    pairs = [('#f4f1e8', '#050a1e', 'dark text'), ('#a9b2cf', '#050a1e', 'dark muted'),
             ('#e8c476', '#050a1e', 'dark gold'), ('#101a38', '#faf7f0', 'light text'),
             ('#4c5878', '#faf7f0', 'light muted'), ('#8a6108', '#faf7f0', 'light gold'),
             ('#ffffff', '#6d3fd4', 'white on violet')]
    for fg, bg, name in pairs:
        ratio = contrast(fg, bg)
        print(f'contrast {name}: {ratio:.2f}:1')
        check(f'contrast {name} at least 4.5', ratio >= 4.5, f'{ratio:.2f}')

    # v0.2.2 self-sufficient SVG layer plus asset versioning
    svg_tags = []
    for f in FILES:
        svg_tags += re.findall(r'<svg[^>]*>', read(f))
    check('every svg has width and height',
          all('width="' in s and 'height="' in s for s in svg_tags), f'{len(svg_tags)} svgs')
    check('every svg has fill and stroke attributes',
          all('fill="' in s and 'stroke="' in s for s in svg_tags))
    icon_tags = [s for s in svg_tags if 'class="ic' in s]
    check('every icon svg self-sufficient',
          all('fill="none"' in s and 'stroke="currentColor"' in s and 'stroke-width="' in s
              for s in icon_tags), f'{len(icon_tags)} icons')
    check('arrow icons fixed 16px in markup',
          all('width="16" height="16"' in s for s in svg_tags if 'ic-arrow' in s))
    scene_stops = []
    for f in FILES:
        scene_stops += re.findall(r'<stop[^>]*>', read(f))
    check('every gradient stop has stop-color',
          all('stop-color="' in s for s in scene_stops), f'{len(scene_stops)} stops')
    asset_refs = []
    for f in FILES:
        asset_refs += re.findall(r'assets/(?:site\.css|site\.js|site-config\.js|favicon\.svg)[^"]*', read(f))
    check('every asset reference versioned v022',
          bool(asset_refs) and all(r.endswith('?v=022') for r in asset_refs),
          f'{len(asset_refs)} refs')
    brown = ['#c9930a', '#7d5c14', '#92400e', '#78350f', '#a16207', '#854d0e']
    grad_defs = ' '.join(re.findall(r'linear-gradient\([^)]*\)', css)).lower()
    check('no brown hex in gradient definitions',
          not any(b in grad_defs for b in brown))
    check('light gradient saturated stops',
          '#0891b2,#7c3aed 48%,#f59e0b' in css)
    orders = set()
    for n in ['research','labs','ventures','prototypes','publications','careers','about','contact']:
        mm = re.search(r'data-close-order="([^"]+)"', read(f'{n}/index.html'))
        if mm: orders.add(mm.group(1))
    check('closing order genuinely varies per page', len(orders) >= 5, str(sorted(orders)))
    check('labs scene light panel token',
          '[data-theme=light] .labs-scene{background:linear-gradient(140deg,#8fbde9,#d9c8f2)}' in css)
    check('network footer subordinate',
          'ul.network{font-size:11.5px' in css and 'opacity:.7' in css)
    check('float card capped', '.float-card{max-height:158px;overflow:hidden}' in css)
    check('partner pill fixed height', '.btn-head{height:46px;min-height:46px' in css)
    # Domain switch proof on a temp copy
    with tempfile.TemporaryDirectory() as tmp:
        copy_root = os.path.join(tmp, 'site')
        shutil.copytree(ROOT, copy_root, ignore=shutil.ignore_patterns('screenshots'))
        cfg_path = os.path.join(copy_root, 'assets/site-config.js')
        with open(cfg_path, encoding='utf-8') as f:
            cfg_text = f.read()
        cfg_text = re.sub(r'baseUrl:\s*"[^"]+"', 'baseUrl: "https://example.com"', cfg_text)
        with open(cfg_path, 'w', encoding='utf-8') as f:
            f.write(cfg_text)
        result = subprocess.run([sys.executable, os.path.join(copy_root, 'tools/apply_base_url.py'), copy_root],
                                capture_output=True, text=True, timeout=30)
        check('switch apply script runs', result.returncode == 0, result.stderr[:200])
        sample_home = read('index.html', copy_root)
        sample_research = read('research/index.html', copy_root)
        check('switch canonical home', 'href="https://example.com/"' in sample_home)
        check('switch canonical research', 'href="https://example.com/research/"' in sample_research)
        check('switch og research', 'content="https://example.com/research/"' in sample_research)
        check('switch jsonld', '"url":"https://example.com/"' in sample_home)
        check('switch sitemap', '<loc>https://example.com/research/</loc>' in read('sitemap.xml', copy_root))
        check('switch robots', 'Sitemap: https://example.com/sitemap.xml' in read('robots.txt', copy_root))
        check('switch leaves zero github.io in sample pages',
              'github.io' not in sample_home and 'github.io' not in sample_research)
        check('switch body links stay relative', 'href="research/"' in sample_home)
    check('real config restored untouched', 'github.io' in read('assets/site-config.js'))
    total = sum(os.path.getsize(os.path.join(dp, n)) for dp, _, ns in os.walk(ROOT)
                for n in ns if 'screenshots' not in dp)
    print(f'site weight bytes: {total}')
    check('weight under 500KB', total < 500_000, str(total))
    server.shutdown()
    print(f'{passed} passed, {failed} failed')
    for f in failures:
        print('FAIL', f)
    return 1 if failed else 0

if __name__ == '__main__':
    sys.exit(main())
