# Research: sources/gaming/wine/programs/notepad/notepad.manifest

Source group: `group-020387-0cb9be133e7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/notepad/Makefile.in`
- **Purpose:** Build recipe for `notepad.exe` in Wine’s build system.
- **Important symbols/config:** `MODULE = notepad.exe`, `IMPORTS` (Win32 DLL deps), `EXTRADLLFLAGS = -mwindows` (GUI subsystem), `SOURCES` list for code/resources.
- **Dependencies:** Links against `comdlg32`, `shell32`, `shlwapi`, `user32`, `gdi32`, `advapi32`, `comctl32`.
- **Integration role:** Defines final binary composition and which source/resource files are compiled in.
- **Risks:** Missing/incorrect import or source entry can break link/runtime behavior.

### `sources/gaming/wine/programs/notepad/dialog.c`
- **Purpose:** Implements most user actions and dialogs: file open/save/print/page setup, edit actions, find/replace launch, font selection, help/about, go-to-line.
- **Important symbols/config:** `SPACES_IN_TAB`, `PRINT_LEN_MAX`, `SAVE_STATUS`, `TEXTINFO`; encoding helpers (`byteswap_wide_string`, `detect_encoding_of_buffer`), save/open core (`DoSaveFile`, `DoOpenFile`), OFN hook (`OfnHookProc`), print pipeline (`notepad_print_page`).
- **Dependencies:** Heavy Win32 API use (`CreateFileW`, `ReadFile`, `WriteFile`, common dialogs, printing APIs, edit control messages). Relies on global state via `Globals` and cross-calls into `main.c` (`SetFileNameAndEncoding`, `UpdateStatusBar`, `updateWindowSize`, `EDIT_CallBackProc`).
- **Integration role:** Operational core behind menu commands declared in resources and dispatched from `main.c`.
- **Risks:**  
  - Uses `GetFileSize` (32-bit size path), potential edge behavior on very large files.  
  - ANSI conversion can lose characters (handled with warning, but still user-risk).  
  - Some APIs are used with minimal validation (e.g., `FindClose` after failed `FindFirstFileW`).  
  - Printing logic is complex and sensitive to wrapping/margins/page-range interactions.
- **Study notes:** Track flow: menu command -> `DIALOG_*` -> shared helpers (`DoCloseFile`, encoding detect/save/open) -> global state update (`Globals.encFile`, caption, modify flag).

### `sources/gaming/wine/programs/notepad/dialog.h`
- **Purpose:** Public function declarations for dialog/action layer.
- **Important symbols/config:** Prototypes for `DIALOG_File*`, `DIALOG_Edit*`, search/replace, utility functions (`ShowLastError`, `DoCloseFile`, `DoOpenFile`).
- **Dependencies:** Includes `ENCODING` from `main.h` (indirectly through compilation units); consumed by `main.c`.
- **Integration role:** Contract boundary between window/menu dispatcher (`main.c`) and dialog/action implementation (`dialog.c`).
- **Risks:** Header declares `DIALOG_HelpSearch`/`DIALOG_TimeDate` not visibly implemented in provided code, so consistency should be checked at link/build scope.

### `sources/gaming/wine/programs/notepad/main.c`
- **Purpose:** Application bootstrap and main window logic: initialization, message loop, menu dispatch, state persistence, find/replace processing, command-line handling.
- **Important symbols/config:** Global `NOTEPAD_GLOBALS Globals`; `NOTEPAD_WndProc`; registry load/save (`HKCU\Software\Microsoft\Notepad`); `HandleCommandLine`; status bar updates; edit subclass callback.
- **Dependencies:** Win32 windowing/comctl/commdlg APIs, `dialog.c` entry points, resource IDs/strings from `notepad_res.h`.
- **Integration role:** Central orchestrator connecting resources, global state, dialog operations, persistence, and event handling.
- **Risks:**  
  - Registry schema compatibility is implicit and loosely validated.  
  - Search/replace code repeatedly allocates full-buffer copies (performance on large text).  
  - Some string/selection arithmetic paths are delicate (`found - content` patterns, flag combinations).
