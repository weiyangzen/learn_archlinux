# Research: sources/gaming/wine/dlls/user32/tests/listbox.c

Source group: `group-019557-fe4ed7682685`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/user32/tests/listbox.c`

### Purpose
Comprehensive Wine conformance tests for Win32 `LISTBOX` behavior in `user32`, covering selection state, owner-draw semantics, geometry/scrolling, item data, directory APIs (`LB_DIR` / `DlgDirList` / `DlgDirSelectEx`), locale-sensitive search, and style edge cases. It validates Wine against native Windows quirks, including historical divergences.

### Important symbols and configuration
- Test fixtures/helpers:
  - `create_listbox()`, `create_parent()`, `listbox_query()`, `buttonpress()`, `keypress()`.
  - `struct listbox_stat`, `struct listbox_test` for expected state snapshots.
  - `strings[]` (includes >256-char string) and `BAD_EXTENSION`.
- Assertion infrastructure:
  - `ok`, `trace`, `todo_wine`, `broken`, `win_skip`, `winetest_push_context`.
- Message coverage highlights:
  - Selection and caret/anchor: `LB_SETCURSEL`, `LB_SETSEL`, `LB_SELITEMRANGE`, `LB_GET*INDEX`.
  - Owner-draw paths: `WM_MEASUREITEM`, `WM_DRAWITEM`, `LBS_OWNERDRAWFIXED/VARIABLE`.
  - Data/text paths: `LB_GETTEXT`, `LB_GETTEXTLEN`, `LB_SETITEMDATA`, `LB_GETITEMDATA`.
  - Storage/count: `LB_SETCOUNT`, `LB_INITSTORAGE`.
  - Layout/scroll: `LB_SETHORIZONTALEXTENT`, `LB_GETHORIZONTALEXTENT`, `LB_GETITEMHEIGHT`.
  - Search/locale: `LB_FINDSTRING`, `LB_FINDSTRINGEXACT`, `LB_SETLOCALE`.
- Key globals/window procs:
  - `got_selchange`, `got_drawitem`, `main_window_proc`, `listbox_subclass_proc`.
  - `pGetListBoxInfo` dynamic lookup for API availability compatibility.

### Dependencies
- Win32 headers/APIs: `winuser`, `wingdi`, `winnls`, file/dir APIs (`CreateFileA`, `SetCurrentDirectoryA`, etc.).
- Wine test harness: `wine/test.h`.
- Runtime behavior depends on window manager/message dispatch and filesystem state for directory tests.

### Integration role
- Acts as behavioral contract tests for Wine’s listbox implementation.
- Guards regressions in control message handling and compatibility-sensitive semantics used by applications/common dialogs.
- Encodes cross-version Windows differences (`broken(...)`, `todo_wine`) so Wine can track parity gaps over time.

### Risks and fragility points
- Environment-sensitive tests:
  - `test_listbox_LB_DIR()` and `test_listbox_dlgdir()` mutate CWD and assume certain temp-directory contents/structure.
  - Hardcoded `C:\` paths and wildcard behavior can vary by platform/version.
- Locale/codepage sensitivity in `test_LB_FINDSTRING()` and ANSI/Wide conversion checks.
- Timing/paint assumptions around redraw suppression and owner-draw message counts can be flaky on atypical GUI backends.
- Some expectations intentionally mark known Wine/native mismatches (`todo_wine`) and historical NT/9x variance (`broken`), which can hide regressions if not reviewed periodically.

### Study notes
- `LBS_NODATA` behavior is a major theme: restricted message set, invalid style combinations, and item-data/text semantics differ from string-backed listboxes.
- Selection model transitions (single vs `LBS_MULTIPLESEL`/`LBS_EXTENDEDSEL`) are tested even after runtime style mutation via `SetWindowLongA`.
- Owner-draw verification is deep: clip rect, item rect consistency, measure/draw notification correctness, and redraw gating via `WM_SETREDRAW`.
- Directory/list APIs are validated both at message level (`LB_DIR`) and dialog-helper level (`DlgDirListA`/`DlgDirSelectExA`), including formatting conventions like `[-x-]` and `[dir]`.

