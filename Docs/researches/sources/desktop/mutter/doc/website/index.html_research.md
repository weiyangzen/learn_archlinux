# Research: sources/desktop/mutter/doc/website/index.html

Source group: `group-011571-68da4fed8092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/doc/website/404.html`

- **Purpose:** Static 404 page for `mutter.gnome.org`, giving recovery actions (`Go Back`, file issue link).
- **Important symbols/configuration:** Uses shared layout hooks (`site-header`, `container`, `site-footer`, `dialog-buttons`, `inline-button`), canonical URL set to `/404.html`, theme color `#ff7800`, social preview metadata, and asset refs (`/assets/404.png`, favicon, Apple touch icon).
- **Dependencies:** Relies on `/style.css` and image assets under `/assets`; depends on browser history API for back navigation.
- **Integration role:** Error fallback page in the same branding/system as main site; links users into GNOME Mutter issue tracker.
- **Risks:** Copy typo/grammar in “then you create an issue”; hardcoded footer years (`2021–2024`) can drift; absolute `/style.css` path assumes site-root hosting.
- **Study notes:** Good reference for how shared CSS utility classes are expected to be consumed on short pages.

## `sources/desktop/mutter/doc/website/LICENSE`

- **Purpose:** Repository-local license text declaring **CC0 1.0 Universal** dedication for website content.
- **Important symbols/configuration:** Core legal mechanics are Waiver (Section 2), fallback public license (Section 3), and limitations/disclaimers (Section 4).
- **Dependencies:** No code/runtime dependency; legal dependency is interpretation under applicable jurisdiction.
- **Integration role:** Defines reuse/compliance posture for docs/site assets in this directory.
- **Risks:** CC0 may not perfectly waive all rights in all jurisdictions; trademarks/patents explicitly not waived.
- **Study notes:** Treat as authoritative licensing source for this website subtree unless overridden by per-file notices.

## `sources/desktop/mutter/doc/website/README.md`

- **Purpose:** Minimal contributor entrypoint for website edits.
- **Important symbols/configuration:** Points contributors to Mutter GitLab module path `doc/website` for merge requests.
- **Dependencies:** Depends on external GitLab URL being correct/current.
- **Integration role:** Human-facing maintenance guidance; no build/runtime effect.
- **Risks:** Very sparse; lacks local build/test/publish instructions.
- **Study notes:** Use as intent signal: website is maintained in-tree with normal Mutter contribution flow.

## `sources/desktop/mutter/doc/website/index.html`

- **Purpose:** Main landing page describing Mutter, contribution path, docs links, API reference entrypoints, and useful project links.
- **Important symbols/configuration:** Canonical root URL, RSS link `./feed.xml`, social metadata, dark/light splash via `<picture>` + `prefers-color-scheme`, tile links for `meta/`, `clutter/`, `cogl/`, `mtk/`, footer source link.
- **Dependencies:** `style.css`, multiple assets (`splash*.png`, logos/icons/card), external links (GNOME GitLab, handbook, coverage artifact, blog), and downstream generated API dirs.
- **Integration role:** Primary navigation hub tying static site content to generated API docs and external project infrastructure.
- **Risks:** Content staleness (hardcoded years, external links), minor HTML correctness issue (a `<p>` before “Documentation” appears unclosed), relative asset URLs assume current directory hosting.
- **Study notes:** Key file for information architecture; tile structure and section IDs likely drive user discoverability and SEO metadata consistency.

## `sources/desktop/mutter/doc/website/style.css`

- **Purpose:** Shared visual system and layout rules for website pages (typography, colors, layout, tiles, code blocks, 404 controls).
- **Important symbols/configuration:**  
  - CSS custom properties in `:root` and dark-mode overrides under `@media (prefers-color-scheme: dark)`.  
  - `@font-face` loading `Inter.var.woff2` from GNOME static host.  
  - Structural classes/IDs: `.container`, `#logo`, `.dialog-buttons`, `.inline-button`, `ul.tiles`.  
  - Footer pinning via `body` grid (`auto minmax(auto,1fr) auto`) for short pages.
- **Dependencies:** External font CDN (`static.gnome.org`), asset files (`assets/page-logo*.svg`), browser support for modern CSS features (custom properties, `auto-fit`, prefers-color-scheme).
- **Integration role:** Single stylesheet consumed by `index.html` and `404.html`; carries both base theme and specialized components.
- **Risks:**  
  - `grid-template-rows: masonry` is experimental/nonstandard across browsers.  
  - Heavy legacy syntax and broad highlight rules can increase maintenance surface.  
  - External font availability affects rendering/perf/privacy expectations.
- **Study notes:** Central place to audit branding/token decisions; if redesigning, start by rationalizing variables/components here before touching page markup.

