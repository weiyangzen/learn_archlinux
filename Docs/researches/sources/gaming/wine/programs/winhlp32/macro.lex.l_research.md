# Research: sources/gaming/wine/programs/winhlp32/macro.lex.l

Source group: `group-020460-7328780d3ccc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/winhlp32/Makefile.in`
**Purpose**: Build recipe for Wine’s `winhlp32.exe` program module.

**Important symbols/configuration**:
- `MODULE = winhlp32.exe`
- `IMPORTS = user32 gdi32`
- `DELAYIMPORTS = shell32 comctl32 comdlg32`
- `EXTRADLLFLAGS = -mwindows` (GUI subsystem)
- `SOURCES` lists parser, macro engine, file parser, UI, resources, icon/svg.

**Dependencies**:
- Core Win32 UI/GDI.
- Delayed shell/common controls/dialog APIs.

**Integration role**:
- Defines compilation units that split responsibilities: callbacks (`callback.c`), .hlp parsing (`hlpfile.c`), macro interpreter (`macro.c` + lexer), UI/event loop (`winhelp.c`).

**Risks**:
- Delay-loaded DLL calls can fail late at runtime.
- Missing source in `SOURCES` can silently remove behavior.

**Study notes**:
- This file is the module boundary map; read first to understand component topology.

---

## `sources/gaming/wine/programs/winhlp32/callback.c`
**Purpose**: Exposes `Callbacks` vtable for external help DLL routines (`RegisterRoutine` path) to call back into winhelp runtime.

**Important symbols/configuration**:
- `const struct winhelp_callbacks Callbacks`.
- Implemented callbacks: `WHD_Open`, `WHD_Close`, partial `WHD_GetInfo`.
- Many callbacks are stubs with `WINE_FIXME` and zero/NULL returns.

**Dependencies**:
- `Globals` from `winhelp.c`/`winhelp.h`.
- Win32 file APIs (`CreateFileA`, `CloseHandle`).

**Integration role**:
- Passed to extension DLLs via `DW_CALLBACKS` in `MACRO_RegisterRoutine`; enables legacy extension protocol.

**Risks**:
- Stubbed callbacks may break third-party macro DLLs expecting full HFS/HF behavior.
- `WHD_GetInfo` assumes `Globals.active_win` exists for case `3`.

**Study notes**:
- Coverage is intentionally incomplete; trace `FIXME` hits when testing external macro DLL compatibility.

---

## `sources/gaming/wine/programs/winhlp32/hlpfile.c`
**Purpose**: Core `.hlp` loader/parser/decompressor and RTF generator; converts legacy help structures into renderable rich text and navigation metadata.

**Important symbols/configuration**:
- Parsing helpers: `GET_USHORT/GET_SHORT/GET_UINT`, `fetch_*`.
- B+tree utilities: `HLPFILE_BPTreeSearch`, `HLPFILE_BPTreeEnum`.
- Decompression paths: `HLPFILE_UncompressLZ77`, `HLPFILE_UncompressRLE`, phrase codecs (`Uncompress2`, `Uncompress3`).
- Lookup APIs: `HLPFILE_PageByHash`, `HLPFILE_PageByMap`, `HLPFILE_PageByOffset`, `HLPFILE_Hash`.
- Rendering: `HLPFILE_BrowsePage` + `HLPFILE_BrowseParagraph` emit RTF controls and collect link/hotspot metadata.
- Lifecycle: `HLPFILE_ReadHlpFile`, `HLPFILE_FreeHlpFile`.
- Global cache list: `first_hlpfile` with refcounting.

**Dependencies**:
- Win32 GDI for bitmap/metafile conversion and transparent bitmap handling.
- Internal subfile names (`|SYSTEM`, `|TOPIC`, `|FONT`, `|CONTEXT`, `|KWBTREE`, etc.).

**Integration role**:
- Data backend for `winhelp.c` UI and `macro.c` navigation macros.
- Produces `HLPFILE_PAGE` chains, per-page links/macros, window definitions, and text streams.

**Risks**:
- Extensive binary parsing with pointer arithmetic; malformed files can trigger OOB-read/write risk despite checks.
- Many `FIXME/NIY` branches in formatting, embedded object handling, and older/newer font formats.
- Several allocation ownership edges are fragile; leak comments are present.
- Mixed behavior across v3.0/v3.1+ formats (`version <= 16` paths) is complex and regression-prone.

