# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_0/img1.png

Source group: `group-016170-359d703b9dfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_0/img1.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_0/img1.png)
- **Purpose:** Regression fixture for `QPixmap` image conversion/load behavior in the `Task 31722 0` dataset used by [`tst_qpixmap.cpp:278`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:278), [`:313`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:313), and [`:1629`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:1629).
- **Important symbols/configuration:** PNG 16x16 RGBA, non-interlaced, size `26622` bytes, SHA-256 `c72be6cc...069bd`. Contains many ancillary/private chunks (`sBIT`, `pHYs`, `tEXt`, and multiple nonstandard `mk*` chunks), plus `tEXtSoftware=Macromedia Fireworks MX`.
- **Dependencies:** Loaded via `QImage::load` and `QPixmap::load` in qpixmap auto tests; discovery/packaging via `QFINDTESTDATA("convertFromImage")` and CMake testdata/resource entries (see [`CMakeLists.txt:44`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/CMakeLists.txt:44)).
- **Integration role:** Serves as the “first image” baseline before replacing with `img2.png`, enabling assertions that conversion/load updates data and detaches correctly (`convertFromImageShouldDetach`, `detachOnLoad_QTBUG29639`).
- **Risks:** Re-export/recompression may strip or rewrite ancillary/private chunks while keeping pixels similar, weakening decoder/regression coverage; renaming/moving breaks fixed test paths.
- **Study notes:** Treat as byte-stable fixture; if touched, validate all `task31722_0` tests and compare chunk inventory, not only visual output.

## FILE: [sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_0/img2.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_0/img2.png)
- **Purpose:** Companion fixture paired with `img1.png` in `Task 31722 0` rows to trigger a content change during `fromImage`/`load` sequences (same call sites as above: [`tst_qpixmap.cpp:278`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:278), [`:317`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:317), [`:1630`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:1630)).
- **Important symbols/configuration:** PNG 16x16 RGBA, non-interlaced, size `149` bytes, SHA-256 `d50fc095...ee979`. Minimal structure (`IHDR` + single `IDAT` + `IEND`), no extra metadata chunks observed.
- **Dependencies:** Same Qt PNG decode path and same CMake testdata/resource registration (see [`CMakeLists.txt:45`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/CMakeLists.txt:45)).
- **Integration role:** Acts as the “second image” target to verify that replacing/convert-from-image actually changes pixmap contents and does not mutate prior shared copies.
- **Risks:** Because it is tiny and structurally simple, replacing it with another minimal PNG that is too similar to `img1` could reduce assertion strength (`a.toImage() != b.toImage()` paths).
- **Study notes:** Keep pair semantics with `img1` intact; when auditing regressions, inspect both byte identity and semantic difference between first/second load sequence.

