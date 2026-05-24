# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/22x22/actions/address-book-new.png

Source group: `group-016134-ef7d7c98528d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/22x22/actions/address-book-new.png`

- **Purpose:** 22x22 RGBA PNG fixture for the `themeparent` icon theme; used to validate themed icon lookup for `"address-book-new"` in Qt `QIcon` tests.
- **Important symbols/configuration:**  
  - Icon ID is derived from path/name: `actions/address-book-new.png` -> `"address-book-new"`.  
  - Declared in resource list (`qicon/CMakeLists.txt`) and loaded via `:/icons/...`.  
  - Size bucket must match `[22x22/actions]` (`Size=22`, `Type=Fixed`) in `icons/themeparent/index.theme`.
- **Dependencies:** Qt image decoding for PNG, Qt resource system, freedesktop-style icon theme metadata (`index.theme`), and `QIcon::fromTheme` resolution logic.
- **Integration role:** Parent-theme asset consumed when `testtheme` (`Inherits=themeparent`) does not provide this icon; exercised by `tst_qicon.cpp::fromTheme()` (`QIcon::fromTheme("address-book-new")`, `hasThemeIcon`, `availableSizes` checks).
- **Risks:** Removing/renaming/mismatching this file or its directory size breaks inheritance/path-resolution assertions; malformed PNG breaks decode and yields null icons.
- **Study notes:** This file is a structural test fixture (lookup + size availability), not a pixel-golden comparison target.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/22x22/actions/appointment-new.png`

- **Purpose:** 22x22 RGBA PNG fixture for `"appointment-new"` in `themeparent`; contributes one discrete size candidate in themed icon selection tests.
- **Important symbols/configuration:**  
  - Path encodes icon key `"appointment-new"` under `22x22/actions`.  
  - Registered in `qicon/CMakeLists.txt` test resources.  
  - Corresponds to `index.theme` section `[22x22/actions]` (`Type=Fixed`).
- **Dependencies:** Same stack as above: PNG loader, resource packaging, icon-theme parser, and `QIcon` size selection/scaling behavior.
- **Integration role:** Combined with 16x16 and 32x32 variants to support `availableSizes()` and size-choice assertions in `tst_qicon.cpp::fromTheme()` (expects 16/22/32 present; `pixmap(22)` exact and larger requests capped/scaled appropriately).
- **Risks:** Inconsistent size set across `appointment-new` variants can invalidate `availableSizes`/pixmap-size expectations; path or theme-entry drift causes false negatives in theme tests.
- **Study notes:** This fixture is part of a multi-size matrix used to test icon engine resolution behavior, not standalone visual correctness.

