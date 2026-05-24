# Research: sources/virtualization-containers/libvirt/docs/css/libvirt-template.css

Source group: `group-029539-f721083f37af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/docs/css/fonts.css`
- **Purpose:** Registers custom webfonts used by libvirt docs UI and code blocks.
- **Important symbols/config:** `@font-face` families: `LibvirtOverpass`, `LibvirtOverpassLight`, `LibvirtOverpassMono`, `LibvirtOverpassMonoLight`; style/weight variants mapped to specific `.woff` files.
- **Dependencies:** Relative font assets under `../fonts/*.woff`.
- **Integration role:** Provides named font families consumed by other stylesheets (`generic.css` and likely page templates).
- **Risks:** Only `woff` declared (no fallback formats), so very old browser compatibility is limited; missing font files will silently degrade to fallback fonts.
- **Study notes:** Family naming is semantic (body vs mono vs light), making typographic intent easy to trace across CSS.

### `sources/virtualization-containers/libvirt/docs/css/generic.css`
- **Purpose:** Base typography and element styling for docs content (headings, paragraphs, code, tables, admonitions, links).
- **Important symbols/config:** 
  - Global body font: `LibvirtOverpass`.
  - Code font rules for `code/pre/tt` plus later fallback to `monospace`.
  - Admonition classes (`.note`, `.warning`, `.admonition-title`).
  - Table hover and border styling.
- **Dependencies:** Assumes font families from `fonts.css`; assumes generated HTML includes docutils/Sphinx-like classes (`.admonition`, `.literal`, `.topic-title` patterns appear elsewhere too).
- **Integration role:** Core visual baseline imported by `main.css`; other files specialize layout and API sections on top.
- **Risks:** Duplicate/overlapping rules (`pre`, `code`) may create precedence surprises; fixed colors and minimal accessibility tuning may reduce contrast flexibility.
- **Study notes:** This is the main “global reset + content theme” layer; downstream styles mostly override layout and page-template regions.

### `sources/virtualization-containers/libvirt/docs/css/libvirt-api.css`
- **Purpose:** Specialized styling for generated API reference blocks.
- **Important symbols/config:** `.api` container, token-like classes (`.type`, `.keyword`, `.comment`, `.directive`, `.undisclosed`), `dl.variablelist` formatting, code-block treatment in descriptions.
- **Dependencies:** Expects generator-emitted class names/structures (`div.api`, `.variablelist`, `td.enumvalue`).
- **Integration role:** Overrides generic table/hover/border behavior within API zones to keep API signatures dense and code-like.
- **Risks:** Heavy reliance on specific HTML shape; generator changes can break formatting. Color-coded semantics may not be accessible for all users.
- **Study notes:** Acts like a lightweight syntax theme for API docs, not a full tokenizer; class names indicate pre-classified output from doc tooling.

### `sources/virtualization-containers/libvirt/docs/css/libvirt-template.css`
- **Purpose:** Styles the shared page template: header/nav, search, body container, footer, and TOC wrapper.
- **Important symbols/config:** IDs `#nav`, `#home`, `#jumplinks`, `#search`, `#body`, `#footer`, `#advancedsearch`, `#contents`; hover-revealed header anchors via `.headerlink`.
- **Dependencies:** Logo assets under `../logos/`; JavaScript behavior implied for dynamic `advancedsearch` class toggling.
- **Integration role:** Defines desktop structural layout and branding shell around content rendered by generic/libvirt styles.
- **Risks:** Uses absolute/fixed positioning and float-based footer columns, which are fragile under localization/content growth; ID-heavy selectors reduce reuse.
- **Study notes:** Comments document a JS-disabled fallback strategy for advanced search visibility, showing intentional progressive behavior.

### `sources/virtualization-containers/libvirt/docs/css/libvirt.css`
- **Purpose:** Libvirt-site-specific content layouts for key landing pages (`the-virtualization-api`, `documentation`, `knowledge-base`).
- **Important symbols/config:** Section card grid widths/floats, themed section headers, hero banner for `#the-virtualization-api > h1`, metadata markers (`.since`, `.removed`, `.removedhv`), diagram styling.
- **Dependencies:** Page IDs/classes in generated docs; logo image `../logos/logo-banner-dark-800.png`.
- **Integration role:** Adds site-specific “portal” layout on top of generic/template CSS; complemented by `mobile-libvirt.css` for small screens.
- **Risks:** Float-based multi-column layout (`width:24% + margin-left:7%`) is brittle and can wrap unexpectedly with variable content; hardcoded page IDs tightly couple CSS to document structure.
- **Study notes:** This is a targeted layer for homepage/section index pages, not general article styling.

