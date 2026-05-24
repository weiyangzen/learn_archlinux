# Research: sources/gaming/wine/programs/taskmgr/Makefile.in

Source group: `group-020431-80dbc0fd5ec5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/taskmgr/Makefile.in`
- **Purpose:** Build definition for `taskmgr.exe` in Wine.
- **Key config/symbols:** `MODULE=taskmgr.exe`, `EXTRADLLFLAGS=-mwindows`, version metadata, and full source list (UI pages, perf backend, tray, resources).
- **Dependencies:** Links against `shell32`, `shlwapi`, `comctl32`, `user32`, `gdi32`, `advapi32`.
- **Integration role:** Declares the task manager as a GUI subsystem app and wires all compilation units/resource assets.
- **Risks/study notes:** Source list is authoritative for feature inclusion; missing file entries silently drop features at build-time.

### FILE: `sources/gaming/wine/programs/taskmgr/about.c`
- **Purpose:** Implements About dialog action.
- **Key symbols:** `OnAbout()`, uses `IDC_TASKMGR`, `IDI_TASKMANAGER`, globals `hInst`, `hMainWnd`.
- **Dependencies:** Win32 `LoadStringW`, `ShellAboutW`, `LoadImageA`.
- **Integration role:** Bound to `ID_HELP_ABOUT` in main command handler.
- **Risks/study notes:** Mixed A/W call (`LoadImageA` in wide-path code) is legacy style but functional.

### FILE: `sources/gaming/wine/programs/taskmgr/affinity.c`
- **Purpose:** Process CPU-affinity dialog and applying affinity mask.
- **Key symbols:** `ProcessPage_OnSetAffinity`, dialog proc `AffinityDialogWndProc`, global `hProcessAffinityHandle`.
- **Dependencies:** Process APIs (`OpenProcess`, `Get/SetProcessAffinityMask`), list selection via process page listview, `PerfDataGetProcessId`.
- **Integration role:** Triggered from process context menu (`ID_PROCESS_PAGE_SETAFFINITY`).
- **Risks/study notes:** Loops only over 32 CPUs (`1 << i`), so affinity UI is limited on high-core systems; `DWORD_PTR` with `1 << i` should be reviewed for width/sign behavior.

### FILE: `sources/gaming/wine/programs/taskmgr/applpage.c`
- **Purpose:** Applications tab logic: enumerate top-level windows, show status/icons, and window actions.
- **Key symbols:** `APPLICATION_PAGE_LIST_ITEM`, refresh thread/event, handlers (`ApplicationPage_OnSwitchTo`, `_OnEndTask`, tile/cascade/min/max).
- **Dependencies:** Window enumeration (`EnumWindows`), listview/image lists, menu APIs, globals in `taskmgr.h`.
- **Integration role:** Implements tab 0 behavior and dynamic menu state for “Windows” operations.
- **Risks/study notes:** Thread updates UI list indirectly; no explicit synchronization around list item heap structs; potential stale HWND/icon handling edge cases.

### FILE: `sources/gaming/wine/programs/taskmgr/column.c`
- **Purpose:** Process-page column configuration, persistence mapping, and selection dialog.
- **Key symbols:** `ColumnDataHints[25]`, `AddColumns`, `SaveColumnSettings`, `UpdateColumnDataHints`, `ColumnsDialogWndProc`.
- **Dependencies:** `TaskManagerSettings`, process list/header controls, resource strings for column labels.
- **Integration role:** Central translation layer between visible header text/order and perf-data field dispatch.
- **Risks/study notes:** Many comparisons are text-based (`lstrcmpW` on localized headers); localization or duplicate labels can break hint mapping.

### FILE: `sources/gaming/wine/programs/taskmgr/column.h`
- **Purpose:** Column ID constants and column-management API.
- **Key symbols:** `COLUMN_*` enums (0..24), `ColumnDataHints` extern, column function declarations.
- **Dependencies:** Consumed by `procpage.c`, `column.c`, and other process UI code.
- **Integration role:** Shared contract for mapping subitem index to metric semantic.
- **Risks/study notes:** Fixed-size 25-column scheme is rigid; any new metric needs coordinated updates in multiple files.

### FILE: `sources/gaming/wine/programs/taskmgr/dbgchnl.c`
- **Purpose:** Inspect and toggle Wine debug channels in a selected process.
- **Key symbols:** `enum_channel`, `change_channel_CB`, `DebugChannels_FillList`, `ProcessPage_OnDebugChannels`.
- **Dependencies:** Wine internals (`__wine_debug_channel`), `NtQueryInformationProcess`, `Read/WriteProcessMemory`.
- **Integration role:** Advanced process action from process context menu (`ID_PROCESS_PAGE_DEBUGCHANNELS`).
- **Risks/study notes:** Hardcoded PEB offsets (`+0x1000/+0x2000`) are fragile across runtime/layout changes; direct remote memory writes are high-risk.

