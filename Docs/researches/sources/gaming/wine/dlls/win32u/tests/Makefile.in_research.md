# Research: sources/gaming/wine/dlls/win32u/tests/Makefile.in

Source group: `group-019645-18f363609514`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/win32u/tests/Makefile.in`

- **Purpose**: Declares the `win32u.dll` test module build inputs for Wine’s test harness.
- **Important configuration**:
  - `TESTDLL = win32u.dll`
  - `IMPORTS = imm32 user32 gdi32 dwmapi setupapi opengl32 d3d9 dxgi d3d10 d3d11 d3d12 win32u`
  - `SOURCES = d3dkmt.c win32u.c`
- **Dependencies**: Pulls broad GUI, IME, graphics, and D3D-related DLL imports, indicating tests touch both USER/IME and display/graphics-facing `win32u` paths.
- **Integration role**: Connects `win32u.c` and `d3dkmt.c` into Wine’s standard `dlls/*/tests` execution flow.
- **Risks/notes**:
  - Broad import surface can make runtime behavior environment-sensitive.
  - Adding/removing imports or sources changes test link/runtime coverage significantly.


### FILE: `sources/gaming/wine/dlls/win32u/tests/win32u.c`

- **Purpose**: Large behavioral conformance suite for `win32u`-exposed NtUser/Nt* APIs, validating return values, `GetLastError`, marshalling, hook semantics, and cross-process behavior against Windows behavior.
- **Important symbols and structure**:
  - Helper macros/functions: `check_member`, `run_in_process_`, `flush_events`, lparam hook utilities (`check_params`, `test_msg_output`, etc.).
  - Entry point: `START_TEST(win32u)` with subprocess modes:
    - `ipcmsg` for inter-process message marshalling checks.
    - `NtUserEnableMouseInPointer` and `NtUserSetProcessDpiAwarenessContext` run in child process to isolate process-global state.
  - Major test clusters:
    - Display/window station: `test_NtUserEnumDisplayDevices`, `test_NtUserCloseWindowStation`, `test_NtUserDisplayConfigGetDeviceInfo`.
    - Properties/atoms/classes: `test_window_props`, `test_class`, clipboard/window-message registration tests.
    - Style/window/query APIs: `test_NtUserAlterWindowStyle`, `test_NtUserQueryWindow`, `test_window_text`.
    - IME/input-context APIs: `test_NtUserCreateInputContext`, `test_NtUserBuildHimcList`.
    - Window/name enumeration: `test_NtUserBuildHwndList`, `test_NtUserBuildNameList`.
    - Cursor/icon: `test_cursoricon`.
    - Message dispatch/marshalling: `test_message_call`, `test_inter_process_messages`, `test_wndproc_hook`, `test_message_filter`.
    - Menu/timer behavior: `test_menu`, `test_timer`.
    - Pointer/mouse-in-pointer: `test_NtUserGetPointerInfoList`, `test_NtUserEnableMouseInPointer`.
    - DPI awareness context: `test_NtUserSetProcessDpiAwarenessContext`.
- **Dependencies**:
  - Headers: `wine/test.h`, `winbase.h`, `ntuser.h`, `ntstatus.h`.
  - Runtime API surface spans USER32/IMM32 and lower-level NtUser/Nt atom APIs.
  - Uses Wine test framework primitives (`ok`, `todo_wine`, `flaky`, `win_skip`, push/pop contexts).
- **Integration role**:
  - Acts as executable spec for `win32u` syscall compatibility.
  - Captures edge-case ABI behavior (buffer sizes, pointer copying, in/out mutation, invalid-handle handling).
  - Guards regressions in cross-thread/cross-process message behavior and hook-visible `lParam` copying rules.
- **Risks and fragility points**:
  - **OS-version variance** explicitly encoded (e.g., Windows 11 extra atom `AdditionalFGBoostProp` path with `win_skip`).
  - **Timing/event-loop sensitivity** (`flush_events`, timers, async hooks/messages) can be flaky under load.
  - **Behavior gaps intentionally tracked** via many `todo_wine` expectations; changing implementation may flip expected failures.
  - **Potentially hazardous test code**: timer callback intentionally dereferences null after logging (`crash`) to validate dispatch isolation behavior.
  - **Process-global state tests** (DPI awareness, mouse-in-pointer) require subprocess isolation; running inline would contaminate later tests.
- **Study notes**:
  - Treat this file as compatibility contract more than unit test logic.
  - Prioritize understanding `test_wndproc_hook` and `lparam_hook_tests` table: it documents nuanced message marshalling guarantees.
  - When modifying `win32u` behavior, re-check sections with `todo_wine` and `flaky`; they are likely first breakpoints.
  - The `START_TEST` order matters for stateful APIs and reproducibility.

