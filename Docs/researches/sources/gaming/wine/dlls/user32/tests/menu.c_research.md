# Research: sources/gaming/wine/dlls/user32/tests/menu.c

Source group: `group-019558-552fd71a9185`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/user32/tests/menu.c`

**Purpose**
- Comprehensive Wine conformance test suite for `user32` menu behavior against native Windows.
- Validates API semantics, message sequencing, geometry/layout, state transitions, and many edge/error cases for menus, popup menus, and system menus.

**Important symbols and configuration**
- Window classes/procs:
- `menu_check_wnd_proc`: lightweight harness proc; marks menu-loop entry and exits via `WM_CANCELMODE`.
- `menu_ownerdraw_wnd_proc`: captures owner-draw lifecycle (`WM_MEASUREITEM`, `WM_DRAWITEM`, `WM_INITMENU*`, `WM_ENTERIDLE`, `WM_MENUSELECT`) and stores metrics/rects.
- `WndProc`: used for menu-input tests; checks `GetMenuBarInfo` consistency during menu events.
- `menu_track_again_wnd_proc`, `menu_cancelmode_wnd_proc`, `menu_fill_in_init`, `subpopuplocked_wnd_proc`: targeted behavior probes.
- Global test state:
- `bMenuVisible`, `popmenu`, `got_input`, `hMenus[]`, `MOD_*` metric/rect arrays, `gflag_*` message counters, `selectitem_wp/lp`.
- Test harness macros:
- `TMII_INSMI`, `TMII_GMII`, `TMII_MODM`, `TMII_SMII` build large combinatorial matrix for `Insert/Get/SetMenuItemInfo` + `ModifyMenu`.
- Compatibility markers:
- Heavy use of `todo_wine` and `broken(...)` for known Wine/native divergences and version-specific behavior.
- Conditional interactivity:
- `test_menualign()` gated by `winetest_interactive`.

**Dependencies**
- Win32 APIs from `winuser.h`/`wingdi.h`/`winbase.h`: menu creation/manipulation, tracking, input synthesis, GDI text/metrics, windowing.
- Wine test framework (`wine/test.h`): `ok`, `todo_wine`, `broken`, `trace`, `skip`.
- Resource-dependent test: `test_CheckMenuRadioItem()` loads menu resource `MAKEINTRESOURCEA(1)`; depends on test module resources.
- Uses stock/menu bitmaps and constants like `HBMMENU_*`, `OBM_MNARROW`, `SC_*`, `MNS_*`, `MFT_*`, `MFS_*`.

**Integration role**
- This file is a regression and compatibility contract for Wine’s `user32/menu.c` implementation.
- Exercises critical public APIs: `GetMenuBarInfo`, `GetMenuItemRect`, `Get/SetMenuItemInfo[A/W]`, `Insert/Append/ModifyMenu`, `TrackPopupMenu[Ex]`, `HiliteMenuItem`, `CheckMenuRadioItem`, `Get/SetMenuInfo`, `LoadMenuIndirect`, plus menu-loop message behavior.
- Covers both ANSI and Unicode paths and legacy-version quirks, helping prevent regressions across code refactors.

**Key risk areas revealed by tests**
- Reentrancy/state risks:
- Recursive `TrackPopupMenu` call must fail with `ERROR_POPUP_ALREADY_ACTIVE`.
- Menu object lifetime/locking semantics:
- Menus/submenus may remain operational after `DestroyMenu` due to internal locking by window/menu hierarchy.
- Flag/mask semantic traps:
- Subtle differences between `MIIM_TYPE` vs `MIIM_FTYPE`/`MIIM_STRING`/`MIIM_BITMAP`; invalid flag combos expected to fail.
- Magic vs non-magic bitmap handling:
- `HBMMENU_*` behaves differently from normal `HBITMAP`; `MIIM_TYPE` may surface `MF_BITMAP` unexpectedly.
- Event ordering sensitivity:
- `WM_INITMENU`, `WM_INITMENUPOPUP`, `WM_ENTERMENULOOP`, `WM_ENTERIDLE`, `WM_MENUSELECT`, `WM_CANCELMODE` interplay is timing-sensitive.
- Cross-version behavior drift:
- Frequent `broken(...)` indicates divergent last-error values and semantics on Win9x/NT-era systems.
- Interactive/manual validation:
- `test_menualign()` depends on user choice and is non-deterministic in automation.

**Study notes**
- Best entry points: `START_TEST(menu)` call order, then `test_menu_iteminfo()` (largest semantic matrix), `test_menu_trackpopupmenu()`, `test_menu_input()`, `test_AppendMenu()`.
- Treat macro-driven `test_menu_iteminfo()` as a spec table: each `TMII_*` block encodes one rule (allowed/forbidden flag combos, expected retrieval behavior).
- Use owner-draw tests (`test_menu_ownerdraw`, `test_menu_bmp_and_string`) to understand geometry, spacing, and callback bitmap behavior.
- Message-loop tests (`test_menu_cancelmode`, `test_menu_trackagain`, `test_emptypopup`) are valuable for diagnosing deadlocks and modal-loop regressions.
- `todo_wine` blocks are not “optional”: they document expected Windows behavior not yet matched by Wine.