### FILE: `sources/gaming/wine/programs/taskmgr/debug.c`
- **Purpose:** Launch configured postmortem debugger (`AeDebug`) for selected process.
- **Key symbols:** `ProcessPage_OnDebug`, registry read of `...AeDebug\\Debugger`, `CreateEventW`, `CreateProcessW`.
- **Dependencies:** Process selection (`PerfDataGetProcessId`), registry APIs, command templating via `wsprintfW`.
- **Integration role:** Process context action `ID_PROCESS_PAGE_DEBUG`.
- **Risks/study notes:** Uses debugger command template from registry verbatim; malformed template risks launch failure or formatting issues.

### FILE: `sources/gaming/wine/programs/taskmgr/endproc.c`
- **Purpose:** Terminate selected process (and placeholder “tree” variant).
- **Key symbols:** `ProcessPage_OnEndProcess`, `ProcessPage_OnEndProcessTree`, `load_message_strings`.
- **Dependencies:** `OpenProcess(PROCESS_TERMINATE)`, `TerminateProcess`, selection via process list and perfdata mapping.
- **Integration role:** Bound to button and process menu commands.
- **Risks/study notes:** “End Process Tree” currently same as single terminate (no descendant traversal).

### FILE: `sources/gaming/wine/programs/taskmgr/graph.c`
- **Purpose:** Draw compact CPU/memory usage bar graphs (non-history widgets).
- **Key symbols:** `Graph_DrawCpuUsageGraph`, `Graph_DrawMemUsageGraph`, subclass proc `Graph_WndProc`.
- **Dependencies:** Perf getters, custom fill helper (`FillSolidRect`), graph control IDs.
- **Integration role:** Subclassed onto perf page static graph controls for custom painting.
- **Risks/study notes:** Graph math is primitive; includes defensive clamps but some odd guards (`if (nBarsUsed > 5000)` inside loops) suggest legacy code smell.

### FILE: `sources/gaming/wine/programs/taskmgr/graphctl.c`
- **Purpose:** Reusable scrolling history graph control implementation.
- **Key symbols:** `TGraphCtrl` lifecycle (`GraphCtrl_Create`, `_Resize`, `_InvalidateCtrl`, `GraphCtrl_AppendPoint`, `GraphCtrl_WndProc`).
- **Dependencies:** GDI memory DC/bitmaps/pens/brushes, two extern graph instances from perf page.
- **Integration role:** Powers CPU/memory history charts on Performance tab.
- **Risks/study notes:** GDI resource lifetime is manual; no explicit reset/destructor path shown, so long-lived leaks are a review target.

### FILE: `sources/gaming/wine/programs/taskmgr/graphctl.h`
- **Purpose:** Public struct/API for history graph control.
- **Key symbols:** `TGraphCtrl`, `MAX_PLOTS`, creation/range/color/append APIs, wndproc declaration.
- **Dependencies:** Win32 GDI/window types.
- **Integration role:** Shared interface between perf page and graph control implementation.
- **Risks/study notes:** Exposes many internals in struct; weak encapsulation makes misuse easier.

### FILE: `sources/gaming/wine/programs/taskmgr/optnmenu.c`
- **Purpose:** Handlers for Options menu toggles.
- **Key symbols:** `TaskManager_OnOptionsAlwaysOnTop`, `_MinimizeOnUse`, `_HideWhenMinimized`, `_Show16BitTasks`.
- **Dependencies:** Menu state APIs, `TaskManagerSettings`, optional `RefreshProcessPage`.
- **Integration role:** Updates runtime behavior and persisted settings flags.
- **Risks/study notes:** `Show16BitTasks` is explicitly marked FIXME/non-functional beyond flag/menu state.

### FILE: `sources/gaming/wine/programs/taskmgr/perfdata.c`
- **Purpose:** Core data acquisition/cache for system + per-process metrics.
- **Key symbols:** `PerfDataRefresh`, critical section, `pPerfData/pPerfDataOld`, numerous `PerfDataGet*` accessors.
- **Dependencies:** Heavy use of `NtQuerySystemInformation`, process/token APIs, IO/GUI resource queries.
- **Integration role:** Single telemetry backend consumed by process/performance graphs and status bar.
- **Risks/study notes:** High complexity and manual memory management; notable bug: username fetched into temp buffer but never copied into `pPerfData[Idx].UserName`.

### FILE: `sources/gaming/wine/programs/taskmgr/perfdata.h`
- **Purpose:** Perf data model and getter API contract.
- **Key symbols:** `PERFDATA` struct, `Li2Double`, all `PerfDataGet*` declarations, `TIME` typedef.
- **Dependencies:** `winternl.h` native structs.
- **Integration role:** Shared interface for UI layers to consume sampled metrics.
- **Risks/study notes:** Uses `ULONG` for some size-like outputs; potential truncation on large values/platform differences.

