# Research: sources/gaming/wine/dlls/user32/tests/msg.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/user32/tests/msg.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/msg.c/chunk-18192ad3759b-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/msg.c/chunk-18192ad3759b-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/msg.c/chunk-18192ad3759b-00003-of-00004_research.md` |
| 4 | 786432-893182 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/msg.c/chunk-18192ad3759b-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-18192ad3759b-00001-of-00004`

## `sources/gaming/wine/dlls/user32/tests/msg.c` (chunk 1/4) Research Notes

**Purpose**
- Implements a large Wine user32 conformance test harness for Win32 message ordering/content.
- Encodes expected message sequences for many window lifecycle/actions (`CreateWindow`, `ShowWindow`, `SetWindowPos`, minimize/maximize/restore, MDI, dialogs, menus, scrollbars, focus/activation, hooks/events).
- Verifies Wine behavior against Windows-like message semantics, including historical/version-specific differences.

**Important symbols and configuration**
- `msg_flags_t`: metadata for each expected message (`sent`, `posted`, `parent`, `wparam`, `lparam`, `defwinproc`, `optional`, `hook`, `winevent_hook`, `kbd_hook`, `msg_todo`, `wine_only`).
- `struct message` + `struct recvd_message`: expected vs logged message representation.
- Massive `static const struct message ...[]` tables: canonical expected sequences by scenario.
- Global logging/state: `sequence`, `sequence_cnt`, `sequence_size`, `sequence_cs`, hook handles (`hEvent_hook`, `hKBD_hook`, `hCBT_hook`), focus/foreground globals.
- Dynamic API lookup in `init_procs()` for optional user32/kernel32 entry points (`SetWinEventHook`, `SetCoalescableTimer`, etc.).
- Undocumented constants and messages included (`SWP_NOCLIENTSIZE`, `SWP_STATECHANGED`, raw `0x0090/0x0093/...`).

**Core mechanisms**
- `add_message_()` logs and normalizes messages for comparison:
- Special parsing for `WM_WINDOWPOSCHANGING/CHANGED`, `WM_NCCALCSIZE`, `WM_DRAWITEM`, `WM_MEASUREITEM`, `WM_COMPAREITEM`.
- Hashes item data (`hash_Ly`, `hash_Ly_W`) instead of storing raw strings.
- `ok_sequence_()` is the central comparator:
- Handles optional/todo/wine-only expectations.
- Supports message skipping logic (`can_skip_message`) for unavailable hooks/platform differences.
- Emits mismatch diagnostics via `dump_sequence()`.
- Event stabilization helpers: `flush_events()`, `flush_sequence()`, foreground-window helper thread.

**Dependencies**
- Win32 headers: `winuser.h`, `commctrl.h`, `imm.h`, etc.
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, context helpers, `winetest_platform`).
- Relies on runtime system behavior (message queue, hooks, activation/focus rules, MDI internals).

**Integration role**
- This file is a high-value regression detector in Wine’s `user32` test suite.
- The sequence tables define behavior contracts for user32/window-manager logic and are reused by multiple test routines (`test_mdi_messages`, `test_showwindow`, `test_scroll_messages`, `test_sys_menu`, etc.).

**Risks and fragility points**
- Highly timing/environment sensitive (foreground/focus transitions, async hooks, queue flushing).
- Cross-version Windows differences are extensive; tests depend on `optional`, `msg_todo`, `wine_only` to stay stable.
- Use of undocumented messages/flags increases maintenance burden and ambiguity.
- Global mutable state + threaded helper paths can make failures hard to localize.
- Partial chunk ends mid-`test_messages()`, so later setup/teardown and additional coverage are not visible here.

**Study notes**
- Read this file as two layers: `expected sequence catalogs` + `generic sequence validator`.
- Pay attention to how `wParam/lParam` are normalized rather than compared raw.
- MDI scenarios (`WM_MDIACTIVATE`, maximize/restore, client/frame/child focus choreography) are the densest logic and likely frequent regression hotspots.
- `msg_todo`/`wine_only` are deliberate compatibility annotations, not accidental looseness.

### Chunk 2: `chunk-18192ad3759b-00002-of-00004`

## `sources/gaming/wine/dlls/user32/tests/msg.c` (chunk `18192ad3759b-00002-of-00004`)

### Purpose
This chunk is a large regression suite for `user32` message behavior, focused on exact message ordering and side effects across window types, controls, painting, input, hooks, threading, and ANSI/Unicode conversion paths.

### Important symbols and configuration
- Core test pattern:
  - `static const struct message ...[]` expected sequences.
  - `ok_sequence(...)`, `flush_sequence()`, `flush_events()` to compare actual vs expected logs.
- High-impact test functions:
  - Window positioning/visibility: `test_setwindowpos()`, `invisible_parent_tests()`.
  - Controls: `test_button_messages()`, `test_button_bm_get_set_image()`, `test_autoradio_BM_CLICK()`, `test_autoradio_kbd_move()`, `test_static_messages()`, `test_combobox_messages()`.
  - Painting/regions: `test_paint_messages()`, `test_swp_paint_regions()`, `test_swp_paint_region_on_show()`, `test_swp_paint_region_on_extend_zerosize()`, `test_hvredraw()`.
  - Cross-thread/desktop/context: `test_interthread_messages()`, `run_in_temp_desktop_*()`.
  - Input/accelerators: `test_accelerators()`, `pump_msg_loop()`.
  - Message conversion: `test_message_conversion()`.
  - Timers: `test_timers*()`.
  - WinEvents/hooks: `test_winevents()`.
- Hook/subclass infrastructure:
  - `button_hook_proc`, `static_hook_proc`, `combobox_*_subclass_proc`, `cbt_hook_proc`, `win_event_proc`.
- Behavior toggles/markers:
  - `winetest_debug`, `winetest_interactive`, `ignore_mouse_messages`, `log_all_parent_messages`.
  - Compatibility markers: `optional`, `todo_wine`, `wine_only`, `broken(...)`.

### Dependencies
- Heavy Win32 API surface:
  - `CreateWindowEx*`, `ShowWindow`, `SetWindowPos`, `RedrawWindow`, `GetUpdateRgn`, `PeekMessage/DispatchMessage`, hooks/events APIs, desktop APIs, activation context APIs, timer APIs.
- Uses Wine test harness conventions/macros:
  - `ok`, `ok_`, `trace`, `win_skip`, `winetest_push_context`, `register_class`, sequence logging helpers.
- Requires registered helper classes (`TestWindowClass`, `TestParentClass`, `SimpleWindowClass`, etc.) and hook setup.

### Integration role
- Acts as an executable conformance oracle for Wine `user32` behavior against Windows.
- Captures subtle contracts: message ordering, repaint region math, focus/capture semantics, control-specific notifications, and cross-thread restrictions.
- The sequence tables are effectively specification data used by CI/regression runs.

### Risks and fragility
- Highly timing/state sensitive:
  - Focus, active window, cursor position, input desktop, keyboard layout, and queued messages can alter outcomes.
- Version/environment divergence:
  - Many paths differ by Windows version (Win7/Win8+/XP/Win9x notes) and are only partially normalized with `optional`/`broken`.
- Global hooks and synthetic input (`keybd_event`, `mouse_event`) can be flaky on headless/managed environments.
- Paint/update-region tests depend on compositor/style combinations (`WS_CLIPCHILDREN`, `WS_EX_COMPOSITED`, `CS_PARENTDC`) and are easy to regress.

### Study notes
- This chunk starts and ends mid-file; interpret as partial context.
- Best reading order:
  1. Sequence-table conventions (`struct message` flags).
  2. Logging/subclass procs.
  3. Targeted suites (buttons/combobox/paint/accelerators).
  4. Cross-thread/desktop and hooks (most complex, environment-sensitive).
- For behavior changes, update both implementation and expected sequences; this file is primarily oracle-driven.

### Chunk 3: `chunk-18192ad3759b-00003-of-00004`

## `sources/gaming/wine/dlls/user32/tests/msg.c` (CHUNK `chunk-18192ad3759b-00003-of-00004`)

### Purpose
This chunk is a large middle section of Wine’s `user32` message-behavior conformance tests. It verifies Windows-compatible behavior for hooks, message queue semantics, focus/activation, dialog/menu/control message ordering, IME/DBCS translation, and accessibility/event notifications.

### Important symbols / configuration
- Core test entry points in this chunk include:
  - `test_set_hook()`, `test_recursive_hook()`, `test_recursive_messages()`
  - `test_scrollwindowex()`, `test_DestroyWindow()`, `test_DispatchMessage()`
  - `test_SendMessageTimeout()`, `test_PeekMessage()`, `test_PeekMessage2()`, `test_PeekMessage3()`
  - `test_quit_message()`, `test_notify_message()`, `test_TrackMouseEvent()`
  - `test_SetWindowRgn()`, `test_ShowWindow()`, `test_SetActiveWindow()`, `test_SetForegroundWindow()`
  - `test_edit_messages()`, `test_dialog_messages()`, `test_EndDialog()`
  - `test_listbox_messages()`, `test_menu_messages()`, `test_defwinproc()`, `test_dbcs_wm_char()`, `test_unicode_wm_char()`, `test_clipboard_viewers()`
- Sequence-driven validation:
  - Many `static const struct message ...[]` tables (e.g. `WmShow...`, `wm_lb_*`, `wm_popup_menu_*`) encode exact expected message/hook/winevent order.
  - `ok_sequence(...)`, `flush_sequence()`, `flush_events()` are the core assertion/logging flow.
- Dynamic API pointers and optional paths:
  - `pSetWinEventHook`, `pUnhookWinEvent`, `pTrackMouseEvent`, `pNotifyWinEvent`, `pGetCPInfoExA` gate optional test branches.
- Compatibility markers:
  - Heavy use of `todo_wine`, `broken(...)`, `win_skip(...)`, and platform comments (Win9x/NT4/XP/Win7/Win10 behavior differences).

### Dependencies
- Win32 subsystems: window/message loop, hooks (`SetWindowsHookEx*`), CBT/keyboard/mouse hooks, IME (`Imm*`), SendInput/mouse/key injection, dialog manager, menu manager, clipboard APIs, accessibility `NotifyWinEvent`, TrackMouseEvent, ShowWindow/WindowPos.
- Winetest harness primitives (`ok`, `trace`, `skip`, `win_skip`, context push/pop).
- Threading and synchronization: `CreateThread`, events, `WaitForSingleObject`, cross-thread message posting.
- Resource-based helper DLL extraction (`get_test_dll_path()` writes `testdll.dll` from embedded resource).

### Integration role
- This chunk is central to Wine’s behavioral contract tests for `user32`: it encodes expected Windows message/event ordering at high granularity.
- It acts as regression protection for difficult edge cases: recursive hooks, synthetic input, queue status flags, WM_QUIT edge handling, focus/caret/IME interactions, and control-specific semantics (edit/listbox/menu/dialog).

### Risks / fragility points
- Timing and async sensitivity:
  - Uses sleeps/timeouts, input synthesis, and message pumping; prone to flakiness on slow/virtualized/headless environments.
- Environment dependence:
  - Keyboard layout/codepage/IME state, desktop/window manager behavior (notes reference X11 focus-follow modes), accessibility/event timing.
- Cross-version divergence:
  - Many optional/conditional expectations; exact order can vary by Windows version.
- Shared mutable globals:
  - Flags/counters (`hook_depth`, `max_hook_depth`, `skip_WH_*`, logging toggles) increase coupling between subtests if cleanup/order is imperfect.

### Study notes
- Best way to understand this file section is by test family:
  1. Hook semantics and recursion (`test_set_hook`, recursive hook tests).
  2. Queue/message retrieval semantics (`PeekMessage*`, `GetMessage`, `GetQueueStatus`, `WM_QUIT`).
  3. UI object behavior/state transitions (`ShowWindow`, `SetActiveWindow`, `SetWindowRgn`, `DestroyWindow`, `DefWindowProc`).
  4. Control-specific protocols (edit/listbox with IME/caret/focus/owner-draw).
  5. Menu/dialog lifecycle and accessibility events.
  6. Encoding edge cases (`DBCS`/Unicode `WM_CHAR`) and clipboard viewer chain behavior.
- This chunk ends at the start of `test_PostMessage()`, so full `PostMessage` coverage is split into the next chunk.

### Chunk 4: `chunk-18192ad3759b-00004-of-00004`

## CHUNK Notes: `sources/gaming/wine/dlls/user32/tests/msg.c` (chunk `18192ad3759b-00004-of-00004`)

**Purpose**
- This chunk is a dense conformance block for `user32` message/input/window semantics, validating Wine behavior against Windows across edge cases.
- It focuses on message routing, broadcast rules, focus/activation transitions, hotkeys/key flags, layered windows, popup menus, cross-thread send behavior, and `DefWindowProc(WM_PRINT)` behavior.

**Important symbols / configuration**
- Test entry points in this chunk include: `test_broadcast`, `test_WaitForInputIdle`, `test_SetParent`, `test_keyflags`, `test_hotkey`, `test_SetFocus`, `test_layered_window`, `test_TrackPopupMenu`, `test_SendMessage_other_thread`, `test_InSendMessage`, `test_restore_messages`, `test_invalid_window`, `test_button_style`, `test_create_name`, `test_hook_cleanup`, `test_WM_COPYDATA`, `test_defwinproc_wm_print`.
- Message-sequence specs (`static const struct message ...[]`) are the core oracle for expected ordering/flags; examples: `WmSetParentSeq_*`, `WmHotkey*`, `WmSetFocus_*`, `WmRestoreMinimizedSeq`.
- Compatibility markers are explicit via `todo_wine` and `broken(...)`, documenting known divergence across Windows versions/Wine.
- `wait_idle_expect[]` drives parameterized `WaitForInputIdle` outcomes for many child-process states.
- Global hook/state helpers used heavily: CBT hook, WinEvent hook, low-level keyboard hook, queue/event synchronization, and sequence capture utilities.

**Dependencies**
- Heavy Win32 dependency: window/message APIs, hooks, input injection (`keybd_event`, `SendInput`), process/thread APIs, sync primitives, GDI (`WM_PRINT` checks), menu APIs, layered-window API (`UpdateLayeredWindow` via function pointer).
- Depends on Wine test harness primitives/macros (`ok`, `skip`, `win_skip`, `trace`, `flush_events`, `flush_sequence`, `ok_sequence`, etc.) and previously defined helper procs/classes in the same file.

**Integration role**
- This chunk is the tail section of `msg.c` and includes both many concrete tests and the `START_TEST(msg)` orchestrator.
- `START_TEST(msg)` registers hooks/classes, handles child-process modes (`do_wait_idle_child`, `test_WM_COPYDATA_child`), runs the full suite in intentional order, then unhooks/cleans up.
- Ordering is meaningful: some tests intentionally run late due to focus/foreground side effects (notably `test_SetForegroundWindow`).

**Risks / fragility**
- Timing-sensitive behavior (`Sleep`, `WaitForSingleObject`, queue polling) can be flaky under load/CI variance.
- Environment-coupled checks (taskbar window existence, foreground activation permissions, desktop behavior) may vary by OS/session policy.
- Global-state side effects from hooks, hotkeys, injected keys, capture/focus can leak if cleanup fails.
- Large `WM_COPYDATA` test allocates ~64MB and may stress constrained environments.
- Cross-version expectations are non-uniform; many assertions allow alternate outcomes via `broken(...)`.

**Study notes**
- Read this chunk by subsystem: broadcast/posting, idle-wait/process sync, focus/activation, keyboard/hotkey, layered windows, menus, cross-thread send, print/copydata.
- Sequence arrays are the key artifact: they encode not just message presence but ordering, optionality, hook source, and parameter expectations.
- `SetParent`/`SetFocus` tests are especially useful for parent-child visibility/focus invariants and cross-thread restrictions.
- `test_InSendMessage` is a compact reference for `InSendMessageEx` flag semantics (`ISMEX_SEND`, `NOTIFY`, `CALLBACK`, `NOSEND`, `REPLIED`).
- `test_defwinproc_wm_print` verifies subtle `PRF_*` interactions (notably `PRF_CHILDREN` requiring `PRF_CLIENT` to effectively draw children).
