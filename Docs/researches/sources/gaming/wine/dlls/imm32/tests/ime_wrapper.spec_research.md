# Research: sources/gaming/wine/dlls/imm32/tests/ime_wrapper.spec

Source group: `group-018909-08b0516c9bf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/imm32/tests/Makefile.in`
- **Purpose:** Defines the `imm32` test DLL build unit for Wine tests.
- **Important config/symbols:** `TESTDLL = imm32.dll`; `IMPORTS = imm32 ole32 user32 advapi32`; sources include `ime_wrapper.c/.rc/.spec` plus `imm32.c` (not provided here).
- **Dependencies:** Links against core Win32/IME-related DLLs; build behavior depends on Wine testdll machinery.
- **Integration role:** Produces a test-side `imm32.dll` artifact that can exercise IME behavior via wrapper exports.
- **Risks:** Missing context from `imm32.c` may hide how this wrapper is activated/used.
- **Study notes:** Next step is to inspect `imm32.c` to confirm loader flow and how `winetest_ime.dll` is introduced.

### `sources/gaming/wine/dlls/imm32/tests/ime_test.h`
- **Purpose:** Shared contract for IME test wrapper and backing implementation.
- **Important symbols/configuration:** `struct ime_functions` is a function-pointer vtable for IME entry points plus `pDllMain`.
- **Dependencies:** Uses Win32 + IME headers (`imm.h`, `immdev.h`) and base types; designed around `WINAPI` ABI.
- **Integration role:** Enables indirection: wrapper exports call through this table, letting tests swap behavior without recompiling wrapper logic.
- **Risks:** ABI/layout drift between producer and consumer of `struct ime_functions` would break calls silently.
- **Study notes:** Verify both sides compile with identical packing/calling conventions and symbol export type for `ime_functions`.

### `sources/gaming/wine/dlls/imm32/tests/ime_wrapper.c`
- **Purpose:** Implements exported IME APIs as forwarding stubs to dynamically supplied callbacks.
- **Important symbols/configuration:** Global `struct ime_functions ime_functions = {0};`; each `Ime*`/`NotifyIME` returns safe default if callback is unset.
- **Dependencies:** Runtime lookup of `winetest_ime.dll` and its exported `ime_functions`; uses `GetModuleHandleW`, `GetProcAddress`, `DllMain`.
- **Integration role:** Acts as a shim DLL: stable IME export surface externally, test-controlled implementation internally.
- **Risks:**
  - `GetProcAddress(..., "ime_functions")` + struct copy assumes data export compatibility and exact struct layout.
  - `DllMain` detach path calls function pointer during teardown; loader-order edge cases can cause fragile behavior.
  - No synchronization around global table updates (likely acceptable in test scope but still a race risk).
- **Study notes:** Confirm whether tests intentionally load `winetest_ime.dll` before attach and whether multithreaded calls are expected.

### `sources/gaming/wine/dlls/imm32/tests/ime_wrapper.rc`
- **Purpose:** Version/resource metadata for the wrapper as an IME-style driver DLL.
- **Important symbols/configuration:** `VER_FILETYPE VFT_DRV`, `VER_FILESUBTYPE VFT2_DRV_INPUTMETHOD`, internal name `ime_wrapper.dll`, description `WineTest IME`.
- **Dependencies:** Includes `common.ver`; `#pragma makedep testdll` integrates resource build into Wine test DLL pipeline.
- **Integration role:** Makes produced DLL identify as an input method component in metadata.
- **Risks:** Mostly low functional risk; metadata mismatches could confuse diagnostics/tools.
- **Study notes:** Useful for validating artifact identity during loader/debug sessions.

### `sources/gaming/wine/dlls/imm32/tests/ime_wrapper.spec`
- **Purpose:** Declares exported entry points and calling conventions for the wrapper DLL.
- **Important symbols/configuration:** `@ stdcall` exports for IME APIs; private exported data symbol `@ extern -private ime_functions`.
- **Dependencies:** Must stay aligned with `ime_wrapper.c` signatures and with what tests/loaders expect.
- **Integration role:** Defines the binary interface consumed by IMM/IME call sites in tests.
- **Risks:**
  - Any signature mismatch between `.spec`, C prototypes, and caller expectations can corrupt stack/args.
  - `ImeInquire` line uses `ptr wstr wstr` in spec while C uses `(IMEINFO*, WCHAR*, DWORD)`; worth verifying if intentional or a typing inconsistency.
- **Study notes:** Cross-check generated exports (`winebuild` output) against runtime call patterns in tests.