**Study notes**:
- Best reading order: system/header parse -> topic uncompress -> page enumeration -> paragraph/RTF conversion.
- Track `version`, `compressed`, `hasPhrases`, `hasPhrases40`; they gate almost every parser path.

---

## `sources/gaming/wine/programs/winhlp32/hlpfile.h`
**Purpose**: Type system and API surface for parsed help files, pages, links, fonts, windows, and RTF conversion state.

**Important symbols/configuration**:
- Core structs: `HLPFILE`, `HLPFILE_PAGE`, `HLPFILE_LINK`, `HLPFILE_HOTSPOTLINK`, `HLPFILE_WINDOWINFO`.
- Link kinds: `hlp_link_link`, `hlp_link_popup`, `hlp_link_macro`.
- Public APIs: `HLPFILE_ReadHlpFile`, page lookup by hash/map/offset, `HLPFILE_BrowsePage`.
- Token constants: `HLP_DISPLAY30`, `HLP_TOPICHDR`, `HLP_DISPLAY`, `HLP_TABLE`.

**Dependencies**:
- Win32 primitives (`LOGFONTA`, `HFONT`, `HICON`, `POINT`, `SIZE`).

**Integration role**:
- Contract between parser (`hlpfile.c`), macro subsystem (`macro.c`), and UI (`winhelp.c`).

**Risks**:
- Bitfields and packed assumptions can vary by compiler/ABI; mostly safe in Wine’s controlled build but worth noting.
- No explicit thread-safety guarantees around shared `HLPFILE` objects/refcounts.

**Study notes**:
- `struct RtfData` is key to understanding clickable-link mapping from parsed content to RichEdit coordinates.

---

## `sources/gaming/wine/programs/winhlp32/macro.c`
**Purpose**: Implements WinHelp macro runtime, builtin macro table, and dynamic macro registration from external DLLs.

**Important symbols/configuration**:
- `struct MacroDesc` + `MACRO_Builtins[]` define callable macro names, aliases, arg prototypes, bool/void kind.
- Runtime extensions: `MACRO_RegisterRoutine` appends into `MACRO_Loaded`.
- Navigation actions: `MACRO_JumpHash/JumpContext/JumpContents/Prev/Next/Back`.
- UI actions: button creation/binding, history, help-on-top toggle, file open, print stubs.

**Dependencies**:
- `WINHELP_*` and `HLPFILE_*` APIs for navigation/window management.
- Win32 shell/dialog APIs (`ShellExecuteA`, `PrintDlgW`).
- Callback table `Callbacks` from `callback.c`.

**Integration role**:
- Executes file/page macros parsed by `hlpfile.c`; drives most dynamic behavior in `winhelp.c`.

**Risks**:
- Many macros are stubs (`FIXME`) and may silently under-deliver app compatibility.
- Dynamic DLL macros are never fully unloaded; intentional but leaky.
- Some allocations intentionally “never freed” for loaded macro metadata.

**Study notes**:
- Prototype strings (`S/U/I/B`) are consumed by lexer/parser in `macro.lex.l`; keep both files aligned when adding macros.

---

## `sources/gaming/wine/programs/winhlp32/macro.h`
**Purpose**: Macro subsystem interface and token/value definitions shared with lexer/parser and UI.

**Important symbols/configuration**:
- `struct lexret` transport for parsed macro tokens.
- `enum token_types` (`VOID_FUNCTION`, `BOOL_FUNCTION`, etc.).
- Public entrypoints: `MACRO_ExecuteMacro`, `MACRO_Lookup`, `MACRO_CurrentWindow`.
- Exposes key macro callbacks used elsewhere (`MACRO_Jump*`, `MACRO_History`, etc.).

**Dependencies**:
- Win32 base types and function pointer types (`FARPROC`).

**Integration role**:
- Bridges lexer output (`macro.lex.l`) and macro execution callers (`winhelp.c`, `macro.c`).

**Risks**:
- If signatures/prototypes drift from macro table definitions, runtime argument dispatch breaks.

**Study notes**:
- Keep this header in sync with lexer token expectations and any new exported macro callbacks.

---

## `sources/gaming/wine/programs/winhlp32/macro.lex.l`
**Purpose**: Flex lexer + lightweight interpreter plumbing for WinHelp macro expressions.

**Important symbols/configuration**:
- Lexer state `quote` supports nested/escaped quoted strings with backtick/quote handling.
- `YY_INPUT` reads from in-memory macro string (`lex_data->macroptr`), not stdin.
- Arg checker/dispatcher: `MACRO_CheckArgs`, `MACRO_CallBoolFunc`, `MACRO_CallVoidFunc`.
- Main executor: `MACRO_ExecuteMacro`.

