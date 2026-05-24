# Research: sources/gaming/wine/dlls/explorerframe/tests/taskbarlist.c

Source group: `group-018826-c7c2da9e65cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/explorerframe/tests/Makefile.in`
- **Purpose:** Defines the Wine test DLL build for `explorerframe` tests.
- **Important symbols/configuration:**
  - `TESTDLL = explorerframe.dll`
  - `IMPORTS = uuid shell32 ole32 user32`
  - `SOURCES = nstc.c taskbarlist.c`
- **Dependencies:** Links against COM/shell/UI runtime libraries required by both test units.
- **Integration role:** Entry point for Wine’s test build system; ensures both NSTC and taskbar list tests are compiled into the explorerframe test target.
- **Risks:** Minimal; build break risk if import list and source requirements drift.
- **Study notes:** Use this file first to understand test coverage scope in this directory.

### `sources/gaming/wine/dlls/explorerframe/tests/msg.h`
- **Purpose:** Shared helper for recording and managing Win32 message sequences in tests.
- **Important symbols/configuration:**
  - `msg_flags_t` bitmask (`sent`, `posted`, `defwinproc`, `optional`, etc.).
  - `struct message`, `struct msg_sequence`.
  - Helpers: `add_message()`, `flush_sequence()`, `flush_sequences()`, `init_msg_sequences()`.
  - Undocumented SWP flags defined: `SWP_NOCLIENTSIZE`, `SWP_NOCLIENTMOVE`.
- **Dependencies:** `windows.h`, Wine test framework (`wine/test.h`), heap allocators (`malloc/realloc/free/calloc`).
- **Integration role:** Used by `nstc.c` to capture treeview traffic (notably `TVM_*` messages) and assert control behavior.
- **Risks:** No allocation-failure recovery beyond `assert`; helper is test-only and assumes single-threaded usage.
- **Study notes:** This is infrastructure, not behavior under test; read it to interpret message-count assertions in NSTC tests.

### `sources/gaming/wine/dlls/explorerframe/tests/nstc.c`
- **Purpose:** Comprehensive conformance/regression tests for `INameSpaceTreeControl` / `INameSpaceTreeControl2` and event callbacks.
- **Important symbols/configuration:**
  - Dynamic `shell32` APIs via `GetProcAddress`: `SHCreateShellItem`, `SHGetIDListFromObject`, `SHCreateItemFromParsingName`, `SHGetSpecialFolderLocation`.
  - Event sink implementation: `INameSpaceTreeControlEventsImpl` + full vtable (`OnItemAdded`, `OnSelectionChanged`, `OnBeforeExpand`, etc.).
  - Message instrumentation: treeview subclass (`treeview_subclass_proc`), `last_tvi`, `tvi_count`, and `msg.h` sequence tracking.
  - Core test blocks: `test_initialization()`, `test_basics()`, `test_events()`.
  - Cross-version allowances: extensive `broken(...)` and `todo_wine` markers (Vista/Win7/Win8 behavior differences).
- **Dependencies:** COM/OLE (`CoCreateInstance`, `OleInitialize`), shell interfaces (`IShellItem`, `IShellItemArray`, `IShellFolder`), Win32 treeview/window messaging, file-system setup/cleanup for real shell items.
- **Integration role:** Major behavioral oracle for Wine’s explorerframe NSTC implementation; validates HRESULTs, state transitions, event firing, window styles, root ordering, hit-testing, and message-level side effects.
- **Risks:**
  - Timing sensitivity (`process_msgs()` has sleeps, including a hardcoded 500ms timer wait) can cause flaky behavior.
  - Platform-specific branches may hide regressions if behavior changes outside known Vista-era divergences.
  - Manual lifecycle/refcount handling in event sink and window teardown can crash if changed carelessly.
- **Study notes:**
  - Start with `test_initialization()` to learn expected object/window lifecycle.
  - Then follow `test_basics()` for API semantics and item-state matrix behavior.
  - Use `test_events()` to map callback contracts and quirks (single-client `TreeAdvise`, cookie behavior).
  - `todo_wine` lines are a direct backlog of Wine parity gaps.

### `sources/gaming/wine/dlls/explorerframe/tests/taskbarlist.c`
- **Purpose:** Focused API-level tests for `ITaskbarList`.
- **Important symbols/configuration:**
  - Creates a real popup test window (`CreateWindowA(WC_STATICA, ...)`).
  - Instantiates `CLSID_TaskbarList` and exercises `HrInit`, `AddTab`, `SetActiveAlt`, `ActivateTab`, `DeleteTab`.
  - Verifies COM refcount transitions (`AddRef`/`Release`).
  - Includes pre-`HrInit()` and repeated-call/idempotency checks.
  - `todo_wine` marks expected-but-not-yet-matched behavior for `SetActiveAlt`/`ActivateTab`.
- **Dependencies:** COM (`CoInitialize`), `shobjidl.h`, user32 window creation, Wine test macros.
- **Integration role:** Lightweight compatibility guard for explorerframe’s taskbar-list COM implementation semantics.
- **Risks:** Mostly HRESULT-only validation; does not verify actual taskbar UI state/effects, so functional regressions may pass if return codes stay `S_OK`.
- **Study notes:** Good quick sanity test; pair with deeper integration tests if taskbar behavior (not just API contract) is under investigation.