- **Study notes:** Key execution path: `WinMain` -> load settings -> create window -> `NOTEPAD_InitData`/`DIALOG_FileNew` -> event loop -> `NOTEPAD_MenuCommand`/`NOTEPAD_WndProc`.

### `sources/gaming/wine/programs/notepad/main.h`
- **Purpose:** Core type/constant declarations and global app state definition.
- **Important symbols/config:** `ENCODING` enum (`ANSI`, `UTF16LE/BE`, `UTF8`, `AUTO`), `NOTEPAD_GLOBALS` struct, `MAX_STRING_LEN`.
- **Dependencies:** Includes `notepad_res.h`; uses Win32 types (`HWND`, `HFONT`, `FINDREPLACEW`, `HGLOBAL`).
- **Integration role:** Shared state contract across `main.c` and `dialog.c`.
- **Risks:** Large mutable global struct encourages tight coupling; changes can have broad side effects.

### `sources/gaming/wine/programs/notepad/notepad.ico`
- **Purpose:** Binary icon resource for the executable.
- **Important symbols/config:** Multi-image ICO payload (includes multiple resolutions/bit depths; blob also contains PNG chunks).
- **Dependencies:** Referenced by `notepad.rc` as `IDI_NOTEPAD ICON "notepad.ico"`.
- **Integration role:** Provides shell/window/taskbar icon identity.
- **Risks:** Binary asset is hard to diff/review manually; accidental corruption is easy.

### `sources/gaming/wine/programs/notepad/notepad.man.in`
- **Purpose:** Man page template for `notepad` command.
- **Important symbols/config:** Synopsis, feature notes (encoding support; Unix line endings read-only), WineHQ links, `@PACKAGE_STRING@` substitution.
- **Dependencies:** Installed/documented as part of Wine docs packaging.
- **Integration role:** User-facing CLI documentation for the Wine Notepad program.
- **Risks:** Documentation drift if behavior changes (e.g., encoding/EOL capabilities).

### `sources/gaming/wine/programs/notepad/notepad.manifest`
- **Purpose:** Windows application manifest.
- **Important symbols/config:** Common Controls v6 dependency; `<dpiAware>true</dpiAware>`.
- **Dependencies:** Embedded via RC as `RT_MANIFEST`.
- **Integration role:** Enables modern themed controls and DPI-awareness behavior at runtime.
- **Risks:** DPI declaration can expose scaling/layout issues if UI code is not fully DPI-robust.

### `sources/gaming/wine/programs/notepad/notepad.rc`
- **Purpose:** Resource script defining menus, strings, dialogs, accelerators, manifest/icon embedding.
- **Important symbols/config:** `MAIN_MENU`, `DIALOG_PAGESETUP`, `DIALOG_GOTO`, `IDD_OFN_TEMPLATE`, string table IDs, `ID_ACCEL`.
- **Dependencies:** Uses numeric constants from `notepad_res.h`; behavior implemented in `main.c`/`dialog.c`.
- **Integration role:** UI contract layer mapping command IDs and controls to runtime handlers.
- **Risks:** ID mismatches or string/control changes can silently break command routing or dialog behavior.

### `sources/gaming/wine/programs/notepad/notepad.svg`
- **Purpose:** Source vector artwork for Notepad icon variants.
- **Important symbols/config:** Large SVG with embedded raster icon images and gradient-heavy vector groups for different sizes.
- **Dependencies:** Acts as design/source asset for icon generation workflows.
- **Integration role:** Upstream editable art; complements binary `notepad.ico`.
- **Risks:** Very complex SVG structure is hard to maintain manually; tool-generated changes can be noisy.

### `sources/gaming/wine/programs/notepad/notepad_res.h`
- **Purpose:** Central resource/command/string/control ID definitions.
- **Important symbols/config:** `CMD_*` menu commands, dialog/control IDs (`IDC_*`), string IDs (`STRING_*`), menu/dialog/icon resource IDs.
- **Dependencies:** Included by `main.c`, `main.h`, and `notepad.rc`.
- **Integration role:** Single source of truth for resource-to-code bindings.
- **Risks:** Reusing/changing numeric IDs without coordination can cause incorrect menu actions, dialog control lookup failures, or wrong strings.

