# Research: sources/gaming/wine/dlls/user32/tests/dialog.c

Source group: `group-019555-a99d29e581b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/tests/dialog.c`

- **Purpose**: Large conformance suite for `user32` dialog behavior in Wine, covering focus navigation, default-button semantics, dialog creation/destruction edge cases, A/W thunking, message-box style flags, and capture/focus lifecycle behavior.
- **Important symbols/configuration**:
  - `hierarchy[]` + `CreateWindows()` define a synthetic control tree with many `WS_*` / `WS_EX_*` combinations (`WS_GROUP`, `WS_TABSTOP`, `WS_DISABLED`, `WS_EX_CONTROLPARENT`, `DS_CONTROL`) to stress `GetNextDlgTabItem` / `GetNextDlgGroupItem`.
  - `test_GetNextDlgItem()` uses table-driven `test_record` cases (including `todo_wine` and historical crash exclusions).
  - Dialog/message plumbing helpers: `FormTabMsg`, `FormEnterMsg`, `pump_messages`.
  - Core behavior tests: `test_IsDialogMessage`, `test_WM_NEXTDLGCTL`, `test_focus`, `test_GetDlgItem`, `test_DialogBoxParam`, `test_SaveRestoreFocus`, `test_MessageBox`, `test_capture_release`, `test_create_controls`.
  - A/W conversion stress: `test_aw_conversion_*` functions validate `DefDlgProcA/W`, `SendMessageA/W`, `SetWindowLongPtrA/W(DWLP_DLGPROC/GWLP_WNDPROC)` interactions.
  - Optional path: `pNtUserModifyUserStartupInfoFlags` from `win32u.dll` gates startup-info/message-box side-effect tests.
- **Dependencies**:
  - Win32 APIs from `winuser.h`/`winbase.h`/`wingdi.h`/`winnls.h`.
  - Wine test framework (`ok`, `todo_wine`, `win_skip`, `winetest_push_context`).
  - Dialog resources by name (`RADIO_TEST_DIALOG`, `FOCUS_TEST_DIALOG*`, `TEST_EMPTY_DIALOG`, etc.), so resource scripts are required.
- **Integration role**:
  - Acts as a regression net for Wine `user32` dialog manager internals: focus traversal, default ID routing, Enter/Tab handling, dialog proc thunking, and message-box window style semantics.
  - Encodes Windows-version-specific behavior with `broken()`/`todo_wine` to keep progress measurable without masking known deltas.
- **Risks / fragile areas**:
  - High sensitivity to platform/version differences (Win95 notes, Win10-era behavior, locale/codepage branches).
  - Heavy async/message-order dependence (`PostMessage`, timers, hooks), which can be timing-sensitive.
  - Resource/template coupling means failures may come from resource drift, not only code regressions.
  - Hook-based message-box tests and startup-info tests can be brittle in unusual desktop/session setups.
- **Study notes**:
  - Read this file as behavior specification for Wine dialog policy, not just unit tests.
  - The `hierarchy[]` dataset is the key model for understanding group/tab recursion and skip rules.
  - A/W conversion tests are especially useful when touching thunk layers or `DWLP_DLGPROC` storage logic.

## `sources/gaming/wine/dlls/user32/tests/edit.c`

- **Purpose**: Comprehensive conformance suite for classic `EDIT` control behavior (single/multiline), including keyboard/dialog interaction, text limits, notifications, geometry/margins, clipboard/paste, password mode, undo, DBCS input, and legacy handle APIs.
- **Important symbols/configuration**:
  - Window factories: `create_editcontrol`, `create_editcontrolW`, `create_child_editcontrol`.
  - Notification tracking: `struct edit_notify notifications`, `zero_notify()`, `test_notify` macro.
  - Dialog-proc matrices (`edit_dialog_proc`, `multi_edit_dialog_proc`, `edit_singleline_dialog_proc`, `edit_wantreturn_dialog_proc`) test `WM_KEYDOWN` vs `WM_CHAR` and focus/IDOK routing.
  - Core behavior tests:
    - `test_edit_control_1/2/3/5/6` for style-driven `WM_GETDLGCODE`, `WM_SETTEXT` atomicity, truncation and post-destroy semantics.
    - `test_char_from_pos`, `test_text_position*`, `test_format_rect` for coordinate/layout correctness.
    - `test_margins*` for `EM_SETMARGINS`/`EC_USEFONTINFO` including CJK/font-dependent expectations.
    - `test_espassword`, `test_PASSWORDCHAR`, `test_undo`, `test_enter`, `test_tab`, `test_dialogmode`.
    - `test_EM_GETHANDLE` for multiline local-memory ownership semantics.
    - `test_contextmenu`, `test_paste`, `test_EM_GETLINE`, `test_wordbreak_proc`, `test_dbcs_WM_CHAR`.
- **Dependencies**:
  - Win32 + Common Controls headers (`windows.h`, `commctrl.h`), GDI/font APIs, clipboard APIs, menu APIs.
  - Wine test framework and platform checks (`winetest_platform`, `todo_wine`, `skip`).
  - Several dialog resources (`EDIT_DIALOG`, `EDIT_READONLY_DIALOG`, `MULTI_EDIT_DIALOG`, etc.).
- **Integration role**:
  - Guards Wine `user32` edit-control parity, especially where behavior depends on style flags and dialog-manager interaction.
  - Captures subtle API contracts apps rely on (notification counts/order, margin computation thresholds, EM_GETHANDLE lifecycle, DBCS/AW behavior).
- **Risks / fragile areas**:
  - Locale/font/codepage dependent branches (CJK charset/font availability) can vary by environment.
  - Clipboard operations are flaky on some Windows versions (`check_paste()` retry logic reflects this).
  - Some assertions intentionally tolerate Windows version deltas (`todo_wine`, conditional expectations).
  - Subclass/hook/message-loop tests can fail nondeterministically if external window state interferes.
- **Study notes**:
  - Prioritize `test_edit_control_3`, `test_dialogmode`, `test_margins*`, and `test_EM_GETHANDLE` when modifying edit internals.
  - The file mixes strict behavior and compatibility allowances; keep both when interpreting failures.
  - For regressions, first classify by style axis (`single vs multiline`, `ES_WANTRETURN`, scroll/margins) and encoding axis (`A/W`, DBCS/CJK).

