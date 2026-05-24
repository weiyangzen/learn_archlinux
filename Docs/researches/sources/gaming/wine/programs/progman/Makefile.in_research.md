# Research: sources/gaming/wine/programs/progman/Makefile.in

Source group: `group-020395-471acd895cde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/progman/Makefile.in`
- **Purpose**: Build definition for `progman.exe` (Wine Program Manager clone).
- **Important symbols/configuration**:
  - `MODULE = progman.exe`
  - `IMPORTS = shell32 comdlg32 user32 gdi32` (Win32 UI/shell/common-dialog dependencies)
  - `EXTRADLLFLAGS = -mwindows` (GUI subsystem)
  - `SOURCES` defines composition of feature modules (`dialog`, `group`, `grpfile`, `main`, `program`, `string`, resources).
- **Integration role**: Wiring layer that binds all progman translation units into one executable.
- **Risks**: Missing import updates when adding Win32 API usage can cause link/runtime failures.
- **Study notes**: Source list reflects architecture: UI event loop (`main`), data model (`group`/`program`), persistence (`grpfile`), resources (`progman.rc`), menu/class string glue (`string`).

---

### FILE: `sources/gaming/wine/programs/progman/dialog.c`
- **Purpose**: Implements all modal dialogs (new/copy/move/delete/group/program/symbol/execute) and file-browse helpers.
- **Important symbols/configuration**:
  - Core helpers: `DIALOG_Browse`, `DIALOG_AddFilterItem`, `DIALOG_BrowsePrograms`, `DIALOG_BrowseSymbols`.
  - Dialog procs: `DIALOG_NEW_DlgProc`, `DIALOG_COPY_MOVE_DlgProc`, `DIALOG_GROUP_DlgProc`, `DIALOG_SYMBOL_DlgProc`, `DIALOG_PROGRAM_DlgProc`, `DIALOG_EXECUTE_DlgProc`.
  - Public entry points used elsewhere: `DIALOG_New`, `DIALOG_CopyMove`, `DIALOG_Delete`, `DIALOG_GroupAttributes`, `DIALOG_ProgramAttributes`, `DIALOG_Execute`.
  - Uses static global state structs (`New`, `CopyMove`, `GroupAttributes`, `Symbol`, `ProgramAttributes`) to pass context into callbacks.
- **Dependencies**:
  - Win32 UI/dialog APIs (`DialogBoxW`, control messages, `GetOpenFileNameA`, `WinExec`).
  - Internal group/main interfaces (`GROUP_FirstGroup`, `GROUP_GroupName`, `MAIN_MessageBoxIDS*`).
- **Integration role**: User input boundary; translates form controls into model updates consumed by `group.c`/`program.c`.
- **Risks**:
  - `WM_COMMAND` handling switches on raw `wParam` (not `LOWORD`) can be fragile with notification bits.
  - Mixed A/W API usage and manual buffers increase encoding/truncation risk.
  - Static shared dialog state is non-reentrant/thread-hostile.
  - Some features intentionally stubbed (`PM_HELP` -> “Not implemented”).
- **Study notes**: Program attributes dialog stages icon edits via temp fields (`hTmpIcon`, temp icon file/index) before commit on `IDOK`.

---

### FILE: `sources/gaming/wine/programs/progman/group.c`
- **Purpose**: Manages Program Manager “group” lifecycle and MDI child group windows.
- **Important symbols/configuration**:
  - Window proc: `GROUP_GroupWndProc` (maps close to minimize; updates active group/menu enablement).
  - Lifecycle: `GROUP_NewGroup`, `GROUP_AddGroup`, `GROUP_ModifyGroup`, `GROUP_DeleteGroup`.
  - Iteration/accessors: `GROUP_FirstGroup`, `GROUP_NextGroup`, `GROUP_ActiveGroup`, `GROUP_GroupWnd`, `GROUP_GroupName`.
  - Registration: `GROUP_RegisterGroupWinClass` with class `PMGroup`.
- **Dependencies**:
  - Dialog and persistence modules (`DIALOG_GroupAttributes`, `GRPFILE_ReadGroupFile`, `GRPFILE_WriteGroupFile`).
  - Program module for cascading deletes (`PROGRAM_DeleteProgram`).
