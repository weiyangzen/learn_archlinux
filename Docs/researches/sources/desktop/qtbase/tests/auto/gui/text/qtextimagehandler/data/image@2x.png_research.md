# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextimagehandler/data/image@2x.png

Source group: `group-016296-32ee0c0da183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextimagehandler/data/image.png`
- **Purpose**: Baseline image fixture for `tst_qtextimagehandler`; represents the default asset loaded from `<img src="...image.png">`.
- **Key properties**: PNG, `16x16`, `8-bit RGB`, non-interlaced, `101` bytes, standard chunk layout (`IHDR`, `pHYs`, `IDAT`, `IEND`).
- **Important symbols/config**: Included in test packaging via `CMakeLists.txt` `test_data` list and embedded as a qrc resource. Referenced by `QFINDTESTDATA("data/image.png")` and `:/data/image.png` test rows.
- **Dependencies**: Qt image loading path used by `QTextImageHandler` drawing (via `QTextDocument`/`QPainter` flow); relies on test data deployment and resource embedding.
- **Integration role**: Used across:
  - source loading variants (`file`, `file_url`, `resource`, `qrc_url`)
  - custom scheme plumbing checks
  - max-width layout scaling assertions
  - DPR selection baseline in `loadAtNImages()` (DPR 1 path)
- **Risks**: If pixel content changes, color assertions in `loadAtNImages()` can fail; if removed from `TESTDATA`/resource list, file/qrc variants fail independently of handler logic.
- **Study notes**: This file is not directly “special DPI”; it is the base name that triggers paired-asset lookup behavior when rendered at high DPR.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextimagehandler/data/image@2x.png`
- **Purpose**: High-DPI companion fixture for `image.png`, exercising automatic `@2x` asset selection.
- **Key properties**: PNG, `16x16`, `8-bit RGB`, non-interlaced, `102` bytes (1 byte larger than base), different compressed payload/hash from `image.png`.
- **Important symbols/config**: Packaged in the same `test_data` list/resource bundle; not referenced directly in test rows, but discovered via naming convention.
- **Dependencies**: Implicitly depends on Qt high-DPI image resolution behavior (`<base>@2x.<ext>` lookup) during `QTextImageHandler::drawObject`.
- **Integration role**: In `loadAtNImages()`, when target paint device DPR is `2`, expected pixel color switches (test expects green), validating that `@2x` variant is selected instead of base image content.
- **Risks**: Renaming or removing `@2x` suffix breaks the DPR-2 branch silently into fallback behavior; content drift can invalidate the color-based assertion while all paths still “load”.
- **Study notes**: This is a behavioral fixture, not just duplicate data; its filename convention is part of the test contract.