### `sources/virtualization-containers/libvirt/docs/css/local.css`
- **Purpose:** Local composition layer importing libvirt-specific styles.
- **Important symbols/config:** `@import` chain for `libvirt.css`, `libvirt-api.css`, `mobile-libvirt.css`.
- **Dependencies:** Those three sibling CSS files must exist and load correctly.
- **Integration role:** Acts as a bundle node used by `main.css`, separating project-local styling from shared base/template CSS.
- **Risks:** `@import` can add render-blocking hops versus single bundled CSS in some deployments.
- **Study notes:** Useful pivot point for adding/removing local style modules without touching `main.css`.

### `sources/virtualization-containers/libvirt/docs/css/main.css`
- **Purpose:** Top-level stylesheet entrypoint for docs pages.
- **Important symbols/config:** Import order: `fonts` -> `generic` -> `libvirt-template` -> `mobile-template` -> `local`.
- **Dependencies:** All imported CSS files.
- **Integration role:** Defines cascade layering; order indicates mobile/template overrides come after desktop template, then local project styles.
- **Risks:** Import-order sensitivity is high; small reorderings can cause widespread regressions.
- **Study notes:** Best place to reason about effective cascade precedence across the docs theme.

### `sources/virtualization-containers/libvirt/docs/css/meson.build`
- **Purpose:** Build/install manifest for docs CSS assets in Meson.
- **Important symbols/config:** `docs_css_files` list; `install_data(..., install_dir: docs_html_dir / 'css')`; per-file copy hack with version gate (`fs.copyfile` for Meson `>=0.64.0`, else `configure_file(copy:true)`); appends to `install_web_files`.
- **Dependencies:** Meson version behavior, `docs_html_dir`, and install pipeline consuming `install_web_files`.
- **Integration role:** Ensures CSS is both installable and available in uninstalled build tree for local preview/testing.
- **Risks:** Manual file list can drift when new CSS is added; dual code path for Meson versions can diverge subtly.
- **Study notes:** The copy hack is explicitly for in-tree browsing of generated docs, indicating developer workflow support.

### `sources/virtualization-containers/libvirt/docs/css/mobile-libvirt.css`
- **Purpose:** Responsive overrides for libvirt-specific landing-page sections.
- **Important symbols/config:** `@media (max-width: 1000px)` hides virtualization API hero headings and collapses section cards to full width (`width:100%`, `float:none`).
- **Dependencies:** IDs/classes defined in `libvirt.css` and template HTML structure.
- **Integration role:** Mobile companion to `libvirt.css`, preventing desktop card layout from breaking on narrow viewports.
- **Risks:** Hard cutoff at `1000px` may not fit all tablets/small laptops; hiding `h1/h2` can reduce context if no alternative heading is visible.
- **Study notes:** Minimal override set focused on layout collapse rather than full mobile redesign.

### `sources/virtualization-containers/libvirt/docs/css/mobile-template.css`
- **Purpose:** Responsive template-level overrides for nav/search/header behavior.
- **Important symbols/config:** `@media (max-width: 1000px)` reflows `#home/#search/#jumplinks`, introduces `.navhide` fixed-header variants, adjusts `#body` top margin, restyles `#advancedsearch`.
- **Dependencies:** Base template IDs from `libvirt-template.css`; JS behavior that toggles `navhide`.
- **Integration role:** Mobile layer for the global page chrome, complementing `mobile-libvirt.css` content-specific changes.
- **Risks:** Reliance on fixed positioning and z-index stacking (`9000/9001`) can cause overlap bugs; `!IMPORTANT` usage hints specificity conflicts.
- **Study notes:** Contains both static mobile layout rules and dynamic “collapsed nav” state styles, likely tied to scroll/script logic.

