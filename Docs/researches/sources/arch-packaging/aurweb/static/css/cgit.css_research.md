# Research: sources/arch-packaging/aurweb/static/css/cgit.css

## Purpose
Styling for cgit pages embedded in the Arch/AUR web shell. It combines Arch navbar/header treatment with comprehensive cgit UI styling for repository lists, logs, blobs, diffs, stats graphs, and syntax-highlighted source views.

## Important Symbols and Config
- Shared shell: `#archnavbar*`, `#footer`, and AUR-active navbar/logo override for consistent site framing.
- cgit root scope: almost all rules are namespaced under `div#cgit`.
- Navigation and layout: `table#header`, `table.tabs`, `div.path`, `div.content`, `table#grid`, `td#content`.
- Repo views: `table.list` with `logheader`, hover states, `commitgraph` columns (`.column1`-`.column6`), pager, age color classes.
- File and commit views: `table.blob`, `table.diff`, `table.ssdiff`, `table.diffstat`, `table.commit-info`, `div.commit-subject/msg/notes`.
- Decoration tokens: `.branch-deco`, `.tag-deco`, `.remote-deco`, `.deco`.
- Syntax highlight classes (`.num`, `.str`, `.kw*`, etc.) from highlight 3.14 theme block.

## Dependencies
- Asset references: `archnavbar/archlogo.png`, `archnavbar/aurlogo.png`.
- Strong dependency on cgit-generated HTML structure and class names (`ls-*`, `ssdiff`, `diffstat`, `sha1`, `reposection`, graph tables).
- Syntax class mapping assumes server-side/source-highlighting output compatible with the bundled class names.

## Integration Role
Acts as the compatibility bridge between Arch site chrome and cgit’s highly structured repository UI. It ensures cgit pages are visually integrated while preserving detailed git browsing affordances.

## Risks
- Very high template-coupling to cgit markup; upgrading cgit HTML output may break multiple selectors.
- Large amount of table-based and fixed-width styling (`hgraph` width 800px, diff graph width 500px) can reduce responsiveness.
- Mixed ownership concerns (site navbar + cgit internals) complicate change control and testing scope.

## Study Notes
- Treat this file as an integration stylesheet rather than generic CSS.
- For cgit upgrades, run a selector compatibility audit focusing on `table.*` structures and decoration classes.
- Prefer scoped additions inside `div#cgit` to avoid side effects on non-cgit pages.
