# Research: sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/paste.png

Source group: `group-017133-a71a84a80c7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/copy.png`
- **Purpose**: Raster icon asset for a “Copy” command in the Qt Widgets MDI manual example (inferred from filename/path).
- **Important symbols/config**: PNG with `IHDR` indicating **32x32**, RGBA (`8-bit`, color type `6`), includes `gAMA` and `tEXt Software=Adobe ImageReady`.
- **Dependencies**: Standard PNG decoding via Qt image plugins (`QImageReader`/`QPixmap` stack) at runtime.
- **Integration role**: UI asset likely bound to a `QAction` icon in the MDI main-window example.
- **Risks**: Binary asset hard to diff/review; visual regressions are not caught by compile-time checks.
- **Study notes**: Small fixed-size icon; likely part of a consistent action-icon set.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/cut.png`
- **Purpose**: “Cut” toolbar/menu icon asset for the same MDI example flow.
- **Important symbols/config**: PNG, `IHDR` shows **32x32** RGBA (`8-bit`, type `6`), with `gAMA` and Adobe ImageReady text chunk.
- **Dependencies**: PNG loader support in Qt runtime.
- **Integration role**: Expected to pair with edit actions (`Cut/Copy/Paste`) in main-window command wiring.
- **Risks**: Filename-driven semantic mapping; accidental rename/removal can silently break icon loading.
- **Study notes**: Metadata pattern matches other 32x32 action icons in this folder.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/new.png`
- **Purpose**: “New” document/window icon for MDI example commands.
- **Important symbols/config**: PNG, **32x32** RGBA (`IHDR`), includes `gAMA` + Adobe ImageReady `tEXt`.
- **Dependencies**: Same Qt PNG decode pipeline.
- **Integration role**: Likely used by “New” action in menu/toolbar and potentially MDI child creation flow.
- **Risks**: If UI expects multi-resolution icon sets, single-size assets can appear blurry under scaling.
- **Study notes**: Consistent with sibling assets; appears authored/exported with Adobe ImageReady.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/open.png`
- **Purpose**: “Open” action icon asset.
- **Important symbols/config**: PNG, **32x32** RGBA (`8-bit`), `gAMA` and Adobe ImageReady text metadata present.
- **Dependencies**: Qt image format support for PNG.
- **Integration role**: Likely bound to file-open action in the example main window.
- **Risks**: Manual test sample depends on local asset paths/resources; missing file may degrade UI without functional failure.
- **Study notes**: Larger compressed payload than some peers suggests more detail, but still same logical icon class.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/paste.png`
- **Purpose**: “Paste” action icon in edit command group.
- **Important symbols/config**: PNG, **32x32** RGBA (`IHDR`), contains standard gamma/software metadata chunks.
- **Dependencies**: Qt PNG reading; any resource packaging step used by this example.
- **Integration role**: Completes edit-action icon triad with cut/copy.
- **Risks**: Asset-only changes can be missed in code review unless visual checks are performed.
- **Study notes**: Naming and dimensions align with expected action icon conventions in classic Qt examples.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mdi/images/save.png`
- **Purpose**: “Save” icon asset for file command set.
- **Important symbols/config**: PNG with `IHDR` indicating **128x128** RGBA (`8-bit`, type `6`), plus `sBIT` and `pHYs` chunks (extra bit-depth/pixel-density metadata), and IDAT data.
- **Dependencies**: Same Qt PNG decode path; UI code may scale this down for toolbar use.
- **Integration role**: File-save visual in the MDI example; potentially reused for high-DPI rendering due to larger base size.
- **Risks**: Size mismatch vs other 32x32 icons can cause inconsistent appearance or unexpected scaling artifacts depending on icon handling.
- **Study notes**: This file is structurally richer and much larger than peers; worth checking whether the example intentionally mixes icon resolutions.