- **Integration role**: Owns linked-list of `PROGGROUP` records and corresponding MDI windows; central to menu actions in `main.c`.
- **Risks**:
  - Heavy `LocalAlloc/LocalLock` manual memory management; leak/corruption risk on partial failures.
  - Multiple `FIXME` markers indicate incomplete persistence (`progman.ini` updates, old grp file cleanup, show-window workaround).
  - Uses legacy `OpenFile`/HFILE APIs.
- **Study notes**: Group sequencing (`seqnum`) is computed as max+1 across existing list, preserving unique ordering metadata independent of window order.

---

### FILE: `sources/gaming/wine/programs/progman/grpfile.c`
- **Purpose**: Reads/writes legacy `.grp` group files, including icon/program records and extension blocks.
- **Important symbols/configuration**:
  - Parsing macros: `GET_USHORT`, `GET_SHORT`, `PUT_SHORT`.
  - Read path: `GRPFILE_ReadGroupFile` -> `GRPFILE_ReadFileToBuffer` -> `GRPFILE_ScanGroup` -> `GRPFILE_ScanProgram`.
  - Write path: `GRPFILE_WriteGroupFile` -> `GRPFILE_DoWriteGroupFile`.
  - Filename policy: `GRPFILE_ModifyFileName` flips `.grp` to `.gr` for modified format safety.
  - Checksum machinery: `GRPFILE_InitChecksum`, `GRPFILE_WriteWithChecksum`, `GRPFILE_GetChecksum`.
- **Dependencies**:
  - Group/program constructors (`GROUP_AddGroup`, `PROGRAM_AddProgram`) and error UI helpers.
  - Win32 icon APIs (`CreateIcon`, `GetIconInfo`, `GetObjectW`), old file APIs (`_lopen`, `_lread`, `_lcreat`, `_llseek`).
- **Integration role**: Persistence backbone; materializes runtime group/program graph from disk and serializes back.
- **Risks**:
  - Complex binary parsing with many pointer/offset calculations; malformed-file handling is partial.
  - Some format fields marked unknown; compatibility uncertain.
  - `#if 0` icon-writing block disabled as “broken”, so icon serialization fidelity may be limited.
  - Warns produced files may not be readable by Microsoft Program Manager.
- **Study notes**: Extension records (`0x8101` workdir, `0x8102` hotkey, `0x8103` show state) are only emitted when needed, with sentinel records (`0x8000`, `0xffff`).

---

### FILE: `sources/gaming/wine/programs/progman/main.c`
- **Purpose**: Application entry, global initialization, main frame/MDI creation, menu command dispatcher.
- **Important symbols/configuration**:
  - `GLOBALS Globals` singleton.
  - Startup flow in `WinMain`: load INI settings/icons, register classes, create windows/menus, load groups, autostart, message loop.
  - Key handlers: `MAIN_MainWndProc`, `MAIN_MenuCommand`, `MAIN_CreateGroups`, `MAIN_AutoStart`.
  - INI keys: `Settings` (`AutoArrange`, `MinOnRun`, `SaveSettings`, `Order`, `AutoStart`, `Window`), `Groups` (`GroupN` paths).
- **Dependencies**:
  - All major modules (`STRING_`, `GROUP_`, `PROGRAM_`, `GRPFILE_`, `DIALOG_`).
  - Win32 profile APIs, MDI APIs, help/shell APIs (`WinHelpA`, `ShellAboutA`).
- **Integration role**: Control plane orchestrating UI commands into group/program/persistence operations.
- **Risks**:
  - Legacy process launch (`WinExec`) and profile APIs.
  - `Order` parsing via `sscanf` loop is brittle; “other groups not in Order” still TODO.
  - Frequent direct state mutation of global singleton.
- **Study notes**: Menu state toggles are immediately persisted by `WritePrivateProfileStringA(...); WritePrivateProfileStringA(NULL,NULL,NULL,...)` flush pattern.

---

### FILE: `sources/gaming/wine/programs/progman/progman.h`
- **Purpose**: Shared interface/types/constants for all progman modules.
- **Important symbols/configuration**:
  - Core structs: `PROGRAM`, `PROGGROUP`, `GLOBALS`.
  - File-format-oriented comments map struct fields to `.grp` byte offsets/extensions.
  - Global limits: `MAX_STRING_LEN`, `MAX_PATHNAME_LEN`.
  - Resource/menu/dialog/control/string IDs (`PM_*`, `IDS_*`, `IDD_*`, `MAIN_MENU`, etc.).
  - Public API prototypes for all modules.
