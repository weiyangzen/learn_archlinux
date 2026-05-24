# Research: sources/gaming/wine/dlls/comctl32/tests/treeview.c

Source group: `group-018538-513909f6298a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32/tests/treeview.c`
- Purpose: Large behavioral conformance suite for `WC_TREEVIEW` in Wine `comctl32`, validating message flow, notifications, style-dependent behavior, painting, editing, sorting, selection, expand/collapse, checkbox/state image behavior, and regressions.
- Important symbols/config:
  - Dynamic API pointers: `pInitCommonControlsEx`, `pImageList_*`, `pGetWindowTheme`, `pIsThemeBackgroundPartiallyTransparent`.
  - Message-capture infra: `sequences`, `item_sequence`, `TreeviewWndProc`, `parent_wnd_proc`, many expected `struct message` arrays.
  - Global behavior toggles used by notification handlers: `g_disp_A_to_W`, `g_disp_set_stateimage`, `g_get_from_expand`, `g_reject_tvn_itemexpanding`, `g_click_delete_test`, etc.
  - v6 toggle path: `load_v6_module()`/`unload_v6_module()` and `g_v6`.
- Dependencies: Win32 (`winuser`, `commctrl`, `uxtheme`, `vsstyle`), Wine test framework (`wine/test.h`), message utilities (`msg.h`), activation-context helper (`v6util.h`).
- Integration role: Acts as a regression/specification anchor for treeview semantics across classic and v6 common controls; many checks encode observed Windows quirks used to keep Wine-compatible behavior stable.
- Risks:
  - High brittleness to OS/theme/version differences (many `optional`, `todo_wine`, `broken`, and ordering caveats).
  - Timing/event-loop sensitivity (`flush_events`, posted input, focus/mouse tests).
  - Tests inspect internal `HTREEITEM` memory layout (`_ITEM_DATA*` casts), which is implementation-sensitive and version-fragile.
- Study notes: Start with helper plumbing (`create_treeview_control`, `fill_tree`, parent notification switch), then track grouped scenarios (`test_expandnotify`, `test_itemedit`, `test_TVS_CHECKBOXES`, `test_TVM_SORTCHILDREN`) and compare non-v6 vs v6 invocation lists in `START_TEST`.

### `sources/gaming/wine/dlls/comctl32/tests/updown.c`
- Purpose: Conformance/regression tests for `UPDOWN_CLASS` spin control behavior, including range/position APIs, buddy interaction, base/radix handling, unicode mode, notifications, subclassing, dimensions, and acceleration.
- Important symbols/config:
  - Dynamic imports: `pCreateUpDownControl`, `pSetWindowSubclass`.
  - Test harness windows: `parent_wnd`, `g_edit`, subclass procs for edit/updown to capture message traces.
  - WinEvent hook path (`msg_winevent_proc`) records `EVENT_OBJECT_VALUECHANGE` during position changes.
  - Coverage includes both 16-bit-style messages (`UDM_SETPOS/GETPOS`) and 32-bit (`UDM_SETPOS32/GETPOS32`, `UDM_SETRANGE32/GETRANGE32`), plus styles `UDS_SETBUDDYINT`, `UDS_ARROWKEYS`, `UDS_HORZ`.
- Dependencies: Win32 common controls/messages, Wine test infra, `msg.h` sequence utilities, and `v6util.h` for comctl32 v6 activation.
- Integration role: Defines expected updown behavior and parent/buddy side effects so Wine’s implementation and event semantics remain compatible with native Windows.
- Risks:
  - Message-sequence sensitivity and optional notifications can vary by platform/version.
  - Style toggles after creation have non-obvious semantics (e.g., subclassing or buddy-int behavior), easy to regress.
  - Accessibility/event-hook behavior depends on hook availability and thread/event timing.
- Study notes: Read in this order: creation helpers, `test_updown_pos`/`test_updown_pos32`, buddy/style tests (`test_updown_buddy`, `test_UDS_SETBUDDY`, `test_UDS_SETBUDDYINT`), then notification/event tests.

### `sources/gaming/wine/dlls/comctl32/tests/v6util.h`
- Purpose: Shared helper to force-load comctl32 v6 via an activation context manifest and to tear it down cleanly after tests.
- Important symbols/config:
  - `ARCH` macro maps target architecture to manifest `processorArchitecture`.
  - Embedded manifest string requests `microsoft.windows.common-controls` version `6.0.0.0`.
  - `load_v6_module()` writes `cc6.manifest`, creates/activates actctx, verifies DLL redirection for `comctl32.dll`, reloads module.
  - `unload_v6_module()` deactivates context, releases it, removes manifest file.
- Dependencies: Activation context APIs (`CreateActCtxA`, `ActivateActCtx`, `FindActCtxSectionStringA`), file I/O APIs, and Wine test logging/macros (`ok`, `skip`, `trace`).
- Integration role: Enables the same test binaries (`treeview.c`, `updown.c`, others) to run once against default controls and once against v6 themed/common-controls behavior.
- Risks:
  - Relies on filesystem write/delete of `cc6.manifest` in working directory.
  - Activation-context failures skip v6 coverage silently for affected runs.
  - Architecture string must match process architecture for redirection to work.
- Study notes: This header is foundational for any `comctl32` test that performs dual-path (pre-v6/v6) validation; check its success path before interpreting missing v6 assertions.

