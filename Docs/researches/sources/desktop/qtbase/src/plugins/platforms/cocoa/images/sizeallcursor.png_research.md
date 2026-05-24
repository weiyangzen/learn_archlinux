# Research: sources/desktop/qtbase/src/plugins/platforms/cocoa/images/sizeallcursor.png

Source group: `group-014559-d02a0698c48f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/images/pluscursor.png`

- **Purpose**: 16x16 RGBA cursor bitmap asset for Cocoa plugin image set.
- **Important symbols/config**: No direct string reference found in `qcocoacursor.mm` or Cocoa `CMakeLists.txt` resource list; PNG chunks are `IHDR,iCCP,pHYs,IDAT,IEND`.
- **Dependencies**: Standard PNG decode path via Qt image/pixmap stack if loaded.
- **Integration role**: In this tree snapshot, appears **not wired** into Cocoa resource bundle or cursor-shape switch.
- **Risks**: Possible orphan/stale asset; can confuse maintainers and drift from real cursor mapping.
- **Study notes**: If expected to be used (for drag-copy style plus overlay), verify historical commits or other branches; current Cocoa code uses `[NSCursor dragCopyCursor]` for `Qt::DragCopyCursor` rather than this PNG.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/images/sizeallcursor.png`

- **Purpose**: Custom Cocoa pixmap for `Qt::SizeAllCursor` (move cursor).
- **Important symbols/config**:
  - Loaded at `qcocoacursor.mm` in `case Qt::SizeAllCursor`.
  - Resource path: `:/qt-project.org/mac/cursors/images/sizeallcursor.png`.
  - Added to `qcocoaresources_resource_files` in Cocoa `CMakeLists.txt`.
  - Hotspot forced to `QPoint(8, 8)`.
- **Dependencies**: Qt resource system (`qt_internal_add_resource`), `QPixmap`, cursor creation helpers in `qcocoacursor.mm`.
- **Integration role**: Overrides platform default for this shape with Qt-shipped bitmap, ensuring consistent appearance.
- **Risks**: Hotspot hardcoded for 16x16; replacing image dimensions without code update will misalign pointer semantics.
- **Study notes**: File is 16x16 RGBA (703 bytes), distinct hash from other cursor assets.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/images/spincursor.png`

- **Purpose**: Custom wait/spinning cursor image used for `Qt::WaitCursor` on Cocoa.
- **Important symbols/config**:
  - Loaded at `qcocoacursor.mm` in `case Qt::WaitCursor`.
  - Resource path: `:/qt-project.org/mac/cursors/images/spincursor.png`.
  - Included in Cocoa resource list in `CMakeLists.txt`.
- **Dependencies**: Qt resource bundle and `QPixmap`-to-`NSCursor` conversion path.
- **Integration role**: Provides explicit busy/wait visual when non-clickable wait cursor is requested.
- **Risks**: Potential UX mismatch with newer macOS native animated cursors (static bitmap vs OS-native behavior).
- **Study notes**: 16x16 RGBA (748 bytes); shares ICC-profile style metadata with other images.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/images/waitcursor.png`

- **Purpose**: Custom busy-but-clickable cursor image mapped to `Qt::BusyCursor` fallback path.
- **Important symbols/config**:
  - Loaded at `qcocoacursor.mm` in `case Qt::BusyCursor` inside pixmap-based creation switch.
  - Resource path: `:/qt-project.org/mac/cursors/images/waitcursor.png`.
  - Included in Cocoa resource file list.
  - Separate earlier path in shape-to-`NSCursor` mapping tries private API `busyButClickableCursor`; this image supports fallback behavior.
- **Dependencies**: Qt resource system, `QPixmap`, Cocoa cursor construction helpers.
- **Integration role**: Ensures `Qt::BusyCursor` still renders when private Cocoa selector is unavailable or not used.
- **Risks**: Reliance on private-API probing plus fallback can create version-dependent behavior differences across macOS/SDK targets.
- **Study notes**: 16x16 RGBA (724 bytes), unique hash; chunk layout `IHDR,iCCP,pHYs,IDAT,IEND`.

