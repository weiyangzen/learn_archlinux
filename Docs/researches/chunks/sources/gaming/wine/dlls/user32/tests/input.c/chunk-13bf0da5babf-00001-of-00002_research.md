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
