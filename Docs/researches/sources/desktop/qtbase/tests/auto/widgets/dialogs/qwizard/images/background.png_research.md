# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/images/background.png

Source group: `group-016711-a9b4ceff4b17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/images/background.png`
- Purpose: Fixture image for `QWizard::BackgroundPixmap` in wizard visual/state-combination tests.
- Important symbols/config: Bound via `setPixmap(QWizard::BackgroundPixmap, QPixmap(":/images/background.png"))` in [`tst_qwizard.cpp:1778`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:1778). Participates in pixmap precedence checks in [`tst_qwizard.cpp:421`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:421).
- Dependencies: Included as built-in test data in [`CMakeLists.txt:16`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/CMakeLists.txt:16). Loaded through Qt resource path `:/images/...`.
- Integration role: Affects rendered wizard snapshots in `combinations()` via `TestWizard` initialization and `grab()`/`QImage` comparison logic ([`tst_qwizard.cpp:2071`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:2071), [`tst_qwizard.cpp:2092`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:2092)).
- File facts: PNG 220x380, 8-bit RGBA (color type 6), non-interlaced, ~22.9 KB.
- Risks: RGBA alpha blending can increase cross-platform raster differences in screenshot-equality tests; changing dimensions can alter layout/min-size behavior and cascade into combination-test failures.
- Study notes: If visual flakiness appears, inspect `grabWidget`/`createImage` conversion pipeline and style-dependent background behavior first.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/images/banner.png`
- Purpose: Fixture for header banner rendering (`QWizard::BannerPixmap`), especially in Modern-style/header scenarios.
- Important symbols/config: Set in [`tst_qwizard.cpp:1777`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:1777). Related behavior tested with `StretchBanner` in [`tst_qwizard.cpp:453`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:453).
- Dependencies: Built-in test data entry in [`CMakeLists.txt:17`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/CMakeLists.txt:17).
- Integration role: Contributes to deterministic screenshot comparisons in operation-combination tests and to header-width/stretch behavior checks.
- File facts: PNG 500x75, 8-bit indexed/palette (color type 3), non-interlaced, ~4.2 KB.
- Risks: Palette remapping/optimization can subtly shift colors in pixel-diff tests; aspect-ratio or size changes can invalidate width/resize assumptions around banner stretching.
- Study notes: When banner-related tests fail, check subtitle/header activation path and `StretchBanner` option interactions before suspecting unrelated layout code.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/images/logo.png`
- Purpose: Fixture for `QWizard::LogoPixmap` in header decoration and wizard/page pixmap override precedence tests.
- Important symbols/config: Loaded in [`tst_qwizard.cpp:1780`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:1780). Page override semantics validated in [`tst_qwizard.cpp:423`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:423).
- Dependencies: Included in built-in test resources at [`CMakeLists.txt:18`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/CMakeLists.txt:18).
- Integration role: Ensures per-page pixmap override differs from wizard default while still participating in full-window screenshot comparisons.
- File facts: PNG 64x64, 8-bit indexed/palette (color type 3), includes `tRNS` transparency chunk, non-interlaced, ~1.7 KB.
- Risks: Removing/altering `tRNS` changes transparency edges and can break pixel-level comparison expectations; small icon size makes scaling artifacts more visible under style/font changes.
- Study notes: For logo-only diffs, validate transparency handling and page-vs-wizard pixmap fallback resolution first.

## `sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/images/watermark.png`
- Purpose: Fixture for `QWizard::WatermarkPixmap` in left-side decorative region and style/layout comparison tests.
- Important symbols/config: Set in `TestWizard` at [`tst_qwizard.cpp:1779`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:1779). Related layout option behavior (`ExtendedWatermarkPixmap`) tested with a synthetic pixmap in [`tst_qwizard.cpp:1068`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/tst_qwizard.cpp:1068).
- Dependencies: Registered as test data in [`CMakeLists.txt:19`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/dialogs/qwizard/CMakeLists.txt:19).
- Integration role: Used in baseline `TestWizard` screenshots for operation-combination equality/non-equality assertions.
- File facts: PNG 168x375, 8-bit indexed/palette (color type 3), non-interlaced, ~15.8 KB.
- Risks: Large vertical graphic strongly influences page composition; dimension edits can shift text/button geometry and trigger broad snapshot diffs unrelated to logic changes.
- Study notes: Distinguish failures from this static fixture vs `ExtendedWatermarkPixmap` tests (which use generated 200x400 black pixmaps) to avoid false attribution.

