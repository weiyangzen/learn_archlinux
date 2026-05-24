# Research: sources/gaming/wine/dlls/commdlg.dll16/commdlg.dll16.spec

Source group: `group-018549-efde671851ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/commdlg.dll16/Makefile.in`
- **Purpose:** Build definition for Wine’s 16-bit `commdlg` shim DLL.
- **Important symbols/configuration:** `MODULE = commdlg.dll16`; `IMPORTS = comdlg32 user32 gdi32`; `EXTRADLLFLAGS = -m16 -Wb,--main-module,comdlg32.dll`; sources split by dialog family (`colordlg.c`, `filedlg.c`, `finddlg.c`, `fontdlg.c`, `printdlg.c`).
- **Dependencies:** Strong runtime dependence on 32-bit `comdlg32` plus UI/graphics layers (`user32`, `gdi32`).
- **Integration role:** Declares this DLL as a 16-bit compatibility front-end hosted around modern `comdlg32`.
- **Risks:** Build/runtime coupling to `comdlg32` behavior; 16-bit mode (`-m16`) and WOW bridging are brittle areas.
- **Study notes:** Good entry point for understanding architecture: this module is mostly thunk/glue, not full native 16-bit implementations.

### `sources/gaming/wine/dlls/commdlg.dll16/cdlg16.h`
- **Purpose:** 16-bit public/internal interface contract for common dialogs.
- **Important symbols/configuration:** Packed (`#pragma pack(push,1)`) 16-bit structs: `OPENFILENAME16`, `CHOOSECOLOR16`, `FINDREPLACE16`, `CHOOSEFONT16`, `PRINTDLG16`; 16-bit hook typedefs; exports/prototypes (`GetOpenFileName16`, `ChooseFont16`, `PrintDlg16`, etc.).
- **Dependencies:** Includes `dlgs.h`, `windef16`, `winbase16`, `winuser16`, and WOW bridge header `wownt32.h`; uses `SEGPTR`, `HWND16`, `HGLOBAL16`.
- **Integration role:** Canonical ABI boundary between 16-bit callers and thunk code.
- **Risks:** ABI sensitivity due to packing and mixed-width fields; wrong struct size/layout breaks dialog interop silently.
- **Study notes:** Compare each struct against Win16 originals and `commdlg.h` 32-bit counterparts to validate conversion correctness.

### `sources/gaming/wine/dlls/commdlg.dll16/colordlg.c`
- **Purpose:** 16-bit color dialog entrypoints.
- **Important symbols/configuration:** `ChooseColor16` maps `CHOOSECOLOR16` to `CHOOSECOLORA`; strips unsupported flags (`CC_ENABLETEMPLATE`, `CC_ENABLETEMPLATEHANDLE`, `CC_ENABLEHOOK`); `ColorDlgProc16` is stub (`FIXME`, returns `FALSE`).
- **Dependencies:** `ChooseColorA`, `MapSL`, `HWND_32`, Wine debug channel `commdlg`.
- **Integration role:** Minimal thunk path into 32-bit dialog API with limited compatibility.
- **Risks:** No custom hooks/templates support despite flags; stub dialog proc means legacy code relying on it will not behave.
- **Study notes:** Check behavior when apps set custom template/hook flags; current behavior intentionally downgrades to default UI.

### `sources/gaming/wine/dlls/commdlg.dll16/commdlg.dll16.spec`
- **Purpose:** Export table/ordinal mapping for the 16-bit DLL.
- **Important symbols/configuration:** Maps ordinals to Pascal calling convention exports, e.g. `1 GetOpenFileName16`, `5 ChooseColor16`, `11 FindText16`, `20 PrintDlg16`, `26 CommDlgExtendedError16`; several historical shared-data exports commented out.
- **Dependencies:** Must stay aligned with implemented functions and 16-bit ABI expectations.
- **Integration role:** Loader-visible contract for Win16 applications importing `COMMDLG` by ordinal/name.
- **Risks:** Ordinal/calling-convention mismatch causes hard runtime failures; commented legacy exports may affect edge-case apps.
- **Study notes:** Cross-check this spec with actual implementations for stubs vs functional paths and missing legacy symbols.

### `sources/gaming/wine/dlls/commdlg.dll16/filedlg.c`
- **Purpose:** 16-bit Open/Save dialog thunking, including hook/message translation and optional template conversion.
- **Important symbols/configuration:**  
  - `GetOpenFileName16` / `GetSaveFileName16` build `OPENFILENAMEA` from `OPENFILENAME16`.  
  - `convert_dialog` converts 16-bit dialog resources to 32-bit template format.  
  - `alloc_hook` emits executable trampolines to route 32-bit hook calls into 16-bit hook procs via `call_hook_proc`/`call_hook16`.  
  - Extensive WM message marshaling (`WM_NCCREATE`, `WM_DRAWITEM`, `WM_GETMINMAXINFO`, `WM_MENUSELECT`, etc.).
