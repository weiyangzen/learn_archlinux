# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/16x16/actions/address-book-new.png

Source group: `group-016133-a5c222e7b9b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/16x16/actions/address-book-new.png`

- **Purpose:** 16x16 RGBA PNG fixture used by Qt `QIcon::fromTheme` tests to validate icon lookup through a parent theme.
- **Important symbols/configuration:**  
  - File basename `address-book-new` is the theme icon key used in `QIcon::fromTheme("address-book-new")` and `QIcon::hasThemeIcon("address-book-new")` ([tst_qicon.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/tst_qicon.cpp:703), [tst_qicon.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/tst_qicon.cpp:737)).  
  - Path `16x16/actions` aligns with theme directory config `Size=16`, `Context=Actions`, `Type=Fixed` in [index.theme](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/index.theme).  
  - Included as test resource in [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/CMakeLists.txt:59).
- **Dependencies:** `testtheme` inherits `themeparent` via [icons/testtheme/index.theme](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/index.theme), so this asset participates in inherited resolution.
- **Integration role:** Supports the “icon from parent theme” assertion path in `fromTheme()` and contributes one size variant among `themeparent`’s multi-size `address-book-new` set.
- **Risks:** Renaming/removing/moving this file or breaking `index.theme` directory declarations can make inherited icon lookup fail or become null in tests.
- **Study notes:** Binary-only asset (796 bytes, PNG RGBA). Contains embedded comment metadata (`(c) 2004 Jakub Steiner`, `Created with The GIMP`).

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/16x16/actions/appointment-new.png`

- **Purpose:** 16x16 RGBA PNG fixture for `appointment-new` theme icon resolution in `QIcon` theme tests.
- **Important symbols/configuration:**  
  - Basename `appointment-new` is loaded via `QIcon::fromTheme("appointment-new")` and used as the fallback target for `appointment-new-specific` ([tst_qicon.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/tst_qicon.cpp:721), [tst_qicon.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/tst_qicon.cpp:729)).  
  - Directory semantics come from `themeparent/index.theme` `16x16/actions` fixed-size declaration ([index.theme](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/index.theme)).  
  - Packaged in test resources at [CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/image/qicon/CMakeLists.txt:60).
- **Dependencies:** Works with theme search paths (`:/icons`, `:/second_icons`), current theme name (`testtheme`), and inheritance chain (`testtheme -> themeparent`) in `fromTheme()`.
- **Integration role:** Part of the icon set that makes `appointment-new` non-null and provides expected available sizes/pixmap behavior in theme lookup tests.
- **Risks:** Asset/path drift can break `fromTheme("appointment-new")` behavior and downstream assertions on available sizes and fallback naming.
- **Study notes:** Binary-only asset (897 bytes, PNG RGBA). No readable text chunk surfaced via `strings`; treat as opaque fixture and validate by decode/render if content checks are needed.

