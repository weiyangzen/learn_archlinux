# Research: sources/gaming/wine/dlls/atlthunk/tests/Makefile.in

Source group: `group-018486-de887d284fbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/atlthunk/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for ATL thunk behavior.

**Important symbols/configuration**
- `TESTDLL = atlthunk.dll`: test binary target name.
- `IMPORTS = atlthunk`: links test against the `atlthunk` implementation being validated.
- `SOURCES = atlthunk.c`: single test source file.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- Runtime dependency on the `atlthunk` DLL export surface used by tests.

**Integration role**
- Registers this test in Wine’s DLL test suite so ATL thunk behavior is exercised during test runs.

**Risks**
- Minimal build script surface; primary risk is drift if `atlthunk` API or test source filenames change.

**Study notes**
- This file is purely wiring; all behavioral coverage is in `atlthunk.c`.

---

## FILE: `sources/gaming/wine/dlls/atlthunk/tests/atlthunk.c`

**Purpose**
- Validates ATL thunk allocation/init/code-conversion/invocation lifecycle and context binding.

**Important symbols/configuration**
- `test_proc(HWND, UINT, WPARAM, LPARAM)`: callback used as thunk target; asserts forwarded args and returns `hwnd | 0x1000`.
- `test_thunk_proc()`: core test routine.
- `AtlThunkData_t *thunks[513]`: allocates 513 thunk data objects (notable size likely intended to cross an internal boundary).
- ATL thunk API under test:
- `AtlThunk_AllocateData()`
- `AtlThunk_InitData(thunk, test_proc, i)` (binds callback + per-thunk context `i`)
- `AtlThunk_DataToCode(thunk)` (yields callable `WNDPROC`)
- `AtlThunk_FreeData(thunk)`

**Dependencies**
- Windows types/APIs via `windows.h` (`LRESULT`, `WNDPROC`, `HWND`, message params).
- ATL thunk declarations via `atlthunk.h`.
- Wine test framework via `wine/test.h` (`ok`, `START_TEST`, `ARRAY_SIZE`).

**Integration role**
- Exercises `atlthunk` DLL from consumer perspective, verifying that generated thunk code dispatches to shared callback with stable per-instance state (`i` as effective `HWND` in return path).

**Risks**
- Assumes pointer/integer casting patterns (`i` passed as third arg to init; compared through `LRESULT`) are stable across architectures.
- Uses fixed call inputs (`msg=1`, `wparam=2`, `lparam=3`); broader message/edge-case coverage is out of scope.
- If ATL thunk internals change calling conventions, this test may fail without clarifying root cause.

**Study notes**
- The key invariant is per-thunk identity: each thunk must produce return `i | 0x1000` despite same callback and same invocation args.
- `513` suggests intent to test behavior beyond a common power-of-two pool size, useful for spotting allocator/chunk rollover defects.

