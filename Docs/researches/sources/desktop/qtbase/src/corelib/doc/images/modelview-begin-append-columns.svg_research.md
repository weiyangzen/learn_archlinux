# Research: sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-append-columns.svg

Source group: `group-014139-0192e93b5239`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/doc/images/abstract-connections.png`
- **Purpose:** Raster doc figure for Qt signal/slot “abstract connections”.
- **Important symbols/config:** Binary PNG chunks only (`IHDR/IDAT/IEND`); embedded comment indicates Ghostscript-generated.
- **Dependencies:** PNG decoding in doc toolchain/browser.
- **Integration role:** Likely fallback/static rendering companion to `abstract-connections.svg`.
- **Risks:** Raster is not text-searchable/theme-adaptive; can drift from SVG source.
- **Study notes:** Treat as derived artifact; prefer editing SVG.

### `sources/desktop/qtbase/src/corelib/doc/images/abstract-connections.svg`
- **Purpose:** Canonical vector diagram of 4 objects and signal→slot paths.
- **Important symbols/config:** CSS classes (`box-style`, `line-style`, `text-style`, `bold-style`), `[data-theme="dark/light"]` overrides, `<marker id="arrow">`, multiple `<g transform>` blocks, routed `<path>` connectors.
- **Dependencies:** SVG/CSS support; `context-stroke` marker fill behavior.
- **Integration role:** Source illustration for Qt Core docs on connections.
- **Risks:** Theme CSS duplication can diverge; hardcoded Arial font; manual path coordinates are fragile.
- **Study notes:** Update class rules once, then geometry paths; keep PNG sync policy explicit.

### `sources/desktop/qtbase/src/corelib/doc/images/animations-architecture.png`
- **Purpose:** Raster architecture diagram for animations docs.
- **Important symbols/config:** Binary PNG; no editable semantic labels in-file.
- **Dependencies:** PNG rendering.
- **Integration role:** Static figure in Qt docs.
- **Risks:** Hard to maintain/re-theme/accessibility-limited.
- **Study notes:** If updates are needed often, migrate source to SVG.

### `sources/desktop/qtbase/src/corelib/doc/images/brush-styles.png`
- **Purpose:** Raster example image for brush styles.
- **Important symbols/config:** Indexed-color PNG (palette/tRNS visible in dump).
- **Dependencies:** PNG palette transparency support.
- **Integration role:** Style reference in painting/brush documentation.
- **Risks:** Palette artifacts at scaling; no dark/light adaptation.
- **Study notes:** Keep as fixed visual sample unless vectorization is required.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-arrow.png`
- **Purpose:** Cursor icon sample (`arrow`).
- **Important symbols/config:** Small indexed PNG (~25x25).
- **Dependencies:** PNG icon loading.
- **Integration role:** Cursor-shape documentation asset.
- **Risks:** Pixelated on HiDPI if unscaled.
- **Study notes:** Keep consistent with other cursor image dimensions.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-busy.png`
- **Purpose:** Cursor icon sample (`busy`).
- **Important symbols/config:** Indexed PNG (~32x32).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor reference docs.
- **Risks:** Static style may differ from platform-native cursor visuals.
- **Study notes:** Good for conceptual docs, not platform fidelity tests.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-closedhand.png`
- **Purpose:** Cursor icon sample (`closedhand`).
- **Important symbols/config:** Small PNG (~16x16), alpha-enabled.
- **Dependencies:** PNG alpha support.
- **Integration role:** Cursor shape examples.
- **Risks:** Very low resolution.
- **Study notes:** Consider 2x variants if docs target HiDPI screenshots.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-cross.png`
- **Purpose:** Cursor icon sample (`cross`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs matrix.
- **Risks:** Size/style mismatch vs native cursors.
- **Study notes:** Keep naming aligned with `Qt::CursorShape`.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-forbidden.png`
- **Purpose:** Cursor icon sample (`forbidden`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs matrix.
- **Risks:** Raster-only maintenance.
- **Study notes:** Verify visual consistency with neighboring cursor assets.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-hand.png`
- **Purpose:** Cursor icon sample (`hand`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** No theme variants.
- **Study notes:** Keep hotspot assumptions documented elsewhere (not in image file).

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-hsplit.png`
- **Purpose:** Cursor icon sample (`hsplit`).
- **Important symbols/config:** Indexed PNG (~25x25), limited palette.
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Hardcoded look.
- **Study notes:** Pair semantics with API docs, not image metadata.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-ibeam.png`
- **Purpose:** Cursor icon sample (`ibeam`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Text-cursor example in docs.
- **Risks:** Potential mismatch with OS rendering.
- **Study notes:** Keep only as illustrative.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-openhand.png`
- **Purpose:** Cursor icon sample (`openhand`).
- **Important symbols/config:** Small PNG (~16x16), alpha-enabled.
- **Dependencies:** PNG alpha support.
- **Integration role:** Cursor docs.
- **Risks:** Low-res aliasing.
- **Study notes:** Check consistency with `closedhand`.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-sizeall.png`
- **Purpose:** Cursor icon sample (`sizeall`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Resize cursor docs.
- **Risks:** Static style drift vs platform.
- **Study notes:** Maintain naming parity with API enum.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-sizeb.png`
- **Purpose:** Cursor icon sample (`sizeb` diagonal/resize variant).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Meaning may be unclear without caption.
- **Study notes:** Ensure docs text maps this filename to intended direction.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-sizef.png`
- **Purpose:** Cursor icon sample (`sizef` diagonal/resize variant).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Same as `sizeb` (semantic ambiguity).
- **Study notes:** Validate pair semantics in source docs.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-sizeh.png`
- **Purpose:** Cursor icon sample (`sizeh` horizontal resize).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** No vector source.
- **Study notes:** Keep size coherent with other cursor icons.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-sizev.png`
- **Purpose:** Cursor icon sample (`sizev` vertical resize).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Raster scaling artifacts.
- **Study notes:** Pair with `sizeh` in docs.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-uparrow.png`
- **Purpose:** Cursor icon sample (`uparrow`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Static/non-native appearance.
- **Study notes:** Keep as conceptual indicator.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-vsplit.png`
- **Purpose:** Cursor icon sample (`vsplit`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Raster-only maintenance.
- **Study notes:** Mirror handling with `hsplit`.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-wait.png`
- **Purpose:** Cursor icon sample (`wait`).
- **Important symbols/config:** Indexed PNG (~25x25).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** Could look outdated relative to platform wait cursor.
- **Study notes:** Use as API-shape illustration only.

### `sources/desktop/qtbase/src/corelib/doc/images/cursor-whatsthis.png`
- **Purpose:** Cursor icon sample (`whatsthis` help cursor).
- **Important symbols/config:** Indexed PNG (~32x32).
- **Dependencies:** PNG rendering.
- **Integration role:** Cursor docs.
- **Risks:** No semantic text in image asset itself.
- **Study notes:** Ensure caption clearly states mapping to cursor enum.

### `sources/desktop/qtbase/src/corelib/doc/images/javaiterators1.png`
- **Purpose:** Raster version of first Java-iterator concept diagram.
- **Important symbols/config:** Binary PNG; likely derived from paired SVG.
- **Dependencies:** PNG rendering.
- **Integration role:** Static fallback image.
- **Risks:** Can desync from `javaiterators1.svg`.
- **Study notes:** Prefer modifying SVG, regenerate PNG if required.

### `sources/desktop/qtbase/src/corelib/doc/images/javaiterators1.svg`
- **Purpose:** Vector diagram showing linear nodes `A B C D` with downward red `next()`-style arrows.
- **Important symbols/config:** Classes (`box-style`, `line-style`, `text-style`, `fill-style`), dark/light theme selectors, grouped transforms at fixed x offsets.
- **Dependencies:** SVG/CSS, Arial font.
- **Integration role:** Concept figure for iterator traversal.
- **Risks:** Theme rules duplicated (`svg.dark` + `[data-theme=...]`); hardcoded geometry.
- **Study notes:** Keep text labels and arrow direction synchronized with narrative text.

### `sources/desktop/qtbase/src/corelib/doc/images/javaiterators2.png`
- **Purpose:** Raster version of second iterator diagram (next/previous).
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback/static in docs.
- **Risks:** Drift from SVG.
- **Study notes:** Treat as generated/derivative.

### `sources/desktop/qtbase/src/corelib/doc/images/javaiterators2.svg`
- **Purpose:** Vector diagram combining red `next()` and blue `previous()` paths.
- **Important symbols/config:** Adds `np-line-style`/`np-fill-style`, `small-text-style` labels (`previous()`, `next()`), theme-aware blue variant in dark mode.
- **Dependencies:** SVG/CSS.
- **Integration role:** Explains bidirectional iteration semantics.
- **Risks:** Mixed color semantics rely on text + color; accessibility risk if color-only.
- **Study notes:** Ensure contrast of blue arrows in both themes.

### `sources/desktop/qtbase/src/corelib/doc/images/modelindex-no-parent.png`
- **Purpose:** Raster model-index grid example without parent index.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback image for model/index docs.
- **Risks:** Desync vs SVG, no live text.
- **Study notes:** Edit SVG first.

### `sources/desktop/qtbase/src/corelib/doc/images/modelindex-no-parent.svg`
- **Purpose:** Vector grid illustrating row/column index selection and no-parent context.
- **Important symbols/config:** Line/fill/text/italic/bold classes, dashed paths for omitted regions, highlighted selected cell, callout box “Model index” with `row=1`, `column=2`.
- **Dependencies:** SVG/CSS.
- **Integration role:** Core explanatory figure in model/view docs.
- **Risks:** Many manually placed dashed segments; easy to break alignment.
- **Study notes:** Preserve coordinate consistency and callout linkage when editing.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-append-columns.png`
- **Purpose:** Raster sequence frame for append-columns operation.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Doc animation/frame-style illustration.
- **Risks:** Drift from SVG.
- **Study notes:** Keep with related append/insert/remove family.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-append-columns.svg`
- **Purpose:** Vector frame showing columns `6,7,8` being appended (highlighted green).
- **Important symbols/config:** `highlighted-style`, directional arrow path (`fill-style`) from intermediate row to final row.
- **Dependencies:** SVG/CSS.
- **Integration role:** Demonstrates `beginAppendColumns` semantics visually.
- **Risks:** High reliance on positional convention (top/middle/bottom rows).
- **Study notes:** Keep numbering progression accurate across companion files.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-append-rows.png`
- **Purpose:** Raster sequence frame for append-rows.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Doc figure fallback.
- **Risks:** Drift from SVG.
- **Study notes:** Treat as derivative asset.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-append-rows.svg`
- **Purpose:** Vector frame showing rows `4,5` appended.
- **Important symbols/config:** Green highlighted new rows; arrow from source column to appended rows.
- **Dependencies:** SVG/CSS.
- **Integration role:** Visual for row append lifecycle.
- **Risks:** Misaligned arrow can miscommunicate insertion side.
- **Study notes:** Verify row order and highlight semantics.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-insert-columns.png`
- **Purpose:** Raster frame for insert-columns operation.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback/static docs.
- **Risks:** Drift from SVG.
- **Study notes:** Keep in sync with `insert-rows` visual language.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-insert-columns.svg`
- **Purpose:** Vector frame showing insertion of columns before existing ones.
- **Important symbols/config:** Green inserted cells (`4,5,6`), faded shifted labels (`4`), dashed terminal column, arrow marker near insertion point, `faded-text-style`.
- **Dependencies:** SVG/CSS.
- **Integration role:** Explains index shifting during insertion.
- **Risks:** Faded labels are semantic-critical; accidental style edits break meaning.
- **Study notes:** Preserve distinction: highlighted=new, faded=shifted old.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-insert-rows.png`
- **Purpose:** Raster frame for insert-rows operation.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback/static docs.
- **Risks:** Drift from SVG.
- **Study notes:** Derived from SVG workflow.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-insert-rows.svg`
- **Purpose:** Vector frame showing inserted rows in middle and shifted old rows.
- **Important symbols/config:** Highlighted inserted `2,3,4`; faded shifted `2`; dashed bottom placeholders; directional arrow.
- **Dependencies:** SVG/CSS.
- **Integration role:** Teaches row insertion and index remapping.
- **Risks:** Visual complexity (3 columns of state) prone to mis-edit.
- **Study notes:** Keep state columns coherent: before / inserting / after.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-remove-columns.png`
- **Purpose:** Raster frame for remove-columns operation.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback/static docs.
- **Risks:** Drift from SVG.
- **Study notes:** Same sequence family as append/insert/remove.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-remove-columns.svg`
- **Purpose:** Vector frame showing selected columns removed and later columns shifted left.
- **Important symbols/config:** Highlighted removed `4,5,6`; faded post-shift `7,8,9,10`; dashed tail; arrow indicating removal boundary.
- **Dependencies:** SVG/CSS.
- **Integration role:** Explains column removal index updates.
- **Risks:** Numeric labels encode semantics; any mismatch is misleading.
- **Study notes:** Validate numbers against API examples.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-remove-rows.png`
- **Purpose:** Raster frame for remove-rows operation.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback/static docs.
- **Risks:** Drift from SVG.
- **Study notes:** Derived/paired asset.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-begin-remove-rows.svg`
- **Purpose:** Vector frame for row removal and upward shift.
- **Important symbols/config:** Highlighted removed rows `2,3`; faded replacement rows `4,5`; dashed placeholders; left-pointing arrow.
- **Dependencies:** SVG/CSS.
- **Integration role:** Visual explanation of `beginRemoveRows`.
- **Risks:** Faded/highlight conventions must remain consistent across series.
- **Study notes:** Keep visual grammar identical to column-removal counterpart.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-move-rows-1.png`
- **Purpose:** Raster multi-stage frame for move-rows (step 1).
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Fallback in model/view move-row docs.
- **Risks:** Drift from SVG; large raster harder to audit.
- **Study notes:** Use SVG as source-of-truth.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-move-rows-1.svg`
- **Purpose:** Vector step 1 showing selected rows and destination structure across three state columns.
- **Important symbols/config:** Repeated grids in one canvas (`<g transform>`), highlighted rows, faded rows, two arrows (selection and move direction).
- **Dependencies:** SVG/CSS.
- **Integration role:** First frame of move-rows walkthrough.
- **Risks:** Dense manual coordinates; easy to desync among 3 columns.
- **Study notes:** Edit with coordinate discipline; consider helper generation if frequently changed.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-move-rows-2.png`
- **Purpose:** Raster move-rows step 2.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Sequence continuation.
- **Risks:** Drift from SVG.
- **Study notes:** Keep numbering/state continuity with step 1 and 3.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-move-rows-2.svg`
- **Purpose:** Vector step 2 with highlighted moved block in intermediate and target positions.
- **Important symbols/config:** Same class system; highlighted/faded semantics; arrows adjusted for second stage.
- **Dependencies:** SVG/CSS.
- **Integration role:** Middle frame of move-rows operation.
- **Risks:** Sequence semantics break if stage ordering/numbers changed inconsistently.
- **Study notes:** Compare side-by-side with steps 1/3 after edits.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-move-rows-3.png`
- **Purpose:** Raster move-rows final step.
- **Important symbols/config:** Binary PNG.
- **Dependencies:** PNG rendering.
- **Integration role:** Final state fallback image.
- **Risks:** Drift from SVG.
- **Study notes:** Ensure final ordering matches API behavior.

### `sources/desktop/qtbase/src/corelib/doc/images/modelview-move-rows-3.svg`
- **Purpose:** Vector final step with row `2` moved to new top position in target column.
- **Important symbols/config:** Single highlighted source/target cell, faded displaced rows (`0,1`), arrows indicating extraction+insertion.
- **Dependencies:** SVG/CSS.
- **Integration role:** Finalization frame in move-rows docs.
- **Risks:** Small coordinate changes can invalidate directional narrative.
- **Study notes:** This file encodes the “after” state; use it to validate prior frames.