**Dependencies**:
- `MACRO_Lookup` from `macro.c`.
- WinHelp globals/window ref management.

**Integration role**:
- Parses and executes macro scripts attached to help files/pages/buttons and external commands.

**Risks**:
- Function dispatch is manual by arg-count up to 6; signature mismatches are UB-prone.
- Quote stack/cache fixed at 32 entries; complex malformed macro strings could overflow assertions in debug.
- Boolean function support is limited (mostly 0/1 args).

**Study notes**:
- Grammar is intentionally minimal; this is token-driven execution, not a full AST parser.

---

## `sources/gaming/wine/programs/winhlp32/string.c`
**Purpose**: Defines static class/resource name strings used across window creation paths.

**Important symbols/configuration**:
- Class names: `MAIN_WIN_CLASS_NAME`, `BUTTON_BOX_WIN_CLASS_NAME`, `HISTORY_WIN_CLASS_NAME`.
- Control string: `STRING_BUTTON`.
- Test dialog name: `STRING_DIALOG_TEST`.

**Dependencies**:
- Referenced by `winhelp.c` and legacy test code.

**Integration role**:
- Single source of truth for class/resource identifiers to avoid duplicates.

**Risks**:
- Renaming constants without corresponding resource/class registration updates breaks runtime window creation.

**Study notes**:
- Small but critical linkage file; useful sanity check when debugging class registration failures.

---

## `sources/gaming/wine/programs/winhlp32/winhelp.c`
**Purpose**: Main application runtime: process startup, window/class registration, message loop, page display, link handling, history, menus, and remote `WM_COPYDATA` command handling.

**Important symbols/configuration**:
- Global state: `WINHELP_GLOBALS Globals`.
- Entry point: `WinMain`.
- Window creation/navigation: `WINHELP_CreateHelpWindow`, `WINHELP_OpenHelpWindow`.
- Text rendering bridge: `WINHELP_SetupText` with `EM_STREAMIN` from `HLPFILE_BrowsePage`.
- Input/link routing: `WINHELP_FindLink`, `WINHELP_HandleTextMouse`, popup lifecycle.
- Remote control: `WINHELP_HandleCommand` handles `HELP_CONTEXT`, `HELP_CONTENTS`, `HELP_QUIT`, etc.
- UI procedures: main/button box/history/richedit subclass wndprocs.

**Dependencies**:
- RichEdit (`riched20.dll`), Common Controls, shell/dialog APIs.
- Parser/macro subsystems (`hlpfile.c`, `macro.c`).

**Integration role**:
- Orchestrator tying parsed help content and macro execution into interactive WinHelp-compatible UI.

**Risks**:
- Extensive mutable global state; sensitive to reentrancy/macros that close windows mid-flow (some guard code exists).
- Assertions in fallback window info path can hard-fail unexpected files (`assert(0)` when missing non-main window descriptors).
- Popup and window refcount sequencing is subtle; potential lifetime bugs if extended carelessly.

**Study notes**:
- Follow lifecycle: `WinMain` -> `WINHELP_LookupHelpFile` -> `WINHELP_OpenHelpWindow` -> message handlers.
- Debugging navigation bugs usually requires correlating `HLPFILE_LINK` cp ranges with `EM_CHARFROMPOS` behavior.

---

## `sources/gaming/wine/programs/winhlp32/winhelp.h`
**Purpose**: Central internal header for winhelp runtime state, callback protocol, and cross-module declarations.

**Important symbols/configuration**:
- UI structs: `WINHELP_BUTTON`, `WINHELP_WNDPAGE`, `WINHELP_PAGESET`, `WINHELP_WINDOW`.
- Extension DLL protocol constants: `DC_*`, `DW_*`.
- Callback ABI struct declaration `Callbacks`.
- Globals declaration: `extern WINHELP_GLOBALS Globals`.
- Function contracts for window creation, lookup, layout, history/back operations.

**Dependencies**:
- Includes `hlpfile.h`, `macro.h`, resource header; foundational shared include.

**Integration role**:
- Contract glue across `winhelp.c`, `macro.c`, and callback extension behavior.

**Risks**:
- Header exposes many internals globally; tight coupling increases change blast radius.
- Some extern string declarations (e.g., text/shadow/menu names) may be legacy/unused and drift from implementation.

**Study notes**:
- Best reference for overall architecture and data ownership boundaries before diving into implementation files.

