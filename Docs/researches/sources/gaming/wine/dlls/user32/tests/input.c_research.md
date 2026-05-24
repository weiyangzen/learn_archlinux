# Research: sources/gaming/wine/dlls/user32/tests/input.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/user32/tests/input.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/input.c/chunk-13bf0da5babf-00001-of-00002_research.md` |
| 2 | 262144-268884 | `Docs/researches/chunks/sources/gaming/wine/dlls/user32/tests/input.c/chunk-13bf0da5babf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-13bf0da5babf-00001-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/user32/tests/input.c` (bytes `0-262144`)

### Purpose
This chunk is a large Wine conformance test suite for `user32` input behavior. It validates how low-level input events map to Win32 messages and state across keyboard, mouse, raw input, pointer APIs, focus/desktop/thread boundaries, and layout handling.

### Important Symbols / Configuration
- **Sequence/assert harness**
  - `enum user_function`, `struct user_call`, `current_sequence[]`, `ok_call_()`, `ok_seq_()`
  - Captures observed events and compares against expected ordered traces.
  - Supports compatibility markers: `todo`, `todo_value`, `broken`.
- **Event capture helpers**
  - `append_message()`, `append_ll_hook_kbd()`, `append_ll_hook_ms()`, `append_rawinput_message()`
  - Filtering via `p_accept_message`.
- **Dynamic API loading**
  - `init_function_pointers()` loads optional APIs (`GetPointerInfo*`, `EnableMouseInPointer`, `GetRawInputDeviceInfo*`, `LoadKeyboardLayoutEx`, etc.).
  - Tracks `is_wow64` and branches behavior accordingly.
- **Process/desktop isolation**
  - `run_in_process_()`, `run_in_desktop_()` to exercise cross-process and cross-desktop semantics.
- **Major test groups in this chunk**
  - `test_SendInput_keyboard_messages()`
  - `test_SendInput_raw_key_messages()`
  - `test_GetRawInputDeviceList()`, `test_GetRawInputBuffer()`, `test_RegisterRawInputDevices()`
  - `test_rawinput()` (multi-thread/process/desktop matrix)
  - `test_GetPointerInfo()`, `test_EnableMouseInPointer()`
  - `test_ClipCursor*()`, `test_SetCursorPos()`
  - `test_keyboard_layout_name()`, `test_ActivateKeyboardLayout()`, `test_LoadKeyboardLayoutEx()`
  - `test_GetKeyState()`, `test_ToUnicode()`, `test_ToAscii()`, `test_OemKeyScan()`, `test_attach_input()`

### Dependencies
- Win32 headers/APIs (`winuser`, `winreg`, `imm`, `kbd`, raw input, hooks, desktop/window-station APIs).
- HID API (`ddk/hidsdi.h`) for preparsed-data validation.
- Wine test framework (`wine/test.h`) for `ok`, `todo_wine`, `broken`, context stacking.

### Integration Role
- This is not app logic; it is a **behavioral contract** for Wine’s `user32`.
- It anchors compatibility against Windows quirks, including:
  - `WM_KEY*` vs `WM_SYSKEY*`
  - `SendInput` vs hook/rawinput observations
  - message queue timing/focus side effects
  - architecture differences (32/64/WoW64)
  - layout/AltGr and locale-specific paths.

### Risks / Fragility
- Highly timing- and focus-sensitive (`PeekMessage`, `WaitFor...`, foreground assumptions).
- Global mutable test state (`current_sequence`, filters, hooks) can leak if cleanup fails.
- Environment-dependent branches (keyboard layout, Korean special case, AltGr presence, privileges for window station/desktop ops).
- Uses many `todo_wine`/`broken` expectations; passing/failing differs by OS version and runtime backend.
- Cross-process synchronization uses named events; potential interference if reused externally.

### Study Notes
- Read this file as a **test DSL**: expected `user_call` arrays + `check_send_input_*` runners.
- For debugging regressions, first locate which capture channel failed: window msg, LL hook, or raw input.
- The chunk ends mid-function (`test_system_messages_with_rawinput_nolegacy`), so remaining assertions/cleanup are in the next chunk.

### Chunk 2: `chunk-13bf0da5babf-00002-of-00002`

### `sources/gaming/wine/dlls/user32/tests/input.c` (chunk `13bf0da5babf`, tail section)

**Purpose (from this chunk)**
- Final portion of Wine `user32` input tests that validates edge-case behavior for:
  - Raw input vs legacy mouse messages (`WM_MOUSEMOVE`) timing/order.
  - Focus/active/foreground transitions via `SetFocus`.
  - Availability/return semantics of less-common APIs (`ScheduleDispatchNotification`, `DelegateInput`).
- Ends with `START_TEST(input)` orchestration and subprocess/desktop routing for many test groups.

**Important symbols and configuration**
- Raw input toggles:
  - `RegisterRawInputDevices()` with `RIDEV_NOLEGACY` and `RIDEV_REMOVE`.
  - `raw_devices[0].hwndTarget` switched between `hwnd` and `NULL`.
- Input injection/queue control:
  - `SendInput()` using `MOUSEEVENTF_MOVE_NOCOALESCE` vs `MOUSEEVENTF_MOVE`.
  - `empty_message_queue()`, `pump_messages()`, `MsgWaitForMultipleObjects(..., QS_ALLINPUT)`.
  - Assertion flag: `rawinput_test_received_legacy`.
- Focus test:
  - `test_SetFocus_process()` checks `GetFocus`, `GetActiveWindow`, `GetForegroundWindow` around `ShowWindow(SW_SHOWNA)`, `SetFocus`, `SetForegroundWindow`.
- Optional API tests with function pointers:
  - `pScheduleDispatchNotification`, `pDelegateInput`, `pUndelegateInput`, and many others in `START_TEST`.
  - Uses `win_skip` when unavailable and `todo_wine`/`flaky todo_wine` for known divergence.

**Dependencies and coupling**
- Strong dependency on Win32 windowing/input APIs and Wine test harness macros (`ok`, `ok_ret`, `todo_wine`, `win_skip`).
- Depends on helper infra defined elsewhere in file/module (`run_in_process`, `run_in_desktop`, `init_function_pointers`, message pump helpers).
- Multi-process/multi-desktop execution is part of correctness for some cases.

**Integration role in suite**
- `START_TEST(input)` is the dispatcher/entrypoint:
  - Parses argv to run targeted subprocess test modes.
  - Otherwise executes broad input regression coverage in-process, then launches specific isolated runs (`EnableMouseInPointer`, rawinput/desktop cases).
- This chunk is effectively the “final gate” stitching all input subtests together.

**Risks / fragility observed**
- Timing-sensitive behavior (`MsgWaitForMultipleObjects`, queue draining, coalescing) can be flaky across environments.
- Assertions marked `flaky todo_wine`/`todo_wine` indicate known non-determinism or Wine/Windows mismatch.
- Shared global state (`rawinput_test_received_legacy`, cursor position restore) implies ordering dependence; failures may cascade if setup/teardown breaks.

**Study notes**
- To understand failures here, trace message-order assumptions around:
  - “input sent before rawinput setup” with and without `MOUSEEVENTF_MOVE_NOCOALESCE`.
- Read upstream definitions of helper functions/macros first (`pump_messages`, `run_in_desktop`, `run_in_process`) since this chunk relies on them heavily.
- Treat this chunk as orchestration + edge-case verification, not standalone logic; most semantic context lives earlier in `input.c`.
