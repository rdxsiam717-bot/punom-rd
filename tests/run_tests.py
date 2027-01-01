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
        allowed_ext = {'omor-consortium','farzana-foundation','fawzia-agro','prianta-boutique','saffron-dine','dailybasket','swifthaul','lexbridge','community-complex'}
        ext_slugs = set(re.findall(r'hriduan-workspace\.github\.io/([a-z0-9-]+)/', body))
        check(f'route {route} external links only verified interconnected', ext_slugs <= allowed_ext, str(ext_slugs))
        check(f'route {route} theme toggle', 'id="theme-toggle"' in html)
        check(f'route {route} skip link', 'Skip to content' in html)
        check(f'route {route} logo wordmark present', 'RESEARCH AND DEVELOPMENT' in html and 'VENTURES' in html)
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
    check('home hero exact photo scene', 'hero-scene' in home and 'float-card fc-1' in home)
    check('home labs exact photo scene', 'labs-scene labs-photo' in home and 'PLANNING STAGE' in home)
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
    check('network footer names only balanced', 'foot-network' in home and 'parent group in planning' not in home)
    check('stats label clean', 'Stage &mdash; planning' not in alltext)
    for token in ['backdrop-filter:blur(18px)','scroll-margin-top:96px','ul.network','page-hero-grid',
                   'backdrop-filter:blur(16px)','.float-card{width:min(228px,58%)']:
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
        asset_refs += re.findall(r'assets/(?:site\.css|images\.css|site\.js|site-config\.js|favicon\.svg)[^"]*', read(f))
    check('every asset reference versioned v040',
          bool(asset_refs) and all(r.endswith('?v=040') for r in asset_refs),
          f'{len(asset_refs)} refs')
    brown = ['#c9930a', '#7d5c14', '#92400e', '#78350f', '#a16207', '#854d0e']
    grad_defs = ' '.join(re.findall(r'linear-gradient\([^)]*\)', css)).lower()
    check('no brown hex in gradient definitions',
          not any(b in grad_defs for b in brown))
    check('light gradient saturated stops',
          '#0891b2 0,#7c3aed 45%,#eab308 78%,#facc15 100%' in css)
    orders = set()
    for n in ['research','labs','ventures','prototypes','publications','careers','about','contact']:
        mm = re.search(r'data-close-order="([^"]+)"', read(f'{n}/index.html'))
        if mm: orders.add(mm.group(1))
    check('closing order genuinely varies per page', len(orders) >= 5, str(sorted(orders)))
    check('labs scene light panel token',
          '[data-theme=light] .labs-scene{background:linear-gradient(140deg,#8fbde9,#d9c8f2)}' in css)
    check('network footer subordinate',
          'ul.network{font-size:11px' in css and 'opacity:.62' in css)
    check('float card capped', '.float-card{width:min(228px,58%);max-width:228px' in css and 'max-height:104px' in css)
    check('partner pill fixed height', '.btn-head{height:46px;min-height:46px' in css)

    # v0.2.3 fix cycle 3
    check('grad gold final quarter dark',
          '#22d3ee 0,#8b5cf6 45%,#f5c542 78%,#ffd970 100%' in css)
    check('grad gold final quarter light',
          '#0891b2 0,#7c3aed 45%,#eab308 78%,#facc15 100%' in css)
    grad_all = ' '.join(re.findall(r'\.grad-text\{[^}]*\}', css)).lower()
    check('grad stops carry no brown family hex',
          not any(b in grad_all for b in ['#8a6108', '#b45309', '#92400e', '#78350f', '#a16207', '#854d0e', '#c9930a']))
    check('secondary gold button navy text',
          '.btn-gold{background:linear-gradient(92deg,#f5c542,#ffd970);color:#101a38' in css)
    navy_gold = contrast('#101a38', '#f5c542')
    print(f'contrast navy on gold: {navy_gold:.2f}:1')
    check('contrast navy on gold at least 4.5', navy_gold >= 4.5, f'{navy_gold:.2f}')
    check('float cards compact translucent far right',
          'right:10px;padding:12px 14px' in css and 'rgba(24,38,88,.62)' in css
          and 'rgba(14,22,54,.55)' in css and 'backdrop-filter:blur(16px)' in css)
    check('hero exact concept photo replaces illustration', 'var(--img-hero)' in css
          and 'scene-frame' not in home)
    check('hero scrim left subject right', 'background-position:center right' in css
          and 'rgba(5,8,22,.94)' in css)
    check('floating cards true glass over photo', 'rgba(24,38,88,.38)' in css
          and 'backdrop-filter:blur(20px)' in css)
    check('hero edge to edge no scene frame', '.hero{background-image:' in css
          and 'hero-scene::after{display:none}' in css)
    check('light windows saturated', '[data-theme=light] .sc-win-g{fill:#f59e0b;opacity:.96}' in css
          and '[data-theme=light] .sc-win-c{fill:#06b6d4;opacity:.96}' in css
          and '[data-theme=light] .sc-win-v{fill:#8b5cf6;opacity:.96}' in css)
    icon_shapes = []
    for f in FILES:
        for svg in re.findall(r'<svg class="ic[^"]*"[^>]*>(.*?)</svg>', read(f), re.S):
            icon_shapes += re.findall(r'<(?:path|circle|rect|polygon|line|polyline)\b[^>]*/>', svg)
    filled_icons = [t for t in icon_shapes
                    if 'fill="' in t and 'fill="none"' not in t]
    check('every icon shape outline only', bool(icon_shapes) and not filled_icons,
          f'{len(icon_shapes)} shapes, filled {filled_icons[:3]}')
    check('icon css forces fill none', '.ic *{fill:none!important}' in css)
    check('logo lockup wide single line subtitle',
          '.logo{min-width:286px}' in css
          and '.logo-sub{font-size:10px;letter-spacing:.12em;line-height:1.3;white-space:nowrap' in css
          and '.logo-sub span{display:inline;white-space:nowrap}' in css)
    check('header icon buttons glass chrome 44px',
          '.icon-btn{width:44px;height:44px;min-width:44px;border:1px solid var(--border);background:var(--surface2)' in css
          and '.icon-btn .ic{width:20px;height:20px}' in css)
    labs_pages = [f for f in FILES if 'labs-scene' in read(f)]
    check('labs exact concept photo every labs card', bool(labs_pages) and all(
          'labs-scene labs-photo' in read(f) for f in labs_pages), str(labs_pages))
    check('labs photo css var both themes', 'var(--img-labs)' in css
          and '[data-theme=light] .labs-scene.labs-photo' in css)
    check('footer network subordinate columns',
          '.foot-grid{grid-template-columns:1.5fr .75fr .75fr .95fr}' in css
          and 'ul.network b{font-weight:500' in css)
    check('charity paragraph shortened',
          'independent charity connected through' in home and 'Farzana Foundation' in home
          and 'Punom holds no direct link' not in alltext)
    check('pages cache documented', 'about 10 minutes' in read('README.md')
          and 'about 10 minutes' in read('TEST-REPORT.md'))

    # v0.2.4 fix cycle 4
    check('wordmark subtitle single line markup no inline block',
          'style="display:block;white-space:nowrap">RESEARCH' not in alltext
          and '<span class="logo-sub"><span>RESEARCH AND DEVELOPMENT</span>' in home
          and 'logo-ventures">VENTURES</span>' in home)
    check('wordmark lockup widened nowrap css',
          '.logo{min-width:344px}' in css
          and '.logo-sub{display:block;font-size:9px;letter-spacing:.09em;line-height:1.3;white-space:nowrap' in css)
    check('grad compressed stops gold from 62 dark',
          '#22d3ee 0,#8b5cf6 35%,#f5c542 62%,#ffd970 100%' in css)
    check('grad compressed stops gold from 62 light',
          '#0891b2 0,#7c3aed 35%,#f59e0b 62%,#facc15 100%' in css)
    pv_pages = [f for f in FILES if 'page-visual' in read(f)]
    check('subpage visuals photo depth layer', len(pv_pages) >= 8 and all(
          'page-visual pv-photo' in read(f) for f in pv_pages), str(pv_pages))
    check('pv motif thinner saturated gold ring',
          '.pv-motif{stroke-width:4.5}' in css
          and '[data-theme=light] .pv-motif .g{stroke:#f59e0b}' in css)
    check('partner secondary outline explore outline kept concept',
          '<a class="btn btn-outline" href="contact/"><span class="play-ic"' in home
          and 'btn btn-outline" href="research/">Explore research' in home
          and '.btn-outline{background:rgba(245,197,66,.07)' in css)
    check('light scene deepened tokens',
          '--scene-sky1:#5b93dd;--scene-sky2:#a78bfa' in css
          and '[data-theme=light] .scene-frame{background:linear-gradient(140deg,#5b93dd,#a78bfa)}' in css)
    check('light cards tinted translucent not plain white',
          '[data-theme=light] .card,[data-theme=light] .pillar{background:linear-gradient(160deg,rgba(255,255,255,.84),rgba(214,228,250,.74))' in css)
    check('hero copy clear of subject max width', '.hero-copy{max-width:560px}' in css)
    check('pillar tints consistent hot subtler',
          '.pillar{background:linear-gradient(160deg,rgba(124,58,237,.15)' in css
          and '.pillar.hot{background:linear-gradient(160deg,rgba(124,58,237,.24)' in css)
    check('section rhythm tightened',
          'section.block{padding:clamp(34px,4.4vw,58px) 0}' in css
          and 'footer.site{margin-top:0;padding-top:44px}' in css)
    check('sticky header opaque glass',
          '--header-bg:rgba(5,10,30,.93)' in css
          and '--header-bg:rgba(250,247,240,.95)' in css
          and 'backdrop-filter:blur(24px) saturate(1.45)' in css)
    check('footer four clean columns brand line',
          '.foot-cols{display:grid;grid-template-columns:.8fr .8fr 1fr 1.7fr' in css
          and 'Nothing is incorporated yet.' in home)

    # v0.2.5 fix cycle 5
    check('subpage heroes single clean chip no skeleton clutter', len(pv_pages) >= 8 and all(
          'pv-chip-a' in read(f) and 'pv-chip-b' not in read(f) and 'pv-detail' not in read(f)
          for f in pv_pages), str(pv_pages))
    check('card dead space reduced link pinned bottom',
          '.card,.pillar{display:flex;flex-direction:column;padding:24px 24px 18px}' in css
          and '.card .explore,.pillar .explore{margin-top:auto' in css
          and 'section.block{padding:clamp(28px,3.6vw,46px) 0}' in css)
    check('dividers constrained to container',
          '[data-close-order] .partner::before{content:"";position:absolute;top:0;left:clamp(20px,4vw,56px);right:clamp(20px,4vw,56px)' in css)
    check('footer network readable size contrast',
          'ul.network{grid-template-columns:1fr 1fr;font-size:12.5px' in css
          and 'opacity:1' in css and 'ul.network b{font-size:12.5px;font-weight:600;color:var(--text)}' in css)
    check('light tint normalised robotics paler',
          '[data-theme=light] .pillar.hot{background:linear-gradient(160deg,rgba(237,231,255,.88)' in css)
    check('light gold gradient deepened amber end',
          '#0891b2 0,#7c3aed 35%,#d97706 68%,#c2740a 100%' in css)
    check('partner play icon navy on gold',
          '.btn-gold .play-ic .ic .g{stroke:#101a38}' in css)
    check('light hero floor blue violet',
          '[data-theme=light]{--scene-floor:#aebdf0}' in css)
    check('planning badge clear of arm joint',
          '.labs-chip{left:22px;right:auto;bottom:22px}' in css)

    # v0.2.6 fix cycle 6
    check('approach cards detail lines balance interior',
          home.count('class="card-detail"') == 3
          and 'Validation before building' in home
          and '.approach-intro h2.serif{font-size:clamp(32px,3.1vw,45px)' in css)
    check('labs subpage hero uses labs photo', 'page-visual pv-photo pv-labs' in read('labs/index.html'))
    check('labs wide heading varied no duplicate',
          'A bench built for' in read('labs/index.html'))
    check('partner plain no enquiry summary list', all(
          'Enquiry summary' not in read(f) and 'partner-points' not in read(f)
          for f in FILES))
    check('spacing rhythm tightened cycle6',
          'section.block{padding:clamp(24px,3vw,38px) 0}' in css
          and '.stat{padding:24px 26px}' in css)
    check('footer network lighter larger',
          'ul.network{font-size:13px;line-height:1.62;gap:10px 20px}' in css
          and 'ul.network b{font-size:13px;font-weight:500' in css)
    check('light scene calmed pearl sky violet windows saturated',
          '--scene-sky1:#b9d3ef;--scene-sky2:#ded1f2' in css
          and '[data-theme=light] .scene-frame{background:linear-gradient(140deg,#c3d9f2,#e2d6f4)}' in css
          and '[data-theme=light] .sc-win-g{fill:#f59e0b;opacity:.96}' in css)

    check('concept hero full bleed scene copy over panel',
          'class="hero-copy"' in home and '.hero-scene{position:absolute;inset:0' in css
          and '.scene-frame{border-radius:0;border:0' in css)
    check('pillars heading filter above tiles usability order',
          home.find('Four pillars. One applied mindset.') < home.find('class="pillars"'))
    check('one button system violet cyan primary gold outline',
          'btn btn-gold' not in alltext and '#b45309' in css
          and '.btn-grad{background:linear-gradient(92deg,#7c3aed,#2563eb 55%,#06b6d4);color:#fff}' in css)
    check('concept labs chip bottom right stats plain partner plain',
          '.labs-chip{left:auto;right:22px;bottom:22px}' in css
          and '.stats{border-top:0;border-bottom:0}' in css
          and '.partner-card{background:none;border:0;box-shadow:none' in css)
    check('concept backgrounds navy pearl',
          '[data-theme=dark]{--bg:#050816' in css and '[data-theme=light]{--bg:#f7f2e7' in css)
    # v0.2.7 exact concept images
    import base64 as _b64, hashlib as _hl
    images_css = read('assets/images.css')
    uris = re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)', images_css)
    check('seven exact concept images embedded', len(uris) == 7, str(len(uris)))
    hashes = sorted(_hl.sha256(_b64.b64decode(u)).hexdigest() for u in uris)
    check('embedded images decode to exact approved bytes', hashes == sorted([
        '640c20d98034907ea096aec060a1b55f6d31032e4eacbb905517f988812a182c',
        '45dfc775c06990b4bbad1a207da7932a81c934bfd6622c0826f7c1c9bb6367d8',
        '1bd5339f99d9d66cf9902c714a028de9c64b2e878fab6e49c93e3c04644996eb',
        '40957614eb95c3651228f22942a6d3900c754f801f2d0b650bca7d56380a69f6',
        '799004a5f72bbeab1ffbc914d785c2e36d8e113574451b81cb78d7bf3457c606',
        'ebb5db6da594ad5ae5ea65d582d051162aa001257df6a7a129e79aba4906085e',
        'f12cccf78e6409a04e85033fa75ef6f01e5053654fb980ee5c492c94cd35dd5c']), str(hashes))
    check('theme swap hero image dark light', '[data-theme=light]{--img-hero:url(' in images_css
          and '[data-theme=dark]{--img-hero:url(' in images_css)
    check('images css linked versioned every page', all('images.css?v=040' in read(f) for f in FILES))
    check('light gradient scholarly amber gold',
          '#b8860b 68%,#c9a227 100%' in css)
    check('dark depth wash below hero', '[data-theme=dark] body{background:radial-gradient' in css)
    check('footer balanced readable network cycle7',
          '.foot-grid{grid-template-columns:1.25fr .82fr .82fr 1.35fr;gap:32px}' in css
          and 'ul.network b{display:block;font-size:12.5px;font-weight:600;color:var(--text)}' in css)
    # v0.2.7 responsive width matrix
    for w in ['2560px','1920px','1440px','1024px','768px','375px','340px']:
        check(f'responsive breakpoint {w} present', f'@media (min-width:{w})' in css or f'@media (max-width:{w})' in css)
    check('no fixed height clipping float cards', '.float-card{max-height:none;overflow:visible}' in css)
    check('hero cards stack below copy at tablet and phone',
          '.hero-scene{position:static;display:flex;flex-direction:column' in css
          and '.float-card{position:static;width:min(340px,100%)' in css)
    check('grids collapse cleanly min width zero',
          '.pillars>*,.grid-3>*,.approach-grid>*,.foot-grid>*{min-width:0}' in css)
    check('header collapses nav then search at smallest width',
          '@media (max-width:1180px){nav.main{display:none}' in css
          and '#search-btn{display:none}' in css)
    check('width matrix documented', 'Width matrix' in read('TEST-REPORT.md')
          and '2560' in read('TEST-REPORT.md'))

    # v0.2.8 fix cycle 8
    check('oval chip stretch removed top auto', '.pv-chip-a{top:auto;bottom:20px;left:20px;height:auto;max-height:48px' in css)
    for page,cls in [('research','pv-research'),('ventures','pv-ventures'),('publications','pv-publications'),('prototypes','pv-prototypes'),('labs','pv-labs'),('about','pv-about'),('careers','pv-careers'),('contact','pv-contact')]:
        check(f'distinct photo class {page}', f'page-visual pv-photo {cls}' in read(f'{page}/index.html'))
    check('distinct image vars defined', all(v in images_css for v in ['--img-research','--img-ventures','--img-publications','--img-prototypes']))
    check('footer planning line in brand row', home.find('foot-line') < home.find('EXPLORE'))
    check('footer company clutter removed', 'Planned ownership design.' not in home)
    check('footer network lighter hierarchy cycle8', 'ul.network b{display:inline;font-size:12px;font-weight:600;color:var(--muted)}' in css)
    check('light card separation stronger', '[data-theme=light] .card,[data-theme=light] .pillar{background:linear-gradient(160deg,rgba(255,255,255,.96)' in css)
    check('partner gradient restraint gold italic final word', all('gold-italic">together.</em>' in read(f) for f in FILES if 'Partner enquiry' in read(f)))
    check('light hero stronger left scrim', 'rgba(247,242,231,.98) 0,rgba(247,242,231,.90) 38%' in css)
    # v0.2.9 fix cycle 9
    check('scholar gradient gold to ivory dark', '.grad-text{background:linear-gradient(92deg,#d9a420 0,#f5c542 52%,#f7f2e7 100%)' in css)
    check('scholar gradient amber gold light', '[data-theme=light] .grad-text{background:linear-gradient(92deg,#a87c0a 0,#c2740a 55%,#b8860b 100%)' in css)
    check('prove signature violet gold home only', 'grad-text grad-signature">Prove.' in home and '.grad-signature{background:linear-gradient(92deg,#8b5cf6' in css)
    check('card gold hairline strips', '.card::before{content:"";position:absolute;inset:0 0 auto 0;height:2px' in css and '#c9a227 22%' in css)
    check('icons duotone gold', '.pillar .p-icon,.card .c-icon{color:#c9a227}' in css and '.ic .a{stroke:#c9a227}' in css)
    check('primary cta violet cyan kept', '.btn-grad{background:linear-gradient(92deg,#7c3aed,#2563eb 55%,#06b6d4);color:#fff}' in css)
    for page,phrase in [('research','Bring a question worth proving'),('labs','Help shape a bench for proof'),('ventures','Turn validated research into products'),('prototypes','Test early builds with honest limits'),('publications','Keep the public record honest'),('careers','Grow through careful building'),('about','Build the institute with patience'),('contact','Start with honest scope')]:
        check(f'partner copy varied {page}', phrase in read(f'{page}/index.html'))
    for page,phrase in [('research','From questions to a working'),('ventures','A bench where products earn'),('prototypes','Where early builds meet real'),('publications','The bench behind the'),('careers','Learn beside the'),('about','A home for careful'),('contact','See where enquiries could')]:
        check(f'labs heading varied {page}', phrase in read(f'{page}/index.html'))
    check('labs crops varied', all(f'crop-{p}' in read(f'{p}/index.html') for p in ['research','ventures','prototypes','publications','careers','about','contact']))
    check('footer network lighter cycle9', 'ul.network{font-size:11.5px;line-height:1.5;gap:6px 16px;opacity:.86;font-weight:400}' in css)
    check('footer explore focus areas column', 'foot-col-focus' in home and 'AI and Software' in home and 'Robotics and Automation' in home)
    check('footer ownership clutter removed', 'Hamim leads' not in home)
    check('light cards warm ivory gold', '[data-theme=light] .card,[data-theme=light] .pillar{background:linear-gradient(160deg,#fffdf6,#f7ecd2)' in css)
    check('light hero saturation filter layer', 'filter:saturate(1.38) contrast(1.12)' in css)
    check('light float cards stronger', 'rgba(255,253,246,.78)' in css and 'rgba(168,124,10,.48)' in css)
    check('subpage photo gold frame light lift', '.page-visual.pv-photo{border:1px solid rgba(201,162,39,.55)' in css and 'filter:brightness(1.06) saturate(1.08)' in css)
    # v0.3.0 fix cycle 10 final polish
    check('prove gradient gold from 55 no magenta dark', '.grad-signature{background:linear-gradient(92deg,#8b5cf6 0,#7c3aed 30%,#f5c542 55%,#ffd970 100%)' in css)
    check('prove gradient gold from 55 light', '[data-theme=light] .grad-signature{background:linear-gradient(92deg,#6d3fd4 0,#7c3aed 30%,#d97706 55%,#b8860b 100%)' in css)
    check('footer network 12.5 readable both themes', 'ul.network{font-size:12.5px;line-height:1.6;gap:8px 18px;opacity:1;color:#c3cbe6}' in css and '[data-theme=light] ul.network{color:#3d4a70}' in css)
    check('footer principles clutter removed every page', all('foot-principles' not in read(f) for f in FILES))
    check('version label footer every page', all('foot-version">v0.3.9' in read(f) for f in FILES))
    check('light hero sky violet tint', 'rgba(224,232,250,.96) 0' in css and 'rgba(167,139,250,.34)' in css)
    check('light float cards opacity up', 'rgba(255,253,246,.92)' in css)
    check('light photos softened gold frame', 'filter:brightness(1.12) saturate(.82) contrast(.96)' in css and 'border:2px solid rgba(168,124,10,.65)' in css)
    check('light filter pill warm ivory gold', '[data-theme=light] .chips{background:linear-gradient(92deg,#fffdf6,#f7ecd2)' in css)
    check('light body warm navy grey', '[data-theme=light]{--muted:#54493a;--faint:#6b5d49}' in css)
    check('small dots gold navy', '.dots i:nth-child(2){background:#101a38;box-shadow:inset 0 0 0 2px #c9a227}' in css)
    check('asset version v040 images', all('images.css?v=040' in read(f) for f in FILES))
    # v0.3.1 fix cycle 11
    check('version pill small centred no stretch', '.foot-version{display:inline-flex;align-items:center;justify-content:center;height:auto;min-height:0;align-self:center;padding:2px 10px;line-height:1.4' in css and '.foot-base{align-items:center}' in css)
    check('light subpage ivory wash layer', '[data-theme=light] .page-visual.pv-photo::after{content:"";position:absolute;inset:0;z-index:1;border-radius:inherit;background:rgba(247,242,231,.28)' in css)
    check('light subpage softening filter', 'filter:brightness(1.18) saturate(.7) contrast(.94)' in css)
    check('prove antique gold dark', '.grad-signature{background:linear-gradient(92deg,#8b5cf6 0,#7c3aed 28%,#c9a227 58%,#d9a420 100%)}' in css)
    check('prove antique gold light', '[data-theme=light] .grad-signature{background:linear-gradient(92deg,#6d3fd4 0,#7c3aed 28%,#a87c0a 58%,#b8860b 100%)}' in css)
    check('footer gaps reduced tops aligned', '.foot-grid{align-items:start;gap:24px}' in css and '.foot-grid a{min-height:36px}' in css)
    check('footer microcopy 12px minimum', '.foot-focus,.foot-principles{margin-top:10px;font-size:12.5px' in css)
    check('light hero warm taupe copy', '[data-theme=light] .hero .lede{color:#54493a}' in css)
    check('light cards uniform warm tint', '[data-theme=light] .card,[data-theme=light] .pillar,[data-theme=light] .pillar.hot{background:linear-gradient(160deg,#fffdf6,#f7ecd2)}' in css)
    check('robotics border only stronger', '[data-theme=light] .pillar.hot{border:1.5px solid rgba(168,124,10,.62)}' in css)
    # v0.3.2 fix cycle 12 gradient clip regression
    final = css[css.rfind('v0.3.2 fix cycle 12'):css.rfind('v0.3.5 footer gap fix 2')]
    check('grad final layer clip after image', final.find('background-image:linear-gradient') < final.find('-webkit-background-clip:text') < final.find('background-clip:text') < final.find('-webkit-text-fill-color:transparent'))
    check('grad final layer no background shorthand', 'background:linear-gradient' not in final and 'background:' not in final.replace('background-image:','').replace('background-clip:',''))
    check('grad inline block descender room', '.grad-text,.grad-signature{display:inline-block;padding-bottom:.1em;margin-bottom:-.1em' in final)
    check('grad transparent fill both', final.count('-webkit-text-fill-color:transparent;color:transparent') >= 4)
    check('prove final gradient dark clip', '.grad-signature{background-image:linear-gradient(92deg,#8b5cf6 0,#7c3aed 28%,#c9a227 58%,#d9a420 100%);-webkit-background-clip:text;background-clip:text' in final)
    check('prove final gradient light clip', '[data-theme=light] .grad-signature{background-image:linear-gradient(92deg,#6d3fd4 0,#7c3aed 28%,#a87c0a 58%,#b8860b 100%);-webkit-background-clip:text;background-clip:text' in final)
    check('all gradient words use grad classes', all(('grad-text' in read(f)) for f in FILES))
    check('footer brand focus duplicate removed every page', all('foot-brand-focus' not in read(f) for f in FILES))
    check('cta saturation deepened', '.btn-grad{background-image:linear-gradient(92deg,#6d28d9 0,#1d4ed8 52%,#0891b2 100%)' in final)
    check('footer tap targets 44', '.foot-grid a,.foot-base a{min-height:44px}' in css and '.foot-principles a{display:inline-flex;align-items:center;min-height:44px' in css)
    check('footer phone stack clean', '@media (max-width:640px){.foot-grid{grid-template-columns:1fr;gap:28px}' in css)
    check('footer small phone network one column', '@media (max-width:380px){ul.network{grid-template-columns:1fr}' in css)
    check('baseurl renamed host', 'https://hriduan-workspace.github.io/punom-rd' in read('assets/site-config.js') and 'rdxsiam717-bot.github.io' not in read('index.html'))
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
        check('switch leaves no punom host in sample pages',
              'punom-rd' not in sample_home and 'punom-rd' not in sample_research)
        check('switch body links stay relative', 'href="research/"' in sample_home)
    check('real config restored untouched', 'github.io' in read('assets/site-config.js'))
    # v0.3.5 footer gap fix, widths 320 375 768 1024 1440 1920 2560
    check('footer compact desktop padding', 'footer.site{padding:28px 0 18px;margin-top:0}' in css)
    check('footer compact grid gap', '.foot-grid{gap:16px 24px;align-items:start}' in css)
    check('footer heading margin tight', '.foot-grid h3{margin:0 0 6px;line-height:1.3}' in css)
    check('footer links 44 padding inside', '.foot-grid a{min-height:44px;padding:2px 0;line-height:1.25;font-size:15px}' in css)
    check('footer duplicate notes hidden', '.foot-plan,.foot-focus{display:none}' in css)
    check('footer network tight rows', 'ul.network{gap:2px 16px;line-height:1.45}' in css)
    check('footer explore company two column links', '.foot-grid>div:nth-child(2),.foot-grid>div:nth-child(3){display:grid;grid-template-columns:1fr 1fr;column-gap:14px;align-content:start}' in css)
    check('footer base compact', '.foot-base{margin-top:16px;padding-top:12px;gap:6px 14px}' in css and '.foot-base a{min-height:44px;padding:6px 8px;line-height:1.25}' in css)
    check('footer tablet 768 1024 gap', '@media (max-width:1020px){.foot-grid{grid-template-columns:1fr 1fr;gap:18px 24px}}' in css)
    check('footer mobile 320 375 compact dividers', '@media (max-width:640px){footer.site{padding:24px 0 16px}.foot-grid{grid-template-columns:1fr;gap:16px}.foot-grid>div+div{border-top:1px solid var(--border);padding-top:14px}' in css)
    check('footer small phone network two tight columns', '@media (max-width:380px){ul.network{grid-template-columns:1fr 1fr;font-size:12px}' in css)
    check('footer tv 2560 gap capped', '@media (min-width:2000px){.foot-grid{gap:18px 28px}footer.site{padding:32px 0 20px}}' in css)
    check('footer label v039 every page', all('foot-version">v0.3.9' in read(f) for f in FILES))
    check('footer network three subcolumns desktop', 'ul.network{grid-template-columns:repeat(3,1fr);gap:12px 14px;line-height:1.55}' in css)
    check('footer network column widened', '.foot-grid{grid-template-columns:1.15fr .95fr .95fr 2.1fr;gap:16px 24px;align-items:start}' in css)
    check('footer descriptor clutter removed every page', all('foot-desc' not in read(f) for f in FILES))
    check('footer focus column every page', all('foot-col-focus' in read(f) for f in FILES))
    check('footer status clutter removed every page', all('foot-status' not in read(f) for f in FILES))
    check('footer mobile compact 14px network two columns', '@media (max-width:640px){.foot-grid{grid-template-columns:1fr;gap:14px}' in css and 'ul.network{grid-template-columns:1fr 1fr;gap:6px 14px}' in css)
    check('footer light divider pill contrast', '[data-theme=light] .foot-version{color:#24315c;border-color:rgba(38,54,110,.45)' in css)
    check('footer muted contrast dark raised', '.foot-grid .foot-note{color:#c3cbe6}' in css and 'ul.network{color:#d4dbf2}' in css)
    # v0.3.6 footer fix 3 plus phone screenshot fixes
    check('footer network names only 7 6 every page', all('foot-network' in read(f) and 'technology publication' not in read(f) for f in FILES))
    check('footer foundation one line full width', 'foot-foundation-line' in css and all('foot-foundation-line' in read(f) for f in FILES))
    check('footer explore seven links every page', all(read(f).count('foot-links')>=3 for f in FILES))
    check('footer panel separation stronger light', 'linear-gradient(180deg,#0c183e,#08122e)' in css and '[data-theme=light] footer.site{background:linear-gradient(180deg,#f0e2c6,#ead9b8);border-top:2px solid rgba(150,108,8,.72)' in css)
    check('footer orphan clutter gone', all('Hamim leads' not in read(f) for f in FILES))
    check('footer muted contrast raised v036', '.foot-grid .foot-note{color:#d6ddf5}' in css and '[data-theme=light] ul.network{color:#1f2c52}' in css)
    check('mobile footer explore company side by side', '.foot-cols{grid-template-columns:1fr 1fr;gap:18px 20px;padding-top:18px}' in css)
    check('mobile footer link rows 34px strips compact', '.foot-links a{min-height:34px;font-size:14.5px}' in css and '.foot-network{display:block;line-height:1.55}' in css)
    check('mobile header compact pill icons wordmark', '.icon-btn{width:40px;height:40px;min-width:40px}' in css and '.btn-head{font-size:13.5px;padding:8px 14px;min-height:40px;height:40px}' in css and '.logo-name{font-size:23px}' in css)
    check('prove gold portion strengthened light', '[data-theme=light] .grad-signature{background-image:linear-gradient(92deg,#6d3fd4 0,#7c3aed 20%,#a87c0a 46%' in css)
    # v0.3.7 footer redesign professional
    check('footer top brand partner row every page', all('foot-top' in read(f) and 'foot-partner' in read(f) and 'Partner with us' in read(f) for f in FILES))
    check('footer four columns headings every page', all(all(h in read(f) for h in ['EXPLORE','COMPANY','FOCUS AREAS','OMOR NETWORK']) for f in FILES))
    check('footer network names only no descriptors', all(all(d not in read(f) for d in ['parent group in planning','technology publication','gaming publication','energy saving products','voice technology','university platform','integrated farm in planning','fashion house in planning','restaurants in planning','supershops in planning','transport in planning','law firm in planning','community project in planning']) for f in FILES))
    check('footer network balanced 7 6 names present', all(all(n in read(f) for n in ['Omor Consortium','TechnoGalaxy','GameVerse','BijliBondhu','Auralyn','UniBuddy','Fawzia Agro','Prianta Boutique','Saffron Dine','DailyBasket','SwiftHaul','Lexbridge','Community Complex']) for f in FILES))
    check('footer clutter classes removed every page', all(all(c not in read(f) for c in ['foot-desc','foot-principles','foot-status','foot-brand-focus','foot-plan','foot-mini','network-cols']) for f in FILES))
    check('footer bottom bar copy version share', all('foot-copy' in read(f) and 'foot-version\">v0.3.9' in read(f) and 'foot-share' in read(f) for f in FILES))
    check('footer cols css four columns network two subcolumns', '.foot-cols{display:grid;grid-template-columns:.8fr .8fr 1fr 1.7fr;gap:28px' in css and '.foot-network{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}' in css)
    check('footer rows 34 desktop phone', '.foot-links a{min-height:32px}' in css and '.foot-network li{min-height:32px}' in css and '.foot-links a{min-height:34px}' in css)
    check('footer phone strips focus network', '.foot-col-focus,.foot-col-network{grid-column:1/-1}' in css and '.foot-network li{display:inline' in css)
    check('footer assets v040 every page', all('site.css?v=040' in read(f) and 'images.css?v=040' in read(f) for f in FILES))
    # v0.3.9 interconnected links plus richer content plus Farzana rename
    check('farzana foundation every page old names zero', all('Farzana Foundation' in read(f) and 'Omor Foundation' not in read(f) and 'Farzan Foundation' not in read(f) for f in FILES))
    check('consortium hub link every page', all('https://hriduan-workspace.github.io/omor-consortium/' in read(f) for f in FILES))
    check('verified sister links footer every page', all(all(u in read(f) for u in ['fawzia-agro/','prianta-boutique/','saffron-dine/','dailybasket/','swifthaul/','lexbridge/','community-complex/','farzana-foundation/']) for f in FILES))
    check('unverified sisters unlinked names only', all(all(x not in read(f) for x in ['github.io/technogalaxy','github.io/gameverse','github.io/bijlibondhu','github.io/auralyn','github.io/unibuddy']) for f in FILES))
    check('rich sections every header page', all(read(f).count('rich-block')>=3 for f in FILES if f!='404.html'))
    check('faq every header page', all(read(f).count('faq-item')>=4 for f in FILES if f!='404.html'))
    check('network strip hub pages', all('net-strip' in read(f) for f in ['index.html','ventures/index.html','about/index.html','contact/index.html']))
    check('footer label v039 assets v040', all('foot-version\">v0.3.9' in read(f) and 'site.css?v=040' in read(f) for f in FILES))
    # v0.3.3 hi-res image upgrade
    sizes = sorted(len(_b64.b64decode(u)) for u in uris)
    check('hi-res image byte sizes exact', sizes == sorted([300870,233112,308664,310292,236690,242552,321656]), str(sizes))
    check('no bangladesh map anywhere', 'bangladesh map' not in ''.join(read(f).lower() for f in FILES))
    check('images css cache note present', 'browser caches it once per version' in images_css)
    total = sum(os.path.getsize(os.path.join(dp, n)) for dp, _, ns in os.walk(ROOT)
                for n in ns if 'screenshots' not in dp)
    print(f'site weight bytes: {total}')
    check('weight under 3050KB with seven hi-res images embedded', total < 3_050_000, str(total))
    server.shutdown()
    print(f'{passed} passed, {failed} failed')
    for f in failures:
        print('FAIL', f)
    return 1 if failed else 0

if __name__ == '__main__':
    sys.exit(main())
