# Research: sources/desktop/qtbase/src/widgets/doc/images/stylesheet-border-image-stretched.png

Source group: `group-014773-398b8056928a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/images/selection2.png`
- **Purpose**: Screenshot for Model/View tutorial selection behavior.
- **Important symbols/config**: Referenced as `\image selection2.png` with caption about selected content in blue (`modelview.qdoc:435`).
- **Dependencies**: Qt docs build (`qdoc`) image asset resolution; PNG RGBA `270x214`.
- **Integration role**: Supports explanation of item selection visuals in `modelview.qdoc`.
- **Risks**: If missing/renamed, doc build gets broken image in selection section.
- **Study notes**: Compare nearby text in `modelview.qdoc` to ensure screenshot matches current selection semantics.

### `sources/desktop/qtbase/src/widgets/doc/images/shareddirmodel.png`
- **Purpose**: Shows tree+list views sharing `QFileSystemModel`.
- **Important symbols/config**: `\image shareddirmodel.png` (`model-view-programming.qdoc:223`).
- **Dependencies**: `qdoc`; PNG RGB `801x221`.
- **Integration role**: Visual anchor for “Using views with an existing model”.
- **Risks**: Drift if example code/UI style changes; screenshot may become inconsistent.
- **Study notes**: Validate against snippet block `shareddirmodel/main.cpp` in same section.

### `sources/desktop/qtbase/src/widgets/doc/images/sharedmodel-tableviews.png`
- **Purpose**: Demonstrates two table views sharing model but not selection model.
- **Important symbols/config**: `\image sharedmodel-tableviews.png` (`model-view-programming.qdoc:621`).
- **Dependencies**: `qdoc`; PNG RGB `573x232`.
- **Integration role**: Clarifies model sharing vs selection independence.
- **Risks**: Concept confusion if image/caption mismatches text.
- **Study notes**: Cross-check with section “Using multiple views of a model”.

### `sources/desktop/qtbase/src/widgets/doc/images/sharedselection-tableviews.png`
- **Purpose**: Demonstrates shared selection model across views.
- **Important symbols/config**: `\image sharedselection-tableviews.png` (`model-view-programming.qdoc:664`).
- **Dependencies**: `qdoc`; PNG RGB `572x232`.
- **Integration role**: Visual proof for `setSelectionModel()` explanation.
- **Risks**: If image stale, readers may misinterpret selection synchronization.
- **Study notes**: Compare with immediately preceding non-shared-selection image.

### `sources/desktop/qtbase/src/widgets/doc/images/simpleanchorlayout-example.png`
- **Purpose**: Inline illustration for `QGraphicsAnchorLayout` class docs.
- **Important symbols/config**: `\inlineimage simpleanchorlayout-example.png` in `qgraphicsanchorlayout.cpp:24` with caption text nearby.
- **Dependencies**: C++ doc comments parsed by `qdoc`; PNG RGBA `258x216`.
- **Integration role**: Embedded class-level explanatory diagram.
- **Risks**: Tight coupling to class narrative; missing asset weakens API doc comprehension.
- **Study notes**: Keep aligned with anchor examples/snippets in same comment block.

### `sources/desktop/qtbase/src/widgets/doc/images/simplerhiwidget-example.jpg`
- **Purpose**: Likely doc/example screenshot (name suggests `QRhiWidget` example).
- **Important symbols/config**: JPEG `590x327`, JFIF, 120 DPI metadata.
- **Dependencies**: None found in scanned `src/widgets` references.
- **Integration role**: **No in-tree reference found** via `rg` in provided source subtree.
- **Risks**: Potential orphan/stale asset; unnecessary repository weight.
- **Study notes**: Check broader repo/doc sets (outside scanned subtree) before cleanup.

### `sources/desktop/qtbase/src/widgets/doc/images/spinboxdelegate-example.webp`
- **Purpose**: Screenshot for custom `QSpinBox` delegate editing.
- **Important symbols/config**: `\image spinboxdelegate-example.webp` (`model-view-programming.qdoc:726`).
- **Dependencies**: `qdoc` image format support for WebP; file identified as RIFF WebP.
- **Integration role**: Supports delegate tutorial section.
- **Risks**: Toolchain/viewer compatibility if WebP handling differs in doc pipeline.
- **Study notes**: If portability issues arise, consider PNG fallback strategy.

### `sources/desktop/qtbase/src/widgets/doc/images/standard-views.png`
- **Purpose**: Overview image for QListView/QTreeView/QTableView.
- **Important symbols/config**: `\image standard-views.png` (`model-view-programming.qdoc:563`).
- **Dependencies**: `qdoc`; PNG RGB `953x214`.
- **Integration role**: High-level orientation image for view classes section.
- **Risks**: Large screenshot can age visually as platform theme changes.
- **Study notes**: Keep this and related tutorial screenshots stylistically consistent.

### `sources/desktop/qtbase/src/widgets/doc/images/standardwidget.png`
- **Purpose**: Compares standard widget architecture in tutorial intro.
- **Important symbols/config**: `\image standardwidget.png` (`modelview.qdoc:68`).
- **Dependencies**: `qdoc`; PNG RGB `160x110`.
- **Integration role**: One side of standard-vs-model/view comparison table.
- **Risks**: Conceptual mismatch if paired model-view image changes.
- **Study notes**: Treat with `modelview.png` as a coupled explanatory pair.

### `sources/desktop/qtbase/src/widgets/doc/images/stardelegate.png`
- **Purpose**: Screenshot for star-rating delegate example.
- **Important symbols/config**: `\image stardelegate.png` (`modelview.qdoc:511`).
- **Dependencies**: `qdoc`; PNG RGB `448x193`.
- **Integration role**: Concrete UI result for delegate section in tutorial.
- **Risks**: If delegate rendering changes, screenshot can mislead.
- **Study notes**: Verify against current delegate example output when updating docs.

### `sources/desktop/qtbase/src/widgets/doc/images/stringlistmodel.png`
- **Purpose**: Shows QListView bound to simple string list model.
- **Important symbols/config**: `\image stringlistmodel.png` (`model-view-programming.qdoc:599`).
- **Dependencies**: `qdoc`; PNG RGB `264x218`.
- **Integration role**: Bridges abstract model API text to visible result.
- **Risks**: Mismatch with editable behavior description if stale.
- **Study notes**: Re-capture if list editing UX changes in examples.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-border-image-normal.png`
- **Purpose**: “Before/normal” button image in stylesheet border-image guidance.
- **Important symbols/config**: `\image stylesheet-border-image-normal.png` (`stylesheet.qdoc:4476`); tied to `border-image` explanation and snippet `stylesheet/common-mistakes.cpp`.
- **Dependencies**: `qdoc`; PNG RGB `146x36`.
- **Integration role**: Visual reference for button appearance with border-image usage.
- **Risks**: If code snippet changes and image doesn’t, instruction quality drops.
- **Study notes**: Keep in sync with adjacent stretched/wrong comparison images.

### `sources/desktop/qtbase/src/widgets/doc/images/stylesheet-border-image-stretched.png`
- **Purpose**: “After resized with borders preserved” image in same stylesheet section.
- **Important symbols/config**: `\image stylesheet-border-image-stretched.png` (`stylesheet.qdoc:4486`).
- **Dependencies**: `qdoc`; PNG RGB `355x34`.
- **Integration role**: Demonstrates the key border slicing/stretching behavior.
- **Risks**: Regression in stylesheet rendering may not be obvious without periodic refresh.
- **Study notes**: Validate against current Qt style-engine behavior and snippet output.

