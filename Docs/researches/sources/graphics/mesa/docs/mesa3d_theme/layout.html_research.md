# Research: sources/graphics/mesa/docs/mesa3d_theme/layout.html

Source group: `group-020603-81c48b864001`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/mesa3d_theme/layout.html`

**Purpose**
- Main Sphinx/Jinja theme layout for Mesa docs pages, overriding `basic/layout.html` to provide Bootstrap-based structure, navigation, search panel, and footer.

**Important symbols/configuration**
- Jinja blocks overridden: `css`, `extrahead`, `body_tag`, `relbar1/2`, `header`, `content`, `navigation`, `footer`.
- CDN assets:
  - Bootstrap CSS/JS `5.3.8` with SRI and `crossorigin`.
- Theme mode script:
  - Uses `window.matchMedia('(prefers-color-scheme: dark)')`.
  - Sets `<html data-bs-theme="dark|light">`.
- Navbar behavior:
  - `navbar-button` starts hidden (`d-none`), then JS enables responsive collapse behavior.
- Sidebar TOC:
  - `toctree(maxdepth=4, collapse=True, includehidden=True, titles_only=False)` with fallback to `toc`.
- “Edit this page” URL:
  - Built from `pagename` and `page_source_suffix`.

**Dependencies**
- Sphinx template context/functions (`pathto`, `toctree`, `toc`, `root_doc`, `pagename`, `page_source_suffix`, `css()`).
- Bootstrap runtime (`bootstrap.Collapse` in footer script).
- Implicit JS availability for full nav/sidebar behavior.

**Integration role**
- Defines the overall documentation shell used by other pages.
- Connects Mesa website navigation with docs-specific structure.
- Bridges Sphinx-generated TOC markup to interactive Bootstrap collapse menus.

**Risks**
- Heavy reliance on client JS: without JS, navbar/sidebar interactions degrade.
- Potential fragility if Sphinx-generated TOC DOM changes (`#menu > .caption + ul` selector is specific).
- CDN dependency introduces availability/privacy/performance concerns.
- Assumes `addEventListener('change', ...)` support on `MediaQueryList` (older browsers may need fallback).

**Study notes**
- Good example of mixing Sphinx block inheritance with Bootstrap components.
- The collapse enhancement is progressive: semantic HTML TOC exists first, JS adds interactivity.
- `data-bs-theme` handling is global (`documentElement`) while navbar is pinned to dark variant.

---

## `sources/graphics/mesa/docs/mesa3d_theme/search.html`

**Purpose**
- Overrides Sphinx `basic/search.html` behavior for search warning and searchbox rendering.

**Important symbols/configuration**
- Overrides `scriptwarning` block with Bootstrap warning alert.
- Inline script hides fallback via `$('#fallback').hide();` when JS runs.
- Empties `searchbox` block (`{% block searchbox %}{% endblock %}`), likely delegating search input to layout/sidebar.

**Dependencies**
- Inherits from `basic/search.html`.
- Uses jQuery-style selector `$`, implying jQuery availability from base templates.

**Integration role**
- Keeps search page consistent with theme’s Bootstrap styling and custom search UX.
- Prevents duplicate/default search box rendering if search input is already elsewhere (e.g., sidebar in `layout.html`).

**Risks**
- If jQuery is absent, fallback hide script fails (warning may remain visible even with JS enabled).
- Empty `searchbox` can reduce usability if no alternate search input is present in that page context.

**Study notes**
- This file is minimal but behaviorally important: it changes search-page UX more than appearance.
- jQuery dependency stands out because `layout.html` otherwise uses vanilla JS.

---

## `sources/graphics/mesa/docs/mesa3d_theme/theme.conf`

**Purpose**
- Declares Sphinx theme metadata and styling defaults for the Mesa docs theme.

**Important symbols/configuration**
- `[theme]`
  - `inherit = basic`
  - `stylesheet = screen.css`
  - `pygments_style = default`
  - `pygments_dark_style = github-dark`

**Dependencies**
- Sphinx theme system (`basic` parent theme).
- Local stylesheet `screen.css`.
- Pygments style names available in Sphinx/Pygments environment.

**Integration role**
- Entry-point config that activates this custom theme behavior and syntax highlighting policy.
- Enables dual light/dark code highlighting alignment with color-scheme logic in templates.

**Risks**
- If `screen.css` is missing or mismatched, visual regressions occur globally.
- Highlight styles depend on valid Pygments style availability in build environment.

**Study notes**
- Small but central: ties template overrides to Sphinx theme loading.
- `pygments_dark_style` complements runtime dark-mode handling in `layout.html`.

