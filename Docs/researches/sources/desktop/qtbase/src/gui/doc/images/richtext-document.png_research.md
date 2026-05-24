# Research: sources/desktop/qtbase/src/gui/doc/images/richtext-document.png

Source group: `group-014294-949516de18c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/images/richtext-document.png`

- **Purpose**: Diagram image for the Rich Text docs, illustrating QTextDocument structure (frames/blocks hierarchy).
- **Important symbols/configuration**: Referenced by `\inlineimage richtext-document.png` in `src/gui/doc/src/richtext.qdoc` on page `richtext-structure.html`; caption text is “Document structure with frames and text blocks”.
- **Dependencies**: Qt doc toolchain (QDoc) and PNG asset loading during documentation generation.
- **Integration role**: Visual support for conceptual documentation of rich text internals; not used by runtime QtGui code paths.
- **Risks**: Asset drift (diagram no longer matching current docs terminology/behavior), missing/corrupt file causing broken image in generated docs, grayscale readability concerns in some outputs.
- **Study notes**: `file` reports `233x221`, `8-bit grayscale`, non-interlaced, size `8126` bytes; direct code/docs reference found once.

## FILE: `sources/desktop/qtbase/src/gui/doc/images/texttable-merge.png`

- **Purpose**: “After merge” table-state illustration for `QTextTable` documentation.
- **Important symbols/configuration**: Used in `src/gui/text/qtexttable.cpp` class docs via `\inlineimage texttable-merge.png` in the merge/split explanation block tied to `mergeCells()`/`splitCell()`.
- **Dependencies**: QDoc extraction from C++ comments plus PNG asset packaging in docs build.
- **Integration role**: API usage documentation aid for table-cell merging workflow; complements snippet references (`textdocument-texttable/main.cpp`).
- **Risks**: Screenshot may become inconsistent with snippet output or API narrative; palette image may render poorly under some theme/export pipelines.
- **Study notes**: `file` reports `120x70`, `8-bit colormap`, non-interlaced, size `746` bytes; referenced once in `qtexttable.cpp` doc block.

## FILE: `sources/desktop/qtbase/src/gui/doc/images/texttable-split.png`

- **Purpose**: “Before/after split” table-state illustration for `QTextTable` docs.
- **Important symbols/configuration**: Used twice in `src/gui/text/qtexttable.cpp` docs (`\inlineimage texttable-split.png`) to show initial separate-header state and final restored state after split.
- **Dependencies**: Same QDoc + PNG doc-asset pipeline as above.
- **Integration role**: Brackets the merge/split walkthrough visually, reinforcing that split returns to original layout.
- **Risks**: If either usage or caption changes without updating the image, docs become misleading; duplicate use amplifies impact of stale/broken asset.
- **Study notes**: `file` reports `138x69`, `8-bit colormap`, non-interlaced, size `753` bytes; referenced twice in the same `QTextTable` documentation table.

