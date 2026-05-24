# Research: sources/gaming/wine/dlls/comctl32/tests/header.c

Source group: `group-018533-80df3f40436b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/comctl32/tests/edit.c`

- **Purpose**: Large Wine conformance suite for Win32 `EDIT` control behavior (single-line, multiline, dialogs, IME, clipboard, margins, geometry, notifications, message order, and legacy bug regressions).
- **Important symbols/configuration**: `START_TEST(edit)` orchestrates all `test_*` cases; `create_editcontrol*()` and `create_child_editcontrol()` build fixtures; `get_edit_style()`, `set_client_height()`, `check_pos`/`compute_height()` validate geometry; `notifications` + `test_notify` track `EN_*`; win-event plumbing via `msg_winevent_proc`, `init_winevent_hook`, message sequence tables, and subclass procs (`edit_subclass_proc`, `edit_ime_subclass_proc`) verifies exact message ordering.
- **Dependencies**: Win32 (`windows.h`, `commctrl.h`), IME APIs (`imm.h`), Wine test infra (`wine/test.h`), message-sequence helpers (`msg.h`), v6 activation helpers (`v6util.h`), clipboard APIs, font/GDI metrics APIs, dialog resources referenced by name (`EDIT_DIALOG`, `MULTI_EDIT_DIALOG`, etc.).
- **Integration role**: Acts as a behavioral contract for Wine’s `comctl32` edit implementation across many compatibility surfaces (text limits, focus routing, keyboard semantics, EM_* APIs, context menus, cue banners, IME flows). Many tests codify native quirks (including version splits and known todos).
- **Risks/fragility**: High flake potential from timing/event loops (`flush_events`, paste retries), platform variance (Win8/Win10 behavior branches, Korean IME branch, `todo_wine`), font availability-dependent assertions, and clipboard contention (`open_clipboard` retry path). Interactive/non-interactive mode changes message expectations.
- **Study notes**: Best read by feature clusters: style+DLGCODE (`test_edit_control_1`), text/notify semantics (`test_edit_control_3`), margins/font logic (`test_margins*`), geometry model detection (`determine_height_model`/`test_text_position`), dialog key handling (`*_dialog_proc` + dialog tests), IME pipeline (`test_ime` + sequence tables). The file is also a catalog of historical regressions (bugs 11841/12319 and others).

## FILE: `sources/gaming/wine/dlls/comctl32/tests/header.c`

- **Purpose**: Wine conformance suite for `HEADER` control APIs and behaviors: item CRUD, order arrays, layout/hittest/divider APIs, notifications, custom draw, style flags (`HDF_FIXEDWIDTH`, `HDS_NOSIZING`), filter/image/unicode/bitmap-margin messages, and message sequencing.
- **Important symbols/configuration**: `START_TEST(header)` drives phases; globals `hHeaderParentWnd`, `hWndHeader`, expected-notify arrays, and custom draw state (`g_CustomDrawProc`, `g_customheight`); helpers `create_header_control()`, `create_custom_header_control()`, `addItem/setItem/getItem/delItem`; message sequence fixtures (`*_seq`) validated through `msg.h`; notify validator path through `HeaderTestWndProc` + `compare_items`.
- **Dependencies**: Win32 + common controls (`windows.h`, `commctrl.h`), Wine test infra (`wine/test.h`), v6 activation (`v6util.h`), message sequence harness (`msg.h`), runtime-resolved `ImageList_Create/Destroy` from `comctl32.dll`.
- **Integration role**: Ensures Wine header control matches native semantics for notification payloads, index/order rules, drawing contracts (`NM_CUSTOMDRAW`, `WM_DRAWITEM`), and newer common-control message support; includes both baseline and comctl32 v6-specific checks.
- **Risks/fragility**: Behavior diverges by comctl version (`5.80+` checks with `win_skip`), interactive mode changes expected message streams, some tests intentionally mark known discrepancies (`todo_wine`), and order-array edge cases are permissive/quirk-sensitive. Height assumptions rely on system font metrics and DPI.
- **Study notes**: Read in this order: core CRUD (`test_header_control`), ordering semantics (`test_header_order`, `test_hdm_orderarray`), message-sequence API checks (`test_hdm_*` family), then draw/style behavior (`test_customdraw`, `test_hdf_fixedwidth`, `test_hds_nosizing`). The file doubles as both API correctness tests and low-level message-contract tests.