### FILE: `sources/gaming/wine/programs/taskmgr/perfpage.c`
- **Purpose:** Performance tab UI update thread, graph feed, and resize/layout logic.
- **Key symbols:** global control HWNDs, `PerformancePageRefreshThread`, `PerformancePageWndProc`, kernel-times/history menu handlers.
- **Dependencies:** `perfdata` getters, `graph.c` and `graphctl` drawing paths, status bar strings.
- **Integration role:** Bridges backend metrics to live UI labels and charts.
- **Risks/study notes:** Cross-thread UI operations are direct (not marshaled via posted messages), which is risky in strict Win32 threading models.

### FILE: `sources/gaming/wine/programs/taskmgr/priority.c`
- **Purpose:** Set selected process priority class with confirmation/error handling.
- **Key symbols:** `DoSetPriority`, wrappers for realtime/high/above-normal/normal/below-normal/idle.
- **Dependencies:** process selection + `PerfDataGetProcessId`, `OpenProcess(PROCESS_SET_INFORMATION)`, `SetPriorityClass`.
- **Integration role:** Process context menu priority submenu actions.
- **Risks/study notes:** No guardrails beyond confirmation; allows realtime class, which can destabilize system responsiveness.

### FILE: `sources/gaming/wine/programs/taskmgr/proclist.c`
- **Purpose:** Subclass process list to reduce resize flicker via custom `WM_ERASEBKGND`.
- **Key symbols:** `OldProcessListWndProc`, `ProcessListWndProc`.
- **Dependencies:** ListView rect queries and clip-region APIs.
- **Integration role:** UX polish layer for Process tab rendering.
- **Risks/study notes:** Assumes valid first/last item rects; edge cases with empty list need careful behavior verification.

### FILE: `sources/gaming/wine/programs/taskmgr/procpage.c`
- **Purpose:** Process tab controller: virtual list text callbacks, context menu, refresh thread, resizing.
- **Key symbols:** `ProcessPageOnNotify`, `ProcessPageRefreshThread`, `ProcessPageWndProc`, `CommaSeparateNumberString`.
- **Dependencies:** `perfdata`, `column` mapping, listview/header notifications, process action handlers.
- **Integration role:** Main consumer of per-process metrics and dispatcher for process operations.
- **Risks/study notes:** Multiple `wsprintfW/wcscat` formatting paths require buffer discipline; sorting is marked FIXME/not implemented.

### FILE: `sources/gaming/wine/programs/taskmgr/resource.h`
- **Purpose:** Resource IDs for dialogs, controls, strings, commands, icons, menus.
- **Key symbols:** `ID_*`, `IDC_*`, `IDS_*` constants; command ranges for all menu actions.
- **Dependencies:** Included broadly (`taskmgr.h`, `.rc`, C modules).
- **Integration role:** Numeric glue connecting UI resources and runtime handlers.
- **Risks/study notes:** Some ID reuse/aliasing is intentional but easy to break during edits; maintain ordering and uniqueness discipline.

### FILE: `sources/gaming/wine/programs/taskmgr/run.c`
- **Purpose:** Implements “File -> New Task (Run...)”.
- **Key symbols:** `TaskManager_OnFileNew`, `RUNFILEDLG` typedef, ordinal `GetProcAddress(..., 61)`.
- **Dependencies:** `shell32` private/ordinal API and OS version branching for ANSI vs Unicode title.
- **Integration role:** Launches Run dialog from task manager.
- **Risks/study notes:** Ordinal-based API binding is brittle; behavior can vary across shell versions/compat layers.

### FILE: `sources/gaming/wine/programs/taskmgr/taskmgr.c`
- **Purpose:** Application entrypoint and top-level window/dialog orchestration.
- **Key symbols:** globals (`hMainWnd`, `TaskManagerSettings`), `WinMain`, `TaskManagerWndProc`, `LoadSettings/SaveSettings`, update-speed timer.
- **Dependencies:** All page modules, tray functions, perf backend, registry persistence under `HKCU\Software\Wine\TaskManager`.
- **Integration role:** Central router for menu/command handling, tab switching, periodic refresh, startup/shutdown sequencing.
- **Risks/study notes:** Uses `OpenProcess(PROCESS_ALL_ACCESS)` on self and elevates priority; broad privileges and timer-driven cross-component refresh make failure paths important.

### FILE: `sources/gaming/wine/programs/taskmgr/taskmgr.h`
- **Purpose:** Shared global declarations, settings schema, and inter-module function prototypes.
- **Key symbols:** `TASKMANAGER_SETTINGS`, extern HWND/instance/state globals, action-handler prototypes, `WM_ONTRAYICON`.
- **Dependencies:** Includes `resource.h`; used by essentially all modules.
- **Integration role:** Contract layer that couples page modules to main controller and shared state.
- **Risks/study notes:** High global-state coupling simplifies legacy code but increases side effects and makes refactors/testing harder.

