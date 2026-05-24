# Research: sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/images/head.png

Source group: `group-013633-ebdc8127837d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/images/head.png`

- **Purpose**: Binary UI asset (PNG, RGBA) used by the `dragdroprobot` example as an image drag payload/icon representing the robot head.
- **Important symbols/configuration**:
  - Resource path is `:/images/head.png`, loaded in [coloritem.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/coloritem.cpp:72).
  - Declared in Qt resource XML [robot.qrc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.qrc:3).
  - Also listed in CMake resource inputs [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/CMakeLists.txt:30) via `qt_add_resources(...)`.
- **Dependencies**:
  - Qt Resource System (`.qrc`/`qt_add_resources`).
  - Runtime consumers in Qt GUI stack: `QImage`, `QPixmap`, `QDrag`, `QMimeData` (in `coloritem.cpp` flow).
- **Integration role**:
  - Bundled into the executable resources and conditionally used during drag creation (`n++ > 2` and random branch) to set `mime->setImageData(image)` and drag pixmap.
- **Risks**:
  - Resource-path coupling across multiple files; rename/move requires synchronized updates.
  - If resource packaging breaks, runtime load at `QImage(":/images/head.png")` can silently yield empty image.
  - Binary asset diffs are opaque in code review; provenance/licensing changes are harder to audit.
  - Asset is scaled to `30x40` at use-site, so replacement images with very different aspect/content may render poorly.
- **Study notes**:
  - File metadata observed: PNG `132x177`, 8-bit RGBA, non-interlaced, size `4828` bytes.
  - SHA-256: `d936363d25c6c3e53ff89f0cab6a0d77b1c91024b4245e62517bb743850da2cd`.
  - Practical check when modifying: run the example and verify drag preview alignment with hotspot `(15, 30)`.

