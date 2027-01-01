# Punom Research And Development Ventures website

Version v0.3.9 interconnected links plus richer content plus Farzana Foundation rename on the v0.3.3 hi-res image upgrade on the v0.2.0 rebuild. Rebuilt from scratch on 1 January 2027 to match the approved
Cinematic Scholar concept after Hriduan judged the v0.1.0 live site a mismatch.
Push plus GitHub Pages verification for this rebuild update were authorised in the
rebuild dispatch. Custom domain connection stays skipped until Hriduan is ready.

Live address today: https://hriduan-workspace.github.io/punom-rd/

Interconnected rule v0.3.8: Punom brings people only to websites interconnected with it plus Omor Consortium as central hub. External links go only to verified live interconnected sites checked at 200 before linking. Linked today: Omor Consortium, Farzana Foundation at its live farzana-foundation address, Fawzia Agro, Prianta Boutique, Saffron Dine, DailyBasket, SwiftHaul, Lexbridge plus Community Complex. TechnoGalaxy, GameVerse, BijliBondhu, Auralyn plus UniBuddy stay names only since their github.io addresses returned 404 at check time. No dead links. No other external destinations. Farzana Foundation replaces every former foundation name across pages, footer plus documents. Richer honest content joins every header page: split story section with reused hi-res image, four step road section plus four question FAQ. Home, Ventures, About plus Contact also carry an interconnected sites strip. Assets v040 with v0.3.9 label.

Footer v0.3.7 redesign: clean premium structure on every page. Top row carries the brand lockup with one short honest planning line plus a Partner button at right on desktop. Middle grid runs four columns. Explore holds seven links. Company holds About with Publications, Careers, Contact, Privacy plus Terms. Focus areas holds four links. Omor Network lists names only in two balanced subcolumns of seven plus six with zero descriptors. Farzana Foundation independence sits on one full width line. Bottom bar runs copyright left with version pill centre plus Share right. Descriptor text, principles text, status lists plus duplicate focus blocks are removed from footer markup. Phone runs brand full width with Explore plus Company side by side at 34px rows. Focus plus Network run as compact full width strips with gold separators. Light panel separation strengthens with a deeper warm sand gradient plus a stronger gold top border. Header stays at the v0.3.6 compact form. Assets v038 with v0.3.7 label. Footer height estimate runs about 455px on desktop plus desktop-view width near 980px. True phone width near 375px estimates about 770px from CSS geometry since thirteen network names plus thirteen column links stack in strips. Visual proof rests on the next browser pass plus phone retest.

Footer spacing v0.3.4: desktop padding 28px top with 18px bottom. Grid gap 16px rows with 24px columns. Heading margin 6px. Link rows hold 44px tap targets through padding inside each link. Explore links plus Company links sit in two tight columns. Duplicate planning plus focus notes stay hidden. Network rows use a 2px row gap. Bottom bar margin 16px with 12px top padding. Mobile padding 24px top with 16px bottom. Stacked columns use a 16px gap with small top dividers. TV gap stays capped at 18px rows with 28px columns.

## Locked design

Cinematic Scholar. Dark theme is cinematic navy with violet, cyan plus gold.
Light theme is pearl ivory with navy. Both themes carry identical content with
identical module order. Oversized serif display type pairs with a clean sans body.
Hero plus labs scenes are hi-res concept photographs embedded in assets/images.css. Dimensions: hero dark 2048x1152, hero light 2048x1152, labs 2288x1088, prototypes 2288x1088, publications 2048x1152, research 2000x1120, ventures 2048x1152, quality 86. Loading performance: one versioned images.css carries all seven images, the browser caches it once per version, every page then reuses the cache with zero extra image requests. No Bangladesh map appears anywhere on the site. Bangladesh appears in text only.
No living creatures appear anywhere. Zero external requests. System fonts only.

Home modules in concept order: header with gradient P monogram, hero with Invent,
Prove plus Build lines, floating glass cards, four pillar cards, research pillars
heading with working filter chips, approach section, labs wide card, stats row,
partner enquiry, network footer.

Routes with clean trailing slash URLs: home, research, labs, ventures, prototypes,
publications, careers, about, contact. Custom 404 uses the same design system.
Internal links stay clean with relative paths so the GitHub Pages project subpath
works today with a future root domain tomorrow.

## Asset versioning plus self-sufficient SVG

Every asset reference carries a version query. Current release uses v034 on the
stylesheet, both scripts plus the favicon. Bump the version on every release so a
returning visitor never pairs new HTML with stale cached CSS. Every inline SVG is
self-sufficient: width plus height plus fill plus stroke attributes live in the
markup. Icon SVGs carry fill none with stroke currentColor in markup. Scene shapes
plus gradient stops carry presentation attributes in markup. Theme CSS refines
these values per theme as a second layer only. Correct rendering never depends on
external CSS arriving. Tests assert every SVG is sized with fill plus stroke, every
asset reference is versioned, plus no brown hex sits in gradient definitions.

## Truth guardrails

Punom is in the planning stage. Nothing is incorporated yet. Hamim is planned as
Managing Director plus Chief Technology Officer with a planned 2 percent share.
Omor Consortium holds a planned 98 percent. Contact address stays Not stated.
The enquiry form prepares a summary on the visitor device only. Publications shelf
stays honestly empty. No invented ratings, clients, statistics, prices or dates.

## One central base URL

Single source of truth: `assets/site-config.js`, key `baseUrl`.
Current value: `https://hriduan-workspace.github.io/punom-rd`

