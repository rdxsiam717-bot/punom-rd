# Test report — Punom website v0.2.0 Cinematic Scholar rebuild

Date: 1 January 2027. Command: `python3 tests/run_tests.py`.
Result: 1294 passed, 0 failed. Site weight 176039 bytes against a 500 KB budget.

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
  light text 16.00, light muted 6.60, light gold 5.75, white on violet 6.34.
  Every pair clears 4.5 to 1.
- Central base URL checks: canonical, Open Graph, JSON-LD, sitemap plus robots all
  match the one config value. Page bodies carry zero hard-coded host links.
- Domain switch proof: a temporary copy with a sample domain in config plus the
  apply script updates canonical, Open Graph, JSON-LD, sitemap plus robots
  consistently. Body links stay relative. Real config stays untouched.

## Open visual gate

Headless browser capture in the build environment refused to start in earlier
checks. No screenshots were faked. A real browser visual pass in both themes at
mobile, tablet, laptop, PC plus TV widths remains owed after deployment.
