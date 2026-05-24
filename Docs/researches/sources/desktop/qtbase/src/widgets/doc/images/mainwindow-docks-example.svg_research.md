# Research: sources/desktop/qtbase/src/widgets/doc/images/mainwindow-docks-example.svg

Source group: `group-014766-014d9bc1092f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/doc/images/list_table_tree.png`
- **Purpose:** Raster screenshot/diagram for widgets docs, likely illustrating list/table/tree views together.
- **Important symbols/config:** PNG (`IHDR` shows ~618×332), sRGB metadata, GIMP comment.
- **Dependencies:** Referenced by QDoc/HTML docs; no code-level linkage.
- **Integration role:** Visual aid in `qtbase` widget documentation pages.
- **Risks:** Binary asset is not diff-friendly; visual regressions are hard to review in text-only PRs.
- **Study notes:** Validate where it is referenced (`.qdoc`/`.qdocinc`) and whether high-DPI variants exist.

## `sources/desktop/qtbase/src/widgets/doc/images/listview.png`
- **Purpose:** Doc image for `QListView`-related explanation/examples.
- **Important symbols/config:** PNG (~263×160), includes GIMP comment and sRGB chunk.
- **Dependencies:** Consumed by docs renderer only.
- **Integration role:** Small inline screenshot in widget docs.
- **Risks:** Low resolution may look soft on retina displays.
- **Study notes:** Check if SVG replacement exists for better scaling.

## `sources/desktop/qtbase/src/widgets/doc/images/macos-lineedit.png`
- **Purpose:** macOS style screenshot for line edit appearance.
- **Important symbols/config:** Indexed-color PNG (~180×32), palette-heavy, optimized UI snippet.
- **Dependencies:** Documentation asset.
- **Integration role:** Platform-style comparison material.
- **Risks:** Can become outdated when macOS native style changes.
- **Study notes:** Confirm docs clearly label OS/version context.

## `sources/desktop/qtbase/src/widgets/doc/images/macos-progressbar.png`
- **Purpose:** macOS style screenshot for progress bar.
- **Important symbols/config:** Indexed-color PNG (~180×25), compact sample.
- **Dependencies:** Docs-only.
- **Integration role:** Visual reference in style docs.
- **Risks:** Likely stale across OS releases.
- **Study notes:** Compare with current macOS rendering if docs claim “native look”.

## `sources/desktop/qtbase/src/widgets/doc/images/macos-style.png`
- **Purpose:** Larger macOS style showcase screenshot.
- **Important symbols/config:** PNG (~556×418), large binary with heavy compressed pixel data.
- **Dependencies:** Documentation page embedding.
- **Integration role:** Broad style demonstration.
- **Risks:** Hard to maintain/review; likely captures historical OS styling.
- **Study notes:** Track source app/theme used to generate image for reproducibility.

## `sources/desktop/qtbase/src/widgets/doc/images/macos-style2.png`
- **Purpose:** Second/updated macOS style showcase image.
- **Important symbols/config:** PNG (~928×500), large raster.
- **Dependencies:** QDoc page references.
- **Integration role:** Complementary comparison image vs `macos-style.png`.
- **Risks:** Duplication/staleness; file size impact in docs artifacts.
- **Study notes:** Confirm both are still referenced and not redundant.

## `sources/desktop/qtbase/src/widgets/doc/images/macos-tabwidget.png`
- **Purpose:** macOS tab widget look-and-feel sample.
- **Important symbols/config:** PNG (~180×164), raster screenshot.
- **Dependencies:** Docs-only.
- **Integration role:** UI control appearance documentation.
- **Risks:** Outdated UI chrome on newer macOS.
- **Study notes:** Verify naming consistency with surrounding style assets.

## `sources/desktop/qtbase/src/widgets/doc/images/mainwindow-docks-example.svg`
- **Purpose:** Conceptual diagram of main window dock regions.
- **Important symbols/config:**
  - SVG 400×280.
  - CSS classes: `.line-style`, `.text-style`, `.dw-style`, `.cw-style`.
  - Theme-aware selectors: `svg.dark`, `[data-theme="dark"]`, `[data-theme="light"]`.
- **Dependencies:** Browser/SVG renderer in generated docs.
- **Integration role:** Explains dock layout semantics.
- **Risks:** Text typo: “Left dock windw” / “Right dock windw”; may be user-visible.
- **Study notes:** Good example of docs adopting light/dark theme-aware SVG styling.

## `sources/desktop/qtbase/src/widgets/doc/images/mainwindow-docks.svg`
- **Purpose:** Higher-level main window layout diagram (toolbars, dock windows, central widget).
- **Important symbols/config:**
  - SVG 480×320.
  - CSS class system + dark/light theme selectors.
  - Dashed connector paths (`stroke-dasharray="3,3"`).
- **Dependencies:** Rendered in docs HTML.
- **Integration role:** Foundational visual for `QMainWindow` docs.
- **Risks:** Uses `font: 14px arial`; platform font substitution can alter alignment.
- **Study notes:** Better maintainability than PNG; easy textual diffs for edits.

## `sources/desktop/qtbase/src/widgets/doc/images/mainwindow-examples.png`
- **Purpose:** Screenshot strip/example image for main window docs.
- **Important symbols/config:** PNG (~228×116), raster.
- **Dependencies:** Docs page inclusion.
- **Integration role:** Concrete UI example complementing SVG conceptual diagrams.
- **Risks:** Small size may limit readability.
- **Study notes:** Check whether alt text/caption compensates for small detail visibility.

## `sources/desktop/qtbase/src/widgets/doc/images/mainwindowlayout.png`
- **Purpose:** Main window layout illustration/screenshot.
- **Important symbols/config:** PNG (~347×314), larger than `mainwindow-examples.png`.
- **Dependencies:** Docs-only.
- **Integration role:** Helps explain dock/central-widget composition.
- **Risks:** Binary-only reviewability; potential mismatch with current Qt style.
- **Study notes:** Consider SVG migration if this is schematic rather than photo-like.

## `sources/desktop/qtbase/src/widgets/doc/images/mdi-cascade.png`
- **Purpose:** Demonstrates MDI cascade arrangement.
- **Important symbols/config:** PNG (~164×164), compact.
- **Dependencies:** MDI documentation content.
- **Integration role:** Visual for `QMdiArea::cascadeSubWindows()` behavior.
- **Risks:** Tiny dimensions may reduce clarity.
- **Study notes:** Pair with text that explains ordering/z-stack to avoid ambiguity.

## `sources/desktop/qtbase/src/widgets/doc/images/mdi-tile.png`
- **Purpose:** Demonstrates MDI tile arrangement.
- **Important symbols/config:** PNG (~164×164), same size family as cascade image.
- **Dependencies:** MDI docs.
- **Integration role:** Visual counterpart to cascade image for side-by-side comparison.
- **Risks:** If style/theme differs from `mdi-cascade.png`, docs may look inconsistent.
- **Study notes:** Validate both assets are generated from same theme/version for fairness.

