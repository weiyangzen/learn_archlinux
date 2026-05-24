# Research: sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc

Source group: `group-013406-c518f0b34e19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/doc/global/tools-doc-front-page/README.md`

- **Purpose**
  - Defines usage rules for a shared Qt tool front-page template (`tool-name.qdoc`) so tool docs keep a consistent UX/layout.
- **Important symbols/configuration**
  - Enforces fixed top-table structure: `INSTALLATION`, `GETTING STARTED`, `TUTORIALS`.
  - Requires replacing angle-bracket placeholders and validating links.
  - Prescribes file placement: copy template to project `doc/src`, copy needed images to project `images`.
  - Notes `ALL TOPICS` is customizable by doc set size (flat list vs grouped topics).
- **Dependencies**
  - Depends on QDoc-based documentation projects and expected directory conventions (`doc/src`, `images`).
  - Depends on template assets (icons/images) and valid target pages for links.
- **Integration role**
  - Acts as authoring guidance paired with the template file; prevents structural drift across different Qt tool documentation sets.
- **Risks**
  - Writers may change section order despite guidance, breaking intended UX consistency.
  - Link/image drift when copied into downstream projects.
  - Column text-length imbalance can degrade visual quality.
- **Study notes**
  - Treat this as process contract + checklist before publishing: structure intact, placeholders resolved, links live, icons present.

## FILE: `sources/desktop/qtbase/doc/global/tools-doc-front-page/tool-name.qdoc`

- **Purpose**
  - Canonical QDoc front-page template for a Qt tool documentation landing page (`index.html`).
- **Important symbols/configuration**
  - QDoc metadata:
    - `\page index.html`
    - `\nextpage creator-how-to-install.html` (example target; likely needs retargeting per tool)
    - `\title <Qt Tool> Documentation`
  - Layout/control:
    - Embedded CSS via `\raw HTML` for `.main-navigation` and `.link-list` table behavior (`table-layout: fixed`, background/border normalization).
    - Two major content blocks:
      - Top navigation 3-column table with fixed categories and icon + blurb + link pattern.
      - `ALL TOPICS` section with 3 category columns, each containing list links.
  - Placeholder tokens (`<...>`) mark required author substitutions.
- **Dependencies**
  - QDoc command set (`\table`, `\row`, `\li`, `\list`, `\inlineimage`, `\l`, sectioning commands).
  - Icon assets under `icons/...` paths.
  - Existing topic pages matching link labels and `\nextpage`.
- **Integration role**
  - Provides concrete implementation of the README guidance; intended to be copied into a tool doc project and customized only in text/links.
- **Risks**
  - Hardcoded `\nextpage` and link labels can become broken if not updated.
  - Missing icon files produce rendering/documentation build issues.
  - Altering table structure/classes may break design consistency with Qt UX intent.
  - Placeholder leakage (`<Topic category ...>`) into published docs if not replaced.
- **Study notes**
  - Safe customization boundary: text/link targets and topic grouping; avoid reordering/removing structural sections.
  - Verify final output in generated HTML, since template relies on embedded CSS and table semantics.