Two layers read that one value:

1. Runtime dynamic layer. Every page loads the config before `assets/site.js`.
   On load the script sets the canonical tag, Open Graph URL, structured data URL
   plus share link from `baseUrl` in real time.
2. Static apply layer for crawlers. `python3 tools/apply_base_url.py` rewrites
   canonical tags, Open Graph URLs, JSON-LD, `sitemap.xml` plus the robots sitemap
   line from the same value. Crawlers may skip JavaScript, so this layer matters.

Internal body links carry zero hard-coded host names. Tests prove the switch path
on a temporary copy with a sample domain, then leave the real config untouched.

### Later custom domain, exact steps

1. Connect the domain in GitHub repository Settings, then Pages, then Custom domain.
   Add the DNS records GitHub shows at the domain provider. Wait for the HTTPS
   certificate, then keep Enforce HTTPS on.
2. Edit one line: `baseUrl` in `assets/site-config.js`. Use the new domain with
   no trailing slash.
3. Run `python3 tools/apply_base_url.py`.
4. Run `python3 tests/run_tests.py`.
5. Push the snapshot to main. Pages redeploys from main root.
6. Verify the new domain home page, key routes, canonical tags, sitemap plus 404.

Hosting move later follows the same path. Point hosting at these static files,
set `baseUrl` once, run the apply script, then deploy the same folder.

## Run locally

Serve this folder with any static server, for example:
`python3 -m http.server 8000` then open `http://localhost:8000/`.

## Tests

`python3 tests/run_tests.py` crawls every route on localhost, checks concept module
order, link resolution at root mount plus project subpath, contrast pairs, comma
rule, truth guardrails plus the base URL switch proof on a temporary copy.

## Deployment boundary

GitHub Pages serves main branch root. Each future website update still needs
Hriduan approval before push. Drive ZIP plus PDF re-upload needs separate approval.
Screenshot pass in a real browser remains open. Headless capture in the build
environment refused to start, so no captures were faked.

## Interlink map

Header nav reaches research, labs, ventures, prototypes, publications, careers
plus contact. Footer reaches every route plus the Omor network list by name with
role. Sister company live URLs stay unclaimed until verified live. Farzana Foundation
independence is stated in the footer with connection through Omor Consortium only.

Performance budget: under 3050 KB total site weight with seven hi-res images embedded. Current weight is recorded in
TEST-REPORT.md.

## GitHub Pages cache honesty note

GitHub Pages serves HTML with a cache lifetime of about 10 minutes. Response
headers on Pages cannot be controlled from this repository. A browser profile
can therefore show stale HTML briefly after a push while curl already reads the
new file. Asset references carry a version query that bumps each release. That
version query defeats stale CSS plus JS pairing. It cannot defeat stale HTML
itself. Verify a fresh push by curl first. Wait out the cache window before
judging rendered HTML in a returning browser profile.

Current release: v0.2.7 fix cycle 7 with asset version v027. Custom domain stays
skipped. Central baseUrl in assets/site-config.js stays the single host switch.

## Concept comparison, module by module

Approved Cinematic Scholar panels compared against the build in cycle 7.
Deviations found were fixed in this cycle unless a truth rule or programme
mandate overrides the concept art.

| Module | Concept | Build after cycle 7 |
| --- | --- | --- |
| Header | Logo left, nav centre, search, Sign in, gradient Partner pill | Matched, plus theme toggle kept for parity |
| Hero type | Badge, Invent Prove Build serif stack, lede, two buttons | Matched, Prove gradient italic |
| Hero scene | Full bleed lab scene behind copy, chip foreground, arm right | Exact generated concept photo edge to edge, left scrim, subject right |
| Floating cards | Three glass cards stacked right over scene | Matched position, size plus translucency |
| Pillar tiles | Four tiles directly under hero, Robotics tinted | Tiles kept, Robotics tint kept |
| Filter | Pillars heading left, filter pills right, below tiles | Heading plus filter above tiles, usability deviation documented |
| Approach | Intro left, three tall cards, Join gradient button | Matched, detail lines fill interiors |
| Labs wide card | Copy left, lab image right, chip bottom right | Exact labs photo, chip bottom right over photo |
| Stats | Four plain columns, no band borders | Matched, borders removed |
| Partner | Heading left, buttons right, plain ground | Matched plain with summary list removed |
| Footer | Minimal single line in concept art | Network footer kept by programme mandate, lightened |
| Buttons | Explore violet cyan, Partner outline, Join plus Start violet gold | One system: violet cyan primary, gold outline secondary |
| Background | Deep navy dark, pearl cream light | Matched #050816 plus #f7f2e7 |
| Trust row | Avatar circles plus star rating in concept art | Text only, fake rating refused by truth rule |


## Fix cycle 9 polish

Browser pass 9 rated cycle 8 at 8.7 of 10 dark plus 8.2 of 10 light.
Gradient words now run gold to ivory in dark plus amber gold in light.
Prove keeps a subtle violet to gold signature on home only. Primary
calls keep concept violet to cyan. Card strips are single gold hairlines.
Icons are duotone navy plus gold. Closing blocks vary per subpage with
page specific partner copy, labs headings, labs copy plus photo crops.
Footer network lightens. Explore gains a focus areas list. Ownership
note shortens. Light cards turn warm ivory gold. Light hero image layer
gains saturation plus contrast. Floating cards gain border plus shadow.
Subpage photos gain a gold hairline frame plus soft shadow, with a
brightness lift in light theme. Assets bump to v030.
