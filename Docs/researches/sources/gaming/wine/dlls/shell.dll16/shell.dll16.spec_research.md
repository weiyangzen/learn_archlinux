# Research: sources/gaming/wine/dlls/shell.dll16/shell.dll16.spec

Source group: `group-019436-503f87cb2a54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shell.dll16/Makefile.in`

- **Purpose**: Build definition for Wine’s 16-bit `shell.dll16`, a Win16 compatibility layer that forwards/bridges into 32-bit shell/user functionality.
- **Important symbols/config**:
  - `MODULE = shell.dll16`
  - `IMPORTS = shell32 user32 gdi32 advapi32` (core runtime dependencies)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,shell32.dll` (build as 16-bit module; associate with `shell32.dll` as main module for thunking/integration)
  - `VER_PRODUCTVERSION = 4,0,0,0`
  - `SOURCES = shell.c`
- **Dependencies**: Relies on 32-bit Wine DLLs for implementation-heavy APIs; this DLL is mostly adapter/thunk logic.
- **Integration role**: Acts as the build-level glue that places Win16 shell exports into Wine’s mixed 16/32-bit execution model.
- **Risks**:
  - Tight coupling to `shell32` main-module behavior.
  - Win16 build flags and toolchain assumptions can break portability/build reproducibility.
- **Study notes**:
  - Confirm how `--main-module,shell32.dll` affects loader/thunk behavior in Wine build system.
  - Cross-check import set against actual calls in `shell.c` for drift.

---

## FILE: `sources/gaming/wine/dlls/shell.dll16/shell.c`

- **Purpose**: Implements Win16 `shell.dll` API surface by wrapping modern Win32/WOW paths and converting data/handles between 16-bit and 32-bit forms.
- **Important symbols/configuration**:
  - Handle conversion macros: `HINSTANCE_32`, `HINSTANCE_16`.
  - Win16 drop-file struct: `DROPFILESTRUCT16`.
  - Global shell hook state: `SHELL_hWnd`, `SHELL_hHook`, `uMsgWndCreated`, `uMsgWndDestroyed`, `uMsgShellActivate`.
  - Icon bridge helpers: `convert_icon_to_32`, `convert_icon_to_16`.
  - Environment helpers: `SHELL_FindString`, `FindEnvironmentString16`, `DoEnvironmentSubst16`.
  - Execution bridge: `SHELL_Execute16` callback used via `WOWShellExecute`.
  - Registry root-key compatibility fix: `fix_win16_hkey` maps `0`/`1` to `HKEY_CLASSES_ROOT`.
- **Key exported behaviors**:
  - Drag/drop wrappers: `DragAcceptFiles16`, `DragQueryFile16`, `DragFinish16`, `DragQueryPoint16`.
  - Shell/UI wrappers: `FindExecutable16`, `ShellAbout16`, `ExtractIcon*16`, `ExtractAssociatedIcon16`.
  - Shell hook registration/dispatch: `RegisterShellHook16`, `ShellHookProc16`, internal `SHELL_HookProc`.
  - Registry wrappers: `RegOpen/Create/Close/Delete/Set/Query/Enum*16`.
  - Process launch path: `ShellExecute16` -> `WOWShellExecute` + `SHELL_Execute16` -> `WinExec16`.
  - 16-bit callback trampoline: `RunDLL_CallEntry16` using `WOWCallback16Ex`.
- **Dependencies**:
  - Win32 APIs from `shell32`, `user32`, `gdi32`, `advapi32`.
  - WOW/16-bit runtime APIs (`GlobalLock16`, `MapSL`, `MapLS`, `WOWCallback16Ex`, `WinExec16`, etc.).
  - `user.exe16` dynamic lookup for `CreateIcon16`.
- **Integration role**:
  - Core compatibility adapter for legacy Win16 callers expecting `shell.dll` ordinals/signatures.
  - Enables old apps (e.g., Progman-era behavior) to function by thunking into Wine’s 32-bit shell stack.
- **Risks**:
  - **Memory safety/robustness**: several functions assume successful allocations/locks (limited null/size checks in legacy paths).
  - **Global mutable hook state**: non-reentrant/static state may behave poorly with concurrent callers.
  - **Behavioral quirks preserved intentionally**: e.g., `RegQueryValue16` count masking hack and Win16 root-key remap can surprise modern assumptions.
  - **Encoding/path limits**: `SHELL_Execute16` converts to ANSI `MAX_PATH` buffer before `WinExec16`.
  - **Stubbed behavior**: `AboutDlgProc16` is `FIXME` stub returning `FALSE`.
- **Study notes**:
  - Trace 16<->32 handle lifetime ownership in icon conversion paths (`DestroyIcon`, bitmap cleanup) for leak/double-free edge cases.
  - Verify exact shell hook message compatibility against historical Win16 expectations.
  - Compare `DoEnvironmentSubst16` OEM/ANSI conversion behavior with native Windows for edge cases.

---

## FILE: `sources/gaming/wine/dlls/shell.dll16/shell.dll16.spec`

- **Purpose**: Ordinal/spec export map for Win16 `shell.dll16`; defines calling convention, argument shapes, return-width behavior, and stubs.
- **Important symbols/configuration**:
  - Ordinal mappings for registry (`1-7`), drag/drop (`9,11,12,13`), execution/UI/icon/environment (`20-40`), hook APIs (`102-103`), drive type (`262`).
  - `-ret16` markers indicate 16-bit return-value handling.
  - Explicit stubs (`WEP`, `RESTARTDIALOG`, `SHCHECKDRIVE`, etc.) document unimplemented legacy exports.
  - Wine extension export:
    - `@ stdcall -arch=win32 RunDLL_CallEntry16(...)` for shell32 support.
- **Dependencies**:
  - Directly coupled to implementations in `shell.c` by symbol name and ordinal contract.
  - ABI-sensitive: callers may import by ordinal, not name.
- **Integration role**:
  - ABI contract layer for loader/linker and thunk machinery; essential for compatibility with legacy binaries.
- **Risks**:
  - Ordinal/signature mismatch would cause hard runtime breakage.
  - Stubbed exports may block specific legacy app flows.
  - Mixed pascal/stdcall and 16/32 arch annotations are fragile if changed without coordinated updates.
- **Study notes**:
  - Validate ordinal parity against native Win16 references for high-value compatibility targets.
  - Keep spec and `shell.c` synchronized during refactors; prioritize tests for ordinal-importing apps.

