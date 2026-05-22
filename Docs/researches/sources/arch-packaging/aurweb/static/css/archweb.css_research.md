# Research: sources/arch-packaging/aurweb/static/css/archweb.css

## Purpose
Primary shared stylesheet for Arch web properties. It defines the global Arch navbar, reset/base typography, 2-column layout, reusable table/form components, and many page-specific modules (news, package listings/details, mirrors, bios, dashboards, visualizations, releases).

## Important Symbols and Config
- Global shell: `#archnavbar`, `#archnavbarlogo`, `#archnavbarlist` with aggressive `!important` to resist host stylesheet conflicts.
- Internationalization: extensive RTL overrides via `[dir="rtl"]` selectors for floats, margins, and text alignment.
- Core layout: `#content`, `#content-left-wrapper`, `#content-left`, `#content-right` implement fixed-width sidebar pattern.
- Reusable components: `.results`, `.pretty2`, `.compact`, `.filter-criteria`, `#sys-message`, `.todo-*`, `.signoff-*`.
- Sorting UI hook: `.tablesorter-header*` states (`Asc`, `Desc`, `sorter-false`) with embedded data-URI icons.
- Page modules: `#news`, `#pkg-updates`, `#pkgdetails`, `#pkglist-results`, `#arch-bio-toc`, `.visualize-*`, `#release-table`.

## Dependencies
- Asset references: `archnavbar/archlogo.png`, retina `archnavbar/archlogo.svg`, `rss.png`.
- JS/CSS integration assumptions:
  - Tablesorter-style class toggling (`tablesorter-headerAsc/Desc`).
  - Typeahead markup (`.pkgsearch-typeahead`).
  - Visualization DOM containers (`#visualize-archrepo`, `#visualize-keys`) likely fed by JS chart code.
- Depends on consistent template IDs/classes across many server-rendered pages.

## Integration Role
Acts as the foundational visual contract for the broader Arch web UX. Other site stylesheets (including AUR-specific overrides) layer on top of this file, so selector names and layout behaviors here are effectively part of public UI infrastructure.

## Risks
- High coupling to HTML structure: ID/class drift in templates can silently break styling.
- Legacy float-based layout and fixed widths (`min-width: 650px`, sidebar 300px) limit responsive behavior.
- Widespread `!important` and dense page-specific rules increase override complexity and maintenance cost.
- Large mixed-concern file (global + many page modules) raises regression risk when editing.

## Study Notes
- Treat as “base theme + component library + page overrides” in one file.
- If refactoring, prioritize:
  1. isolating navbar/base vs page modules,
  2. replacing float layouts with modern layout primitives,
  3. auditing RTL parity during any selector changes,
  4. preserving JS-driven class contracts.
