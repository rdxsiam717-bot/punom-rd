# Test report — Punom website v0.2.2 fix cycle 2

Date: 1 January 2027. Command: `python3 tests/run_tests.py`.
Result: 1321 passed, 0 failed. Site weight 368846 bytes against a 500 KB budget.

## Coverage

- Localhost crawl of nine clean routes, each returning 200 with one h1, unique
  title, unique description, theme toggle, skip link, logo wordmark plus partner
  pill.
- Every internal link resolves at root mount. Every relative link stays contained
  under the project subpath mount.
- Home concept module order asserted from badge through partner enquiry.
- Filter chips, pillar categories, hero scene plus labs scene presence asserted.
- Truth guardrails asserted: planning stage, planned shares, contact Not stated,
  local-only form, honestly empty publications, Foundation independence.
- Comma rule scan across shipped HTML, CSS, JS, XML, text, SVG, Markdown plus
  Python files: zero violations.
- Contrast pairs measured: dark text 17.40, dark muted 9.32, dark gold 11.78,
  light text 16.00, light muted 6.60, light gold 5.17, white on violet 6.34.
  Every pair clears 4.5 to 1.
- Central base URL checks: canonical, Open Graph, JSON-LD, sitemap plus robots all
  match the one config value. Page bodies carry zero hard-coded host links.
- Self-sufficient SVG layer asserted: every SVG carries width, height, fill plus
  stroke in markup. Every icon carries fill none with stroke currentColor. Arrow
  icons are 16px in markup. Every gradient stop carries stop-color.
- Asset versioning asserted: every stylesheet, script plus favicon reference ends
  with the v022 version query.
- Gradient purity asserted: no brown hex in any gradient definition. Light stops
  are cyan, violet plus saturated amber gold.
- Closing order variety, labs light panel token, subordinate network footer,
  capped floating card plus fixed partner pill height asserted.
- Domain switch proof: a temporary copy with a sample domain in config plus the
  apply script updates canonical, Open Graph, JSON-LD, sitemap plus robots
  consistently. Body links stay relative. Real config stays untouched.

## Open visual gate

Headless browser capture in the build environment refused to start in earlier
checks. No screenshots were faked. A real browser visual pass in both themes at
mobile, tablet, laptop, PC plus TV widths remains owed after deployment.

## v0.2.1 fix cycle evidence

- Module order test now proves heading plus filter precede pillar cards.
- Zero emoji or stock glyph entities across all pages. Line icons on every page.
- Home carries no active nav item. Subpage active states stay correct.
- Per-page hero visuals plus varied closing emphasis verified by tests.
- Compact two-column network footer verified by tests.
- Contrast pairs all at least 4.5 to 1 in both themes.
- Mobile width cannot be screenshot-verified in this VM. CSS breakpoints at
  1180px, 1020px plus 640px are checked by tests only. Phone retest still owed.
