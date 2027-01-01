# Punom Research And Development Ventures website

Checkpoint v0.1.0. Built 31 December 2026. No Drive upload yet.
Direction approved by Hriduan on 1 January 2027. Push to GitHub approved by Hriduan on
1 January 2027 for this website update only. GitHub Pages enablement approved by Hriduan
on 1 January 2027. Custom domain plus Drive upload still wait for separate decisions.

## Purpose

Public website for Punom Research And Development Ventures, the planned research plus venture
building arm of the Omor Consortium network. Punom is in planning. Nothing is incorporated.
The site publishes planned focus areas, working principles plus the venture pathway. It claims
no clients, revenue, team size, testimonials, statistics, prices or legal status. Unknown
fields read Not stated. Planning estimates stay labelled.

## Locked design

Cinematic Scholar. Dark mode uses cinematic navy, violet, cyan plus gold. Light mode uses
pearl ivory plus navy. Oversized serif display type mixes with a clean sans. Glass panels stay
restrained. Numbered sections plus fine hairlines carry the scholar character. Dark plus light
share identical content plus identical module order. The theme choice persists on the device.

Approved concept image lives outside this folder at
`../ui-concepts-2026-12-31/media-generation-adapt-the-referenced-cinematic-0-b414b05e-ee9c-4887-9769-720e74ee9e69.webp`.
Concept artwork details such as invented domains plus star ratings were deliberately not used.

## Structure

Clean directory URLs with trailing slash everywhere. No file-name links in navigation,
canonicals, sitemap or social cards. The custom not-found page is the single file-name route.

- `/` home with hero, pillars, approach, lab panel plus partner enquiry band
- `/research/` four planned pillars plus the questions each pillar must prove
- `/ventures/` three venture gates plus adjacent themes including BijliBondhu
- `/publications/` honest empty record plus publication standard
- `/about/` stage, planned ownership design plus principles
- `/contact/` local enquiry summary builder. Public address: Not stated
- `/404.html` custom not-found page with section search plus home route
- `assets/site.css` design tokens plus responsive layout
- `assets/site.js` theme toggle, mobile menu, pillar filter, reveal, enquiry summary
- `assets/favicon.svg` letter mark
- `robots.txt` plus `sitemap.xml` with relative locations until domain approval
- `tests/run_tests.py` standard library test suite
- `screenshots/` reserved for visual evidence. Empty at this checkpoint, see TEST-REPORT.md

## Canonical plus domain decision

Domain: Not stated. Canonicals, Open Graph URLs plus sitemap locations therefore use clean
relative routes. Internal links plus asset references are relative too: the home page uses
paths such as `assets/site.css` plus `research/`, depth one pages use `../assets/site.css`
plus `../research/` plus `../` for home. The same files therefore work at a domain root plus
under the GitHub Pages project subpath. No placeholder host is presented as live. After a
custom domain decision, replace relative locations with the single approved absolute host,
choose apex or www once, then re-run tests.
Known limitation: the custom not-found page uses relative links too. It resolves correctly
when served at the site root plus one level deep. At a deeper unknown address its stylesheet
plus links can miss, because a static page cannot know its serving depth without a known
host or subpath. The page text plus section search still render in that case.

## Local run

```bash
cd website
python3 -m http.server 8765
```

Open `http://127.0.0.1:8765/` in a browser. No build step. No dependencies. No network calls
from the page itself. No tracking.

## Tests

```bash
python3 tests/run_tests.py
```

The suite crawls every route on localhost, resolves internal links, checks clean URL rules,
unique titles plus descriptions, one h1 per page, skip link, theme toggle, network footer,
labelled illustrations, sitemap, robots, comma rule, placeholder hosts, banned terms, truth
guardrails, token contrast in both themes plus the performance budget. Results for this
checkpoint sit in TEST-REPORT.md.

## Performance budget

Total site weight budget: under 300 KB excluding screenshots. This checkpoint measures about
92 KB. System font stacks only. Zero external requests. Illustrations are inline SVG.

## Interlink map

- Home links to research, ventures, publications, about plus contact.
- Research links to BijliBondhu by name plus role in copy. Live URL pending approval.
- Ventures links to contact plus names BijliBondhu as the adjacent network theme.
- Every page footer lists the Omor Consortium network by name plus role. Live URLs stay
  pending approval, so no address is claimed.
- The independent charity Foundation connects through Omor Consortium only. The footer states
  independence plus separate accounts. No direct Foundation link is offered from Punom.
- After approval, footer entries gain live URLs matching the approved business structure.

## Accessibility notes

Skip link on every page. Visible focus ring in both themes. Tap targets at least 44 px.
Reduced motion respected. Heading order starts at one h1 per page. Illustrations carry
aria-labels. Layout reflows from mobile through tablet, laptop, PC plus TV widths with a
wider measure on very large screens.

## Deployment boundary

Push to main approved by Hriduan on 1 January 2027 for this website update only. GitHub
Pages enablement approved by Hriduan on 1 January 2027. Custom domain steps still wait
for a separate decision. After that decision only: set the custom domain in Pages settings,
add documented DNS records, enforce HTTPS after certificate issuance, then verify live URL,
title, canonical, sitemap, robots, key routes, theme parity, mobile layout plus interlinks
before reporting live. Rollback stays a revert commit plus redeploy with live verification.
CNAME file only where the publishing source requires it. Never guessed.

## Acceptance gates

- Direction approved by Hriduan on 1 January 2027 for this website update only
- Push approval recorded 1 January 2027 for this website update only
- GitHub Pages enablement approval recorded 1 January 2027
- Domain decision plus absolute canonicals still open
- Visual screenshot pass in a real browser
- Drive ZIP upload plus PDF upload to the corresponding Drive folder
- Live URL verification after deployment
