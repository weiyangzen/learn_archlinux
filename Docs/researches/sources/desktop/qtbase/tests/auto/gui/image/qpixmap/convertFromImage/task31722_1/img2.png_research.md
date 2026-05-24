# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_1/img2.png

Source group: `group-016171-261aaccdd8c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_1/img1.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_1/img1.png)
- **Purpose**: First input fixture (`img1`) for the `"Task 31722 1"` row in [`tst_qpixmap.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:295), used before replacing with `img2` in `QPixmap::fromImage`.
- **Important symbols/configuration**:
  - PNG: `16x16`, `8-bit RGBA`, non-interlaced.
  - Size: `26,532` bytes.
  - Embedded text chunks include `Software=Macromedia Fireworks MX` and `Creation Time=09/23/03`.
  - Contains many non-critical ancillary/private chunks (large metadata footprint).
  - SHA-256: `105e6539fc2beb41a95cd9dfbb0316671e1fa985f8b5fbe229fd6bd2f718484a`.
- **Dependencies**:
  - Loaded via `QImage::load(...)` in `convertFromImage_data()` (`Task 31722 1` dataset).
  - Included in test packaging via [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/CMakeLists.txt:46) (`TESTDATA` + explicit resource list).
- **Integration role**:
  - Acts as the “previous image” state before reassignment to `img2` in `convertFromImage()`; helps exercise replacement semantics rather than single-load behavior.
- **Risks**:
  - Re-exporting/optimizing may strip private chunks or alter pixels; either can silently change regression coverage.
  - If accidentally made visually identical to `img2`, this test loses bug-detection power for stale-update paths.
- **Study notes**:
  - High metadata-to-pixel ratio suggests this fixture likely preserves a historical real-world edge case, not just image content.

### FILE: [sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_1/img2.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/convertFromImage/task31722_1/img2.png)
- **Purpose**: Second input fixture (`img2`) and expected final content for `"Task 31722 1"` in `convertFromImage()`.
- **Important symbols/configuration**:
  - PNG: `16x16`, `8-bit RGBA`, non-interlaced.
  - Size: `160` bytes.
  - Minimal chunk structure (`IHDR`, `IDAT`, `IEND` observed; no notable metadata).
  - SHA-256: `1c8a57adcef0fe7edfab5938e7a160cdb647141e69465660fa3e4fbdcb3ed4e0`.
- **Dependencies**:
  - Loaded in the same dataset row as `img1` ([`tst_qpixmap.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp:296)).
  - Registered as test data in [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qpixmap/CMakeLists.txt:47).
- **Integration role**:
  - Used twice in `convertFromImage()`: once to overwrite prior pixmap state, once to construct `res` for equality check; this anchors expected post-conversion result.
- **Risks**:
  - Any pixel-level change directly shifts expected equality behavior and can invalidate historical regression intent.
  - Because it is tiny/minimal, accidental replacement with another small PNG is easy; hash pinning is useful in audits.
- **Study notes**:
  - Strong contrast vs `img1` (tiny/minimal vs large/metadata-heavy) is likely intentional to cover parser/decoder + replacement path interactions.

