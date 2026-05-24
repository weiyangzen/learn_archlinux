# Research: sources/virtualization-containers/qemu/docs/sphinx-static/theme_overrides.css

Source group: `group-036174-db55c5175efe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/docs/sphinx-static/custom.js`

**Purpose**
- Adds a keyboard shortcut: pressing `S` focuses the Sphinx search input (`name="q"`), unless that input is already focused.

**Important symbols / configuration**
- `document.addEventListener('keydown', ...)`: global key handler.
- `document.getElementsByName('q')[0]`: hardcoded lookup for the search box.
- Condition: `event.code === 'KeyS'` and `document.activeElement !== search_input`.
- `event.preventDefault()` prevents browser/default page behavior before focusing.

**Dependencies**
- Assumes DOM contains a search field with `name="q"` (Sphinx/RTD convention).
- Relies on modern keyboard event API (`event.code`).

**Integration role**
- Lightweight UX enhancement for docs navigation; no module system or exports.
- Intended to run on every docs page where the static asset is loaded.

**Risks**
- Null/undefined risk if `getElementsByName('q')[0]` is missing (would break on `.focus()`).
- `KeyS` may conflict with browser extensions, assistive tech, or future site shortcuts.
- Hardcoded selector is brittle if theme/search markup changes.

**Study notes**
- Safer pattern: guard for missing element before comparisons/focus.
- If international keyboard behavior matters, compare `event.key` vs `event.code` intentionally.
- Consider ignoring shortcuts while typing in any input/textarea/contenteditable element.

---

## FILE: `sources/virtualization-containers/qemu/docs/sphinx-static/theme_overrides.css`

**Purpose**
- Overrides Sphinx RTD theme styling for QEMU docs: readability, layout width, table handling, admonitions, QAPI domain visuals, and small compatibility fixes.

**Important symbols / configuration**
- Global typography/contrast: `body`, heading fonts, code font/size.
- Navigation branding: `.wy-nav-top`, `.wy-side-nav-search`, `.wy-menu-vertical...`.
- Code block alignment and line-height fixes for known RTD issue.
- `@media screen` block:
  - Removes RTD content max-width (`.wy-nav-content{max-width:none}`).
  - Improves table overflow/caption alignment and caption permalink visibility.
  - Styles for `menuselection`, `kbd`, list spacing, inline literals.
- Custom `qmp-example` directive styling via `.admonition-example...`.
- QAPI-specific theming via `.qapi...`, including status badges:
  - `.qapi-deprecated`, `.qapi-unstable`, `.qapi-ifcond` with emoji markers.
- Sphinx 3 unresolved xref styling: `.rst-content *:not(a) > code.xref`.

**Dependencies**
- Coupled to Sphinx + `sphinx_rtd_theme` class names (`wy-*`, `rst-content`, `docutils`).
- Depends on custom doc directives/domains being emitted (`admonition-example`, `.qapi-*`).
- Includes browser-dependent features like `width: fit-content` and pseudo-elements.

**Integration role**
- Central presentation layer for generated HTML docs.
- Bridges generic RTD theme with QEMU-specific doc structures (QMP examples, QAPI sections).

**Risks**
- Theme upgrade fragility: class name or DOM changes can silently break overrides.
- Broad selectors (e.g., `div[class^="highlight"]`) may have unintended side effects.
- `max-width: none` improves wide tables but can reduce readability on very large displays.
- Emoji pseudo-content may render inconsistently across platforms/fonts.
- Minor typo in comment (`inheirited`) suggests historical/manual maintenance.

**Study notes**
- Group overrides by concern (nav, tables, code, QAPI) to ease future diffs.
- Validate with multiple Sphinx/theme versions and mobile widths.
- Snapshot-test key pages (tables, QAPI objects, admonition examples) before theme updates.
- Track and periodically re-evaluate workaround rules tied to old upstream issues.

