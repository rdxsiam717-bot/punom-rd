# Changelog

## v0.2.2 fix cycle 2 — 1 January 2027

Second browser pass rated v0.2.1 rendered 3.5 of 10 dark plus 3 of 10 light from a
broken SVG layer. Root cause was both halves together: asset references carried no
version so returning visitors could pair new HTML with stale CSS, plus every inline
SVG depended entirely on external CSS classes for size, fill plus stroke. Without
that exact CSS, icons rendered as giant solid black shapes plus scene gradient
stops defaulted black. This fix update was authorised for push plus Pages
verification only. Custom domain stays skipped.

- Every asset reference versioned v022 across all HTML. Bump each release.
- Every inline SVG self-sufficient in markup: width, height, fill plus stroke.
  Icons carry fill none with stroke currentColor. Arrows fixed at 16px in markup.
- Scene shapes plus every gradient stop carry presentation attributes. Theme CSS
  refines per theme as second layer only.
- Floating card height capped. Wordmark lines carry inline block spacing with
  larger readable type.
- Light gradient stops now cyan, violet plus saturated amber gold. No brown hex
  remains in any gradient definition.
- Closing order genuinely varies per subpage across labs, stats plus partner
  modules. Network footer smaller, muted plus subordinate.
- Labs scene panel carries explicit light plus dark background tokens. Partner
  pill fixed at 46px height inside a consistent 84px header.
- Tests assert SVG sizing, fill plus stroke, asset versioning, gradient purity,
  closing order variety, labs panel token, footer subordination plus card cap.
  Comma rule stays zero.

## v0.2.1 visual fix cycle — 1 January 2027

Real-browser visual pass rated the v0.2.0 live site 6.5 of 10 dark plus 6 of 10
light at 1920px. This fix update was authorised for push plus Pages verification
only. Custom domain stays skipped.

- Hero scene redesigned richer plus denser: layered glass lab volumes with
  reflections, detailed tilted chip with gold traces plus glow, robotic arm in
  front-left clear of the cards, constellation network, city depth layers plus
  reflective floor. Light scene saturation raised so it reads cinematic on
  pearl ivory with no near-white windows plus no stark chip wedge.
- Labs bench scene enriched with detailed monitors, equipment plus front arm.
- Floating cards are now narrower translucent glass with backdrop blur plus
  inner highlight. Scene subject stays visible.
- Every emoji plus stock glyph replaced with one custom line-icon SVG set.
  Same stroke width. Violet, cyan plus gold duotone throughout.
- Module order fixed: research pillars heading plus filter chips now precede
  the pillar cards. Dead gap removed. Section rhythm tightened.
- Header wordmark set as two clean tracked lines. Search plus theme are proper
  44px glass icon buttons. Home carries no active nav underline.
- Light gradient tails fixed to cyan, violet plus true gold. No muddy rust.
- Subpages gained per-page hero visuals plus varied closing emphasis. Network
  footer lightened into a compact two-column list.
- Stats labels cleaned. Sections carry scroll margin under the sticky header.
- Tests updated for the new order plus icon system. Comma rule stays zero.

## v0.2.0 Cinematic Scholar rebuild — 1 January 2027

Hriduan judged the v0.1.0 live site a mismatch with the approved design. The site
was rebuilt from scratch in the Cinematic Scholar design with push plus GitHub
Pages verification authorised for this rebuild update only. Custom domain stays
skipped until Hriduan is ready.

- Header with gradient P monogram, serif wordmark, full concept nav, search panel,
  theme toggle, Sign in plus gradient Partner pill. Mobile menu works.
- Hero with badge, Invent, Prove plus Build display lines, gradient italic Prove,
  dual pill calls to action, trust line with no invented ratings.
- Cinematic lab hero scene as themed inline SVG: glass lab, tilted microchip with
  gold circuitry, robotic arm, constellation network, city glow, reflective floor.
- Three floating glass cards over the hero scene.
- Four pillar cards with edge glow plus a highlighted fourth card.
- Research pillars heading with functional filter chips.
- Approach section with venture studio, publications plus safety cards.
- Labs wide card with lab bench scene plus planning stage chip.
- Stats row, partner enquiry section, network footer with Foundation note.
- New routes labs, prototypes plus careers join research, ventures, publications,
  about plus contact. Nine clean routes plus custom 404.
- Dark plus light parity with identical content plus module order. Theme persists.
- Central base URL config in assets/site-config.js drives canonical tags, Open
  Graph URLs, structured data, share links, sitemap plus robots. Runtime script
  applies it on load. tools/apply_base_url.py applies it statically for crawlers.
  Domain switch proof runs in the test suite on a temporary copy.
- Truth guardrails kept: planning stage, nothing incorporated, planned shares,
  contact Not stated, local-only enquiry form, honestly empty publications.

## v0.1.0 GitHub Pages preparation — 1 January 2027

Relative link conversion for the project subpath. Pages enabled from main root.
Live verification passed on all routes. Superseded in design by v0.2.0.

## v0.1.0 checkpoint — 31 December 2026

First local build with six routes. Direction approved 1 January 2027. Push
approved 1 January 2027. Read-back verified on GitHub.
