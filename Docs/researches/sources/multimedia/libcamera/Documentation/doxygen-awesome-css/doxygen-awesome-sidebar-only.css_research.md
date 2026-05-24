# Research: sources/multimedia/libcamera/Documentation/doxygen-awesome-css/doxygen-awesome-sidebar-only.css

Source group: `group-025344-0cd069a1532e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/Documentation/doxygen-awesome-css/doxygen-awesome-sidebar-only.css`
- **Purpose:** Sidebar-focused layout override for Doxygen Awesome; forces a fixed left navigation column and shifts main content to the right.
- **Important symbols/configuration:** `--side-nav-fixed-width` (must match Doxygen `TREEVIEW_WIDTH` per comment), `--menu-display: none`, `--top-height`, `--toc-sticky-top`, `--toc-max-height`; desktop media query (`min-width: 768px`) drives most behavior.
- **Key selectors:** `#side-nav`, `#nav-tree`, `#top`, `#doc-content`, `#nav-path`, `#MSearchBox`, `#MSearchField`, `.ui-resizable-handle`, `#MSearchResultsWindow`.
- **Dependencies:** Assumes Doxygen-generated DOM/IDs and CSS variables from the main theme; tightly coupled to treeview/search/nav structure.
- **Integration role:** Acts as an optional variant layered on top of the base Doxygen Awesome stylesheet to produce a “sidebar-only” desktop UX.
- **Risks:** Hard-coded pixel geometry (`335px`, `120px`, `31px`, `-25px`) can break with custom branding/title lengths; mismatch with `TREEVIEW_WIDTH` causes alignment issues; fixed viewport calculations may clip content on unusual zoom/font scales.
- **Study notes:** Verify load order against `doxygen-awesome.css`; test at breakpoint edges (`767/768px`), long project names, and search popover positioning.

## FILE: `sources/multimedia/libcamera/Documentation/doxygen-awesome-css/doxygen-awesome.css`
- **Purpose:** Full Doxygen Awesome theme defining visual system, layout behavior, responsive rules, dark mode, and styling for nearly all Doxygen UI/content primitives.
- **Important symbols/configuration:** Large `:root` variable set (palette, typography, spacing, radii, shadows, code/table/toc/sidebar/search settings); dark mode via both `@media (prefers-color-scheme: dark)` and `html.dark-mode`; responsive breakpoints at `767px`, `999px`, `1000px`, `450px`.
- **Key functional areas:** Top nav/title/search; tree view; content/toc; code fragments; admonition blocks (`dl.warning`, `dl.note`, etc.); member docs/tables; directory/class index; footer/nav-path; custom scrollbars; optional widgets (`doxygen-awesome-dark-mode-toggle`, fragment copy button, anchor links, tabs, section buttons).
- **Dependencies:** Built for Doxygen HTML structure/classes/IDs across versions (explicit compatibility notes for 1.9.2/1.9.4/1.9.5); optional JS features implied by custom elements/classes (`darkmode-toggle`, fragment copy, interactive TOC/tabs).
- **Integration role:** Primary presentation layer for generated API docs; centralizes theme tokens so downstream overrides (like sidebar-only CSS) can reuse variables consistently.
- **Risks:** Very high selector surface and specificity can make local overrides fragile; duplicated dark-mode variable blocks risk drift; browser-specific scrollbar/overlay behavior may differ; heavy reliance on fixed offsets/negative margins and deep DOM assumptions can regress with Doxygen markup changes.
- **Study notes:** Treat CSS variables as the stable extension interface; audit optional feature selectors against actually enabled JS/plugins; regression-test mobile layout, dark mode iframe/image inversion, and Doxygen-version-specific search/menu behavior.

