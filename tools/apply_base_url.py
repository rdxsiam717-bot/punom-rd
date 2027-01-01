#!/usr/bin/env python3
"""Rewrite every absolute URL from the one central config value.

Source of truth: assets/site-config.js key baseUrl.
Rewrites canonical tags, Open Graph URLs, JSON-LD url, sitemap locations
plus the robots sitemap line. Internal page links stay clean and relative.
Usage: python3 tools/apply_base_url.py [site-root]
"""
import os, re, sys

ROUTES = ['', 'research/', 'labs/', 'ventures/', 'prototypes/',
          'publications/', 'careers/', 'about/', 'contact/']
PAGES = ['index.html', 'research/index.html', 'labs/index.html',
         'ventures/index.html', 'prototypes/index.html',
         'publications/index.html', 'careers/index.html',
         'about/index.html', 'contact/index.html', '404.html']

def read_base(root):
    with open(os.path.join(root, 'assets/site-config.js'), encoding='utf-8') as f:
        text = f.read()
    m = re.search(r'baseUrl:\s*"([^"]+)"', text)
    if not m:
        raise SystemExit('baseUrl not found in assets/site-config.js')
    return m.group(1).rstrip('/')

def apply(root):
    base = read_base(root)
    changed = 0
    for page in PAGES:
        path = os.path.join(root, page)
        with open(path, encoding='utf-8') as f:
            html = f.read()
        def canon(m):
            return f'{m.group(1)}href="{base}/{m.group(2)}"'
        html = re.sub(r'(<link rel="canonical" data-route="([^"]*)" )href="[^"]*"',
                      lambda m: f'{m.group(1)}href="{base}/{m.group(2)}"', html)
        html = re.sub(r'(<meta property="og:url" data-route="([^"]*)" )content="[^"]*"',
                      lambda m: f'{m.group(1)}content="{base}/{m.group(2)}"', html)
        html = re.sub(r'("url":")[^"]*(")', rf'\g<1>{base}/\g<2>', html)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        changed += 1
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + ''.join(f'<url><loc>{base}/{r}</loc></url>\n' for r in ROUTES)
               + '</urlset>\n')
    with open(os.path.join(root, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(sitemap)
    robots = ('User-agent: *\nAllow: /\n'
              f'Sitemap: {base}/sitemap.xml\n')
    with open(os.path.join(root, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(robots)
    print(f'baseUrl {base} applied to {changed} pages plus sitemap.xml plus robots.txt')
    return base

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    apply(root)