- **Dependencies:** WOW helpers (`MapSL`, `MapLS`, `UnMapLS`, `WOWCallback16Ex`), resource APIs (`FindResource16`, `LoadResource16`), 32-bit common dialog APIs (`GetOpenFileNameA`, `GetSaveFileNameA`), user32/gdi structures.
- **Integration role:** Core compatibility bridge for the most complex commdlg path (file dialogs + user hooks).
- **Risks:**  
  - Executable trampoline pool is fixed-size and process-global (`0x1000` page).  
  - Manual struct/message marshalling is error-prone and incomplete potential.  
  - Stubs for `FileOpenDlgProc16`/`FileSaveDlgProc16` can break apps expecting direct proc behavior.  
  - Potential subtle ABI/selector issues in hook callbacks.
- **Study notes:** Highest-value file to audit for correctness/security; focus on `call_hook_proc` coverage and ownership/lifetime of mapped pointers/templates.

### `sources/gaming/wine/dlls/commdlg.dll16/finddlg.c`
- **Purpose:** 16-bit Find/Replace modeless dialog implementations.
- **Important symbols/configuration:** Internal init/command handlers (`FINDDLG_WMInitDialog`, `FINDDLG_WMCommand`, `REPLACEDLG_*`), updates `FINDREPLACE16.Flags`, sends registered messages (`FINDMSGSTRINGA`, `HELPMSGSTRINGA`) to owner, wrappers `FindText16`/`ReplaceText16`.
- **Dependencies:** `CreateDialogParamA` with resources from `comdlg32.dll` (`FINDDLGORD`, `REPLACEDLGORD`), `MapSL`, `HWND_32/HWND_16`, `CommDlgExtendedError`.
- **Integration role:** More complete functional path than several other 16-bit dialogs; reuses 32-bit resources but preserves Win16 message contract.
- **Risks:** Known FIXME around enabling/disabling action buttons when search string empty; help callback path passes no context structure.
- **Study notes:** Good reference implementation for state/flag roundtrip and owner-notification behavior across 16/32 boundary.

### `sources/gaming/wine/dlls/commdlg.dll16/fontdlg.c`
- **Purpose:** 16-bit font dialog thunk.
- **Important symbols/configuration:** `ChooseFont16` maps `CHOOSEFONT16` + `LOGFONT16` to 32-bit `CHOOSEFONTA`/`LOGFONTA`, copies fields both directions; ignores custom template/hook flags with `FIXME`; enum callbacks (`FontFamilyEnumProc16`, `FontStyleEnumProc16`) and `FormatCharDlgProc16` are stubs.
- **Dependencies:** `ChooseFontA`, `MapSL`, handle conversion macros (`HWND_32`, `HDC_32`), `comdlg32.dll` module handle.
- **Integration role:** Partial compatibility layer for core font-pick workflow.
- **Risks:** Stubbed callbacks/proc reduce compatibility for apps depending on enum/hook customization; struct-size assignment uses `sizeof(CHOOSEFONTW)` while calling ANSI path (likely benign but noteworthy).
- **Study notes:** Validate edge behavior for `CF_*` flags and legacy callback-heavy applications.

### `sources/gaming/wine/dlls/commdlg.dll16/printdlg.c`
- **Purpose:** 16-bit print dialog thunk and limited setup proc.
- **Important symbols/configuration:**  
  - `PrintDlg16` maps `PRINTDLG16` to `PRINTDLGA`, stripping unsupported customization/hook flags.  
  - `global_handle_from_16` / `global_handle_to_16` copy `DEVMODE`/`DEVNAMES` between 16-bit and 32-bit global memory handles.  
  - `PrintDlgProc16` is stub; `PrintSetupDlgProc16` handles only minimal init/OK/Cancel.
- **Dependencies:** `PrintDlgA`, global memory APIs (`GlobalAlloc`, `GlobalAlloc16`, lock/unlock variants), handle conversions (`HDC_16`), `commdlg`/`winspool`.
- **Integration role:** Practical bridge for basic print dialog usage while deferring most UI/functionality to 32-bit commdlg.
- **Risks:** No custom templates/hooks; possible behavior drift due to 32-bit dialog UI/semantics; memory-handle translation correctness is critical.
- **Study notes:** Review ownership/freeing paths for `hDevMode`/`hDevNames` and error behavior when `lStructSize` mismatch is intentionally forced for compatibility checks.

