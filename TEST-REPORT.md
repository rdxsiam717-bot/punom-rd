# Test report — Punom website v0.1.0 local checkpoint

Date: 31 December 2026. Re-run 1 January 2027 after Hriduan approved the v0.1.0 direction.
Command: `python3 tests/run_tests.py`. Result: 78 of 78 checks passed on both runs.
No push. No deployment. No Drive upload. Direction approval is not a push instruction.

## Weaknesses first

- Screenshot evidence: NOT captured. The only browser binary in this VM refuses direct headless
  startup under its sandbox policy, so dark plus light layouts at mobile, tablet, laptop, PC
  plus TV widths are verified by responsive CSS rules plus contrast maths only. A real browser
  visual pass remains an open launch gate. The screenshots folder is therefore empty.
- Domain: Not stated. Canonicals, social URLs plus sitemap locations are relative clean routes.
  Absolute host replacement is a documented launch step after domain approval.
- Contact address: Not stated. The form prepares a local summary and sends nothing.
- Publications shelf: honestly empty. No research output exists yet.
- Keyboard path plus 200 percent zoom: built to standard, not yet exercised in a real browser.

## Measured results

- Routes crawled on localhost with status 200: `/`, `/research/`, `/ventures/`,
  `/publications/`, `/about/`, `/contact/`, plus assets, robots, sitemap plus 404 page.
- Internal links found: 8 unique targets. All resolve. Zero file-name links in navigation or
  body. Trailing slash consistent on every directory link.
- Every route: one h1, lang plus viewport present, canonical equals its clean route, skip link,
  theme toggle plus network footer present, labelled illustrations carry aria-labels.
- Titles unique across 6 routes. Descriptions unique across 6 routes.
- Sitemap lists all 6 routes with trailing slash plus no file-name entries. Robots allows crawl.
- Comma rule scan across site text files: 0 violations.
- Placeholder host scan: 0 hits. Banned term scan: 0 hits. Fake contact email scan: 0 hits.
- Truth guardrails present: planning stage, nothing incorporated, domain Not stated.

## Contrast ratios

| Pair | Ratio | Minimum |
| --- | --- | --- |
| Dark text on background | 17.67 to 1 | 4.5 to 1 |
| Dark muted on background | 11.29 to 1 | 4.5 to 1 |
| Dark accent on background | 11.73 to 1 | 4.5 to 1 |
| Dark gold on background | 11.08 to 1 | 4.5 to 1 |
| Light text on background | 15.20 to 1 | 4.5 to 1 |
| Light muted on background | 7.79 to 1 | 4.5 to 1 |
| Light accent on background | 5.24 to 1 | 4.5 to 1 |
| Light gold on background | 5.30 to 1 | 4.5 to 1 |
| White on violet button | 5.70 to 1 | 4.5 to 1 |

## Performance

Site weight measured at 101,848 bytes on the 1 January 2027 re-run, against a 300 KB budget.
System fonts only. Zero external requests. Inline SVG illustrations.

## Not done

- No GitHub push. No deployment. No Drive upload. Explicit push approval still required.
- No screenshot pass, for the reason stated under weaknesses.
- No live URL verification, because nothing is live.
