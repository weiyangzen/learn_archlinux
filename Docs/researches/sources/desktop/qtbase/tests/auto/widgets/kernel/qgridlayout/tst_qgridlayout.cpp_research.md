# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/tst_qgridlayout.cpp

Source group: `group-016762-baca33249350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/.gitignore)
- Purpose: ignore the built test executable `tst_qgridlayout` in this test directory.
- Important configuration: single ignore entry, no patterns/wildcards.
- Dependencies: tied to Qt test target name from CMake (`qt_internal_add_test(tst_qgridlayout)`).
- Integration role: keeps local/CI build artifacts out of source control.
- Risks/study notes: if target name changes, ignore rule can become stale and artifact may appear as untracked.

## FILE: [sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/BLACKLIST](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/BLACKLIST)
- Purpose: platform-specific expected failures/skips for unstable cases.
- Important configuration: disables `minMaxSize`, `spacingsAndMargins`, and `styleDependentSpacingsAndMargins` on `android`, annotated with `QTBUG-87404` and `QTBUG-140038`.
- Dependencies: consumed by Qt test infrastructure when selecting runnable test rows/functions.
- Integration role: prevents known Android regressions from failing the suite while bugs remain open.
- Risks/study notes: blacklist can mask real fixes/regressions if not revisited after bug resolution.

## FILE: [sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/CMakeLists.txt)
- Purpose: defines and builds the `tst_qgridlayout` auto test.
- Important configuration: supports standalone test build (`Qt6BuildInternals` + `STANDALONE_TEST`), adds sources `tst_qgridlayout.cpp` and `sortdialog.ui`, enables `uic`.
- Dependencies: links both public and private Qt modules (`Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::WidgetsPrivate`), so test can use internal APIs/helpers.
- Integration role: hooks this test into QtBase test matrix and generates `ui_sortdialog.h` from the UI file.
- Risks/study notes: private-module linkage increases sensitivity to internal API churn; standalone/non-standalone conditions can diverge if not kept aligned.

## FILE: [sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/sortdialog.ui](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/sortdialog.ui)
- Purpose: fixture dialog used by `badDistributionBug()` to validate grid minimum-size behavior.
- Important symbols/configuration: top-level `QDialog` with `QGridLayout`, nested `QVBoxLayout`, `QGroupBox`, `QComboBox`, `QPushButton` (`okButton`, `moreButton`), explicit margins/spacing, and `okButton.clicked() -> accept()`.
- Dependencies: compiled by `uic` into `ui_sortdialog.h`; test code accesses generated members like `ui.gridLayout`, `ui.vboxLayout`, `ui.okButton`, `ui.moreButton`, `ui.primaryGroupBox`.
- Integration role: provides deterministic widget hierarchy/spans/spacers for layout regression coverage.
- Risks/study notes: UI structure/member naming changes can break test code assumptions; old-style `margin` property usage is legacy-sensitive.

## FILE: [sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/tst_qgridlayout.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qgridlayout/tst_qgridlayout.cpp)
- Purpose: comprehensive behavioral/regression suite for `QGridLayout` geometry, spacing, min/max constraints, item indexing, replacement, and crash safety.
- Important symbols/configuration: `tst_QGridLayout` test class with many slots; helper widgets/styles (`ItemTestWidget`, `SizeHinter`, `SizeHinterFrame`, `Qt42Style`, `CustomLayoutStyle`); data-driven tables (`spacingsAndMargins_data`, `minMaxSize_data`, `layoutSpacing_data`); regression tests for QTBUG tickets.
- Dependencies: Qt Test framework, Widgets stack, `QStyleFactory("windows")`, private helper `setFrameless()` from `qtesthelpers_p.h`, and generated `ui_sortdialog.h`.
- Integration role: validates layout engine internals under multiple style/spacing/margin policies and edge cases (hidden items, spanning to end with `-1`, invalid indexes, self-add guards).
- Risks: timing/display sensitivity (`qWait`, `qWaitForWindowExposed`, implicit `adjustSize`), environment dependency (Wayland skip, style availability, screen-size-dependent skips), and platform font/style variance affecting exact geometry assertions.
- Study notes: this file is split between deterministic unit checks and integration-like GUI geometry checks; the custom style classes are the key to understanding expected position math and style-dependent behavior.

