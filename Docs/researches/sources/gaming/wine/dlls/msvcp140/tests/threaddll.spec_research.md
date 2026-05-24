# Research: sources/gaming/wine/dlls/msvcp140/tests/threaddll.spec

Source group: `group-019143-c09ec726ba46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcp140/tests/Makefile.in`

- **Purpose**: Declares the Wine test module for `msvcp140.dll` and lists source inputs for the test binary and embedded helper DLL.
- **Important symbols/configuration**:
  - `TESTDLL = msvcp140.dll`
  - `SOURCES = msvcp140.c threaddll.c threaddll.spec`
- **Dependencies**: Wine test build system conventions (`TESTDLL`, `SOURCES`), plus `threaddll` artifacts used as test resources.
- **Integration role**: Wires the main test logic (`msvcp140.c`) with a companion test DLL (`threaddll.*`) used to validate thread/DLL-lifetime behavior.
- **Risks**: If `threaddll.*` is omitted or misdeclared, thread reference-count tests in `msvcp140.c` will fail or become inert.
- **Study notes**: This file is the entry point for understanding how helper DLL code becomes part of the test runtime.

---

## `sources/gaming/wine/dlls/msvcp140/tests/msvcp140.c`

- **Purpose**: Comprehensive ABI/behavioral conformance tests for `msvcp140.dll` exports in Wine vs native Windows behavior.
- **Important symbols/configuration**:
  - Dynamic export binding via `GetProcAddress` into many `p_*` function pointers.
  - Arch-specific C++ mangled symbol names (`x86/x64/ARM` branches in `init()`).
  - `__thiscall` emulation thunk for i386 (`init_thiscall_thunk`, `call_func*` macros).
  - Test coverage includes:
    - Concurrency runtime internals (`_Thrd_*`, `_Mtx_*`, `_Cnd_*`, `_TaskEventLogger*`, `_ContextCallback*`, `_Schedule_chore`).
    - Filesystem shims (`_Stat/_Lstat`, `_Open_dir/_Read_dir`, `_Rename`, `_Unlink`, `_Copy_file`, `_Last_write_time`).
    - Error mapping (`_Winerror_map`, `_Winerror_message`, `_Syserror_map`).
    - Locale/file-open behavior (`_Fiopen`, `_Fiopen_wchar`).
    - UTF conversion facet (`codecvt<char16_t>` constructor/destructor/do_in/do_out including BOM and partial/error states).
    - Thread library reference/lifetime behavior using `threaddll`.
- **Dependencies**:
  - Windows APIs (`kernel32`, threadpool, file APIs, locale/time APIs).
  - `ucrtbase` (`setlocale`, `fclose`, `_unlink`).
  - Wine test framework macros (`ok`, `todo_wine`, `win_skip`, contexts).
  - Local helper interface: `threaddll.h` + resource DLL exported functions.
- **Integration role**: Acts as a high-signal regression suite for Wine’s `msvcp140` implementation and edge-case compatibility.
- **Risks**:
  - Highly platform/version sensitive (OS feature availability, symlink privilege, locale availability, architecture mangling).
  - Relies on internal struct layout assumptions for mutex/condition internals; brittle if implementation changes.
  - Many tests intentionally preserve `errno`; accidental CRT behavior changes can cause noisy failures.
  - Timing-based waits (`WaitForSingleObject`, timed waits) can be flaky under load.
- **Study notes**:
  - Read `init()` first: it defines the effective ABI contract being tested.
  - Group tests by subsystem (threading, fs, error mapping, codecvt) for easier mental model.
  - `todo_wine` markers identify known Wine deltas and future implementation targets.

---

## `sources/gaming/wine/dlls/msvcp140/tests/threaddll.c`

- **Purpose**: Minimal helper DLL used to test module lifetime with active threads.
- **Important symbols/configuration**:
  - `set_detach_event(HANDLE)` stores an event handle.
  - `thread_proc(void*)` signals `confirm_running`, then blocks on `past_free`.
  - `DllMain(..., DLL_PROCESS_DETACH, ...)` signals `detach_event`.
  - `#pragma makedep testdll` (under `#if 0`) marks it as a test DLL resource in Wine build flow.
- **Dependencies**: Win32 sync APIs (`SetEvent`, `WaitForSingleObject`), shared struct from `threaddll.h`.
- **Integration role**: Enables `test_thread_library_reference()` to verify `FreeLibrary()` does not detach while thread code is still executing from the DLL.
- **Risks**:
  - Global `detach_event` is unsynchronized (acceptable for this narrow test, but fragile for general use).
  - Behavior depends on loader/thread semantics; misuse could produce racey assertions.
- **Study notes**: This is intentionally tiny; its value is in deterministic signaling around detach timing.

---

## `sources/gaming/wine/dlls/msvcp140/tests/threaddll.h`

- **Purpose**: Shared argument contract between main test executable and helper DLL thread entrypoint.
- **Important symbols/configuration**:
  - `struct threaddll_args { HANDLE confirm_running; HANDLE past_free; };`
- **Dependencies**: Requires `HANDLE` from Windows headers in including translation units.
- **Integration role**: ABI boundary for cross-module synchronization in thread-lifetime test.
- **Risks**: Struct layout must remain consistent across producer/consumer compilation units.
- **Study notes**: No logic; only synchronization contract definition.

---

## `sources/gaming/wine/dlls/msvcp140/tests/threaddll.spec`

- **Purpose**: Wine spec file exporting helper DLL entrypoints.
- **Important symbols/configuration**:
  - `@ stdcall set_detach_event(ptr)`
  - `@ stdcall thread_proc(ptr)`
- **Dependencies**: Must match calling convention and signatures implemented in `threaddll.c`.
- **Integration role**: Makes helper functions discoverable via `GetProcAddress` in `msvcp140.c`.
- **Risks**:
  - Calling convention/signature mismatch would cause runtime crashes or silent corruption.
- **Study notes**: Keep this in lockstep with C definitions whenever function prototypes change.

