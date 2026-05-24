# Research: sources/gaming/wine/dlls/win32s16.dll16/Makefile.in

Source group: `group-019629-9b1d77c18c78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/win32s16.dll16/Makefile.in`
- **Purpose**: Build definition for the `win32s16.dll16` Wine module (16-bit Win32s support DLL).
- **Important symbols/config**:
  - `MODULE = win32s16.dll16`
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,w32skrnl.dll`  
    - `-m16` indicates 16-bit build mode.
    - `--main-module,w32skrnl.dll` ties this DLL to the Win32s kernel-side module for loader/thunking context.
  - `SOURCES = win32s16.c` (single C implementation unit).
- **Dependencies**: Wine build system + `w32skrnl.dll` linkage expectation.
- **Integration role**: Declares this DLL as a narrow compatibility component, likely mostly thunk/wrapper exports rather than full logic.
- **Risks**:
  - Tight coupling to `w32skrnl.dll`; renames/ABI drift there can break load/runtime behavior.
  - Single-source implementation means any missing export logic is concentrated in one file.
- **Study notes**: Pair this with `.spec` to see exported ordinals and identify implemented vs stubbed API surface.

---

### `sources/gaming/wine/dlls/win32s16.dll16/win32s16.c`
- **Purpose**: Minimal implementation of selected `WIN32S16` exports; mostly wrappers from 16-bit entrypoints to Win32 APIs plus a few pointer conversion helpers.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(dll)` for diagnostics.
  - Implemented exports include:
    - `BootTask16` (logs message only)
    - `StackLinearToSegmented16` (`FIXME` stub, returns `0`)
    - `UTSelectorOffsetToLinear16` (`MapSL(sptr)`)
    - `UTLinearToSelectorOffset16` (raw cast `(SEGPTR)lptr`)
    - Win32 passthroughs: `ContinueDebugEvent16`, `ReadProcessMemory16`, `GetLastError16`, `CloseHandle16`, `GetExitCodeThread16`, `VirtualQueryEx16`, `VirtualProtectEx16`.
- **Dependencies**:
  - Wine headers: `wine/winbase16.h`, `wine/debug.h`
  - Win32 APIs from `winbase.h`/system DLLs.
  - `MapSL` for segmented-pointer translation.
- **Integration role**: Acts as a 16-bit facade for Win32s-era callers, forwarding to native Wine Win32 internals where possible.
- **Risks**:
  - `StackLinearToSegmented16` is explicitly unimplemented (`FIXME`), likely behavioral gap.
  - `UTLinearToSelectorOffset16` is acknowledged as possibly incorrect conversion.
  - `ReadProcessMemory16` casts `LPDWORD` to `SIZE_T*`; potential size/ABI mismatch risk on platforms where `SIZE_T` > 32-bit.
  - `BootTask16` warns it “should only be used by WIN32S.EXE,” implying fragile call expectations.
- **Study notes**:
  - Comments indicate guesswork due to limited docs; correctness for segmented/linear pointer logic should be treated as compatibility-best-effort.
  - Compare function coverage against `.spec` to quantify missing implementation.

---

### `sources/gaming/wine/dlls/win32s16.dll16/win32s16.dll16.spec`
- **Purpose**: Export table and calling convention map for `win32s16.dll16`, keyed by ordinals.
- **Important symbols/config**:
  - Mix of `pascal -ret16`/`pascal` exports and many `stub` entries.
  - Implemented ordinals map to C functions in `win32s16.c` (e.g., `2`, `5`, `6`, `10`, `11`, `13`, `18`, `19`, `43`, `48`, `49`).
  - Large unimplemented range noted: `#54-289 exist, but function names blanked out`.
  - Explicit equate: `143 equate win32s16_143 0x100`.
- **Dependencies**:
  - Wine 16-bit loader/thunk system interprets this `.spec`.
  - Relies on matching symbol names in `win32s16.c`.
- **Integration role**: Defines ABI contract for legacy Win32s clients by ordinal and signature, even when behavior is stubbed.
- **Risks**:
  - Heavy stub coverage means many APIs resolve but do not function.
  - Blank function names for a large ordinal range reduce traceability and can hide compatibility gaps.
  - Signature mismatch risk if `.spec` prototypes drift from C implementations.
- **Study notes**:
  - Primary map for compatibility analysis: use this file to prioritize which stubs block target workloads.
  - Ordinal-based exports imply legacy binaries may depend on position, making reordering unsafe.