- **Dependencies**: Win32 headers and resource ID contract with `progman.rc`.
- **Integration role**: ABI and semantic contract across C files; ties UI resource IDs to logic.
- **Risks**:
  - Tight coupling to binary format and global mutable state.
  - `HLOCAL`-based ownership model is implicit; easy to misuse.
- **Study notes**: Header documents legacy `.grp` semantics directly, useful as primary format map during parser/writer auditing.

---

### FILE: `sources/gaming/wine/programs/progman/progman.rc`
- **Purpose**: Resource script defining menus, strings, accelerators, and dialog layouts.
- **Important symbols/configuration**:
  - `MAIN_MENU` with File/Options/Windows/Help command bindings to `PM_*`.
  - `STRINGTABLE` entries consumed by `LoadStringA` and message box wrappers.
  - `IDA_ACCEL` (`F1` help, `Alt+Enter` properties).
  - Dialog resources: `IDD_NEW`, `IDD_MOVE`, `IDD_COPY`, `IDD_GROUP`, `IDD_PROGRAM`, `IDD_SYMBOL`, `IDD_EXECUTE`.
- **Dependencies**: IDs in `progman.h`; dialog proc handlers in `dialog.c`; menu dispatch in `main.c`.
- **Integration role**: Declarative UI contract that drives runtime behavior via control/menu IDs.
- **Risks**:
  - Hardcoded English locale here; localization relies on separate `.po` pipeline.
  - Help buttons exist even where handlers are placeholders.
- **Study notes**: Owner-draw icon combo setup in `IDD_SYMBOL` aligns with custom `WM_MEASUREITEM`/`WM_DRAWITEM` logic in `dialog.c`.

---

### FILE: `sources/gaming/wine/programs/progman/program.c`
- **Purpose**: Manages program item windows inside groups, including create/edit/copy/move/delete/execute.
- **Important symbols/configuration**:
  - Window proc: `PROGRAM_ProgramWndProc` (selection, double-click execute, icon paint).
  - Lifecycle/API: `PROGRAM_NewProgram`, `PROGRAM_AddProgram`, `PROGRAM_ModifyProgram`, `PROGRAM_CopyMoveProgram`, `PROGRAM_DeleteProgram`.
  - Execution: `PROGRAM_ExecuteProgram`.
  - Accessors: `PROGRAM_FirstProgram`, `PROGRAM_NextProgram`, `PROGRAM_ActiveProgram`, `PROGRAM_ProgramName`.
- **Dependencies**:
  - Dialog module for attributes/copy-move selection.
  - Group and grpfile modules for placement and persistence updates.
  - Win32 window/icon/process APIs.
- **Integration role**: Implements program-level model + child window behavior; invoked by menu commands and file loader.
- **Risks**:
  - Launch path uses `WinExec`; working directory support explicitly FIXME (ignored on execute).
  - Icon ownership unclear (`DestroyIcon` disabled); potential leaks/shared-handle lifetime issues.
  - Manual linked-list and `HLOCAL` memory handling.
- **Study notes**: Copy/move currently shares icon handle (`#if 0` copy disabled), which simplifies but can couple lifetimes.

---

### FILE: `sources/gaming/wine/programs/progman/string.c`
- **Purpose**: Defines class-name constants and loads/applies main menu/caption resources.
- **Important symbols/configuration**:
  - Class name constants: `PMMain`, `MDICLIENT`, `PMGroup`, `PMProgram`.
  - `STRING_LoadMenus`: sets frame caption, loads `MAIN_MENU`, caches submenu handles in `Globals`, applies via `WM_MDISETMENU` or `SetMenu`.
- **Dependencies**: Resource IDs and `Globals`; Win32 menu/string APIs.
- **Integration role**: UI bootstrap glue used during startup (and reusable for menu reload/localization flows).
- **Risks**:
  - Assumes submenu indices are stable (`0..3`); menu structure changes can silently break command routing.
- **Study notes**: Explicitly destroys prior `Globals.hMainMenu` after swap, preventing menu-handle leaks during reload.

