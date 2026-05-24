# Research: sources/desktop/qtbase/tests/auto/gui/image/qmovie/multiframe/Obj_N2_Internal_Mem.ico

Source group: `group-016167-e83e81ac181b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/tests/auto/gui/image/qmovie/multiframe/Obj_N2_Internal_Mem.ico](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qmovie/multiframe/Obj_N2_Internal_Mem.ico)

- **Purpose**
  - Binary test fixture for Qt `QMovie` multi-frame behavior on ICO (non-GIF animation-like usage).
  - Supplies a deterministic multi-frame source for `multiFrameImage()` in [`tst_qmovie.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qmovie/tst_qmovie.cpp:321).

- **Important symbols / configuration (from ICO header)**
  - `ICONDIR`: `reserved=0`, `type=1` (icon), `count=9`.
  - Contains 9 embedded images arranged as 3 sizes × 3 depths:
  - `16x16`: 4bpp, 8bpp, 32bpp.
  - `32x32`: 4bpp, 8bpp, 32bpp.
  - `48x48`: 4bpp, 8bpp, 32bpp.
  - File size: `25214` bytes.
  - This matches test expectation `expectedFrameCount = 9` in [`tst_qmovie.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qmovie/tst_qmovie.cpp:322).

- **Dependencies**
  - Consumed through Qt image stack (`QMovie`/`QImageReader` ICO handler), not directly parsed by test code.
  - Included in test packaging/resources via [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qmovie/CMakeLists.txt:34).

- **Integration role**
  - Core input for regression coverage of “multi-frame but not traditional animation format” behavior.
  - Test asserts:
  - frame count is 9,
  - playback finishes once,
  - no `QMovie::error`,
  - `frameChanged` emitted 9 times,
  - frame delay range remains bounded during accelerated playback.

- **Risks**
  - Opaque binary: hard to review in diffs; accidental replacement can silently alter frame count/order/depth.
  - Any change to embedded frame metadata can break strict assertions in test logic.
  - ICO feature gating (`#ifndef QT_NO_ICO`) means coverage disappears in builds without ICO support.

- **Study notes**
  - Fast sanity checks: `file` + `xxd` confirm ICONDIR count and entry layout.
  - If fixture is regenerated, preserve `count=9` and multi-size/multi-bpp structure to keep test intent intact.

