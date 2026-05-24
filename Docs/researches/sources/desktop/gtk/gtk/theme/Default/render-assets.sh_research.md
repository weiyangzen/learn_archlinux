# Research: sources/desktop/gtk/gtk/theme/Default/render-assets.sh

Source group: `group-010618-6f496069aa3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/theme/Default/assets.svg`

- **Purpose:** Master SVG sprite sheet for GTK theme bitmap assets (selection handles and marked-scale slider knobs), across light/dark and high-contrast variants.
- **Important symbols/configuration:**  
  - `<defs>` contains reusable gradients (`normal-6`, `normal-dark-1`, `hover-dark-2`, many `linearGradient*` aliases).  
  - Layer/group structure: `superbackdrop` (reference backgrounds), `assets` (normal light/dark IDs), `hc-assets` (high-contrast IDs with `hc-` prefix), with subgroups like `light`, `dark`, `hc-light`, `hc-dark`.  
  - Export-critical IDs match naming patterns like `text-select-*`, `slider-*-has-marks-*`, plus `-hover`, `-active`, `-insensitive`, `-dark`.
- **Dependencies:** Inkscape-compatible SVG metadata/IDs; used directly by `render-assets.sh` export-id flow; ID list coupled to `assets.txt`.
- **Integration role:** Source of truth for generated PNG theme assets consumed by GTK CSS/image rendering pipeline.
- **Risks:**  
  - Very high duplication and many near-identical gradients/paths increase maintenance/error risk.  
  - ID drift vs `assets.txt` or script prefix rules can silently break exports.  
  - Editing in non-Inkscape tools may strip metadata/group IDs.
- **Study notes:** Verify each exported ID exists exactly once; map which groups are canonical vs historical duplicates before refactoring.

---

## `sources/desktop/gtk/gtk/theme/Default/assets.txt`

- **Purpose:** Manifest of asset IDs to export from `assets.svg`.
- **Important symbols/configuration:** Line-based list of base IDs (non-`hc-`), covering text-select handles and slider knobs for state/orientation/theme suffixes.
- **Dependencies:** Consumed by `render-assets.sh`; relies on matching SVG element IDs.
- **Integration role:** Defines export scope; script also auto-generates `hc-` prefixed variants from same list.
- **Risks:**  
  - Missing/extra lines cause missing assets or export failures.  
  - Manual ordering/duplication is unchecked.
- **Study notes:** Add validation tooling (`comm`/`xmllint`/script) to diff manifest vs actual SVG IDs.

---

## `sources/desktop/gtk/gtk/theme/Default/gtk-dark.css`

- **Purpose:** Thin entrypoint for dark variant CSS.
- **Important symbols/configuration:** `@import url("resource:///org/gtk/libgtk/theme/Default/Default-dark.css");`
- **Dependencies:** GTK resource path must include compiled `Default-dark.css`.
- **Integration role:** Legacy/direct dark theme selector file.
- **Risks:** Import-path mismatch breaks whole variant.
- **Study notes:** Wrapper-only; behavior lives in generated `Default-dark.css`.

---

## `sources/desktop/gtk/gtk/theme/Default/gtk-hc-dark.css`

- **Purpose:** Thin entrypoint for high-contrast dark variant.
- **Important symbols/configuration:** Imports `Default-hc-dark.css` via resource URI.
- **Dependencies:** Compiled HC-dark CSS in GTK resource bundle.
- **Integration role:** Direct selector file for accessibility dark mode.
- **Risks:** Same resource-path fragility as other wrappers.
- **Study notes:** No local styling logic.

---

## `sources/desktop/gtk/gtk/theme/Default/gtk-hc.css`

- **Purpose:** Thin entrypoint for high-contrast light variant.
- **Important symbols/configuration:** Imports `Default-hc.css`.
- **Dependencies:** Resource bundle correctness.
- **Integration role:** Direct selector for HC light mode.
- **Risks:** Wrapper can mask missing generated file until runtime.
- **Study notes:** Keep naming aligned with Meson variant `hc`.

---

## `sources/desktop/gtk/gtk/theme/Default/gtk-light.css`

- **Purpose:** Thin entrypoint for light variant.
- **Important symbols/configuration:** Imports `Default-light.css`.
- **Dependencies:** Generated and packaged light CSS.
- **Integration role:** Direct selector for light mode.
- **Risks:** Same as above (resource URI correctness).
- **Study notes:** Zero logic; effectively alias file.

---

## `sources/desktop/gtk/gtk/theme/Default/gtk.css`

- **Purpose:** Adaptive top-level theme dispatcher using media queries.
- **Important symbols/configuration:**  
  - `prefers-color-scheme: light/dark`  
  - `prefers-contrast: more`  
  - Maps to four imports: `Default-light.css`, `Default-dark.css`, `Default-hc.css`, `Default-hc-dark.css`.
- **Dependencies:** Runtime media-query support in GTK CSS engine and availability of all four imported CSS resources.
- **Integration role:** Automatic variant selection without changing theme file manually.
- **Risks:** If preference query support differs by platform/version, fallback behavior may be unexpected.
- **Study notes:** Useful contract for how Meson variants must be named and shipped.

---

## `sources/desktop/gtk/gtk/theme/Default/meson.build`

- **Purpose:** Build rule generator for compiling SCSS into the four Default CSS variants.
- **Important symbols/configuration:**  
  - Shared dependencies: `_colors-public.scss`, `_colors.scss`, `_common.scss`, `_drawing.scss`.  
  - Variants: `light`, `dark`, `hc`, `hc-dark`.  
  - `custom_target` loop runs `sassc` with `sassc_opts`, input `Default-<variant>.scss`, output `Default-<variant>.css`.
- **Dependencies:** Meson, `sassc`, source SCSS files, and external definitions for `sassc`/`sassc_opts`.
- **Integration role:** Produces CSS files referenced by `gtk*.css` wrappers and `gtk.css` dispatcher.
- **Risks:**  
  - Missing `depend_files` beyond listed shared files may cause stale rebuilds if indirect imports change.  
  - External tool/version differences in `sassc` can alter output.
- **Study notes:** Check parent Meson for install/resource packaging of generated CSS.

---

## `sources/desktop/gtk/gtk/theme/Default/render-assets.sh`

- **Purpose:** Batch-export PNG assets (1x and 2x) from SVG IDs, including high-contrast prefixed copies.
- **Important symbols/configuration:**  
  - Hardcoded tools: `INKSCAPE=/usr/bin/inkscape`, `OPTIPNG=/usr/bin/optipng`.  
  - Inputs: `assets.txt`, `assets.svg`; output dir `assets/`.  
  - Loops `contrast in "" "hc-"`, then each ID from manifest; exports `<id>.png` and `<id>@2.png` (`--export-dpi=180`).
- **Dependencies:** Bash, Inkscape CLI with `--export-id`, `optipng`, matching IDs in SVG.
- **Integration role:** Generates raster assets consumed by theme packaging/runtime.
- **Risks:**  
  - Skips existing files, so changed SVG won’t refresh unless files are deleted (stale outputs).  
  - Backtick + unquoted `cat $INDEX` loop is fragile with whitespace.  
  - Hardcoded binary paths reduce portability.
- **Study notes:** Prefer `while IFS= read -r id` loop, quote paths, and add `--force` mode to regenerate changed assets.

