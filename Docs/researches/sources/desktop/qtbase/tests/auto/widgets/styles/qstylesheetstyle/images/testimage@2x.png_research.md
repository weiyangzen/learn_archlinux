# Research: sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/images/testimage@2x.png

Source group: `group-016783-b77efaea3079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/images/testimage.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/images/testimage.png)

- Purpose: Base stylesheet background asset for non-HiDPI path in `qstylesheetstyle` tests.
- Important symbols/configuration: Exposed as Qt resource `:/images/testimage.png` via [resources.qrc:4](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/resources.qrc:4), packaged by [CMakeLists.txt:16](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/CMakeLists.txt:16), referenced in [tst_qstylesheetstyle.cpp:2541](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/tst_qstylesheetstyle.cpp:2541).
- Dependencies: Qt resource system (`.qrc` + `BUILTIN_TESTDATA`), stylesheet image loading, `QHighDpiScaling` test setup.
- Integration role: In `highdpiImages()`, this base URL is always requested; when DPR factor is `1.0`, test expects base-image color result (row `"lowdpi"` expects red in [tst_qstylesheetstyle.cpp:2526](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/tst_qstylesheetstyle.cpp:2526)).
- Risks: Asset-content coupling is strict (color-driven assertion). Any image edit can break test semantics. Since base and `@2x` are both 100x100, this test validates variant selection, not resolution scaling quality.
- Study notes: File metadata indicates PNG RGB 100x100, non-interlaced, with GIMP comment; useful when checking unexpected color/assertion failures.

### FILE: [sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/images/testimage@2x.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/images/testimage@2x.png)

- Purpose: HiDPI variant paired with `testimage.png` for automatic `@2x` resource selection.
- Important symbols/configuration: Naming suffix `@2x` is the key convention; included in [resources.qrc:5](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/resources.qrc:5) and [CMakeLists.txt:17](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/CMakeLists.txt:17).
- Dependencies: Qt high-DPI image lookup during stylesheet background-image resolution when using the base URL.
- Integration role: `highdpiImages()` does not reference this file directly; it relies on Qt selecting it when simulated screen factor is `2.0` ([tst_qstylesheetstyle.cpp:2525](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/tst_qstylesheetstyle.cpp:2525), [2540](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/styles/qstylesheetstyle/tst_qstylesheetstyle.cpp:2540)). Expected rendered color for `"highdpi"` is green.
- Risks: If suffix handling, resource inclusion, or filename convention breaks, test silently falls back to base image and fails color assertion. Equal pixel dimensions to base image also mean no coverage of true 1x/2x geometry scaling behavior.
- Study notes: Metadata matches base file format class (PNG RGB 100x100, non-interlaced, GIMP comment), so behavioral distinction is content/selection, not container format.

