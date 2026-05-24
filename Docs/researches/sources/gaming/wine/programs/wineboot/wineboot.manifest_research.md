# Research: sources/gaming/wine/programs/wineboot/wineboot.manifest

Source group: `group-020442-972227117263`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/wineboot/Makefile.in`
- **Purpose:** Build definition for `wineboot.exe`.
- **Important symbols/config:** `MODULE=wineboot.exe`; `EXTRADLLFLAGS=-mconsole`; source set includes logic (`wineboot.c`, `shutdown.c`) plus resources (`wineboot.rc`, `wineboot.man.in`).
- **Dependencies:** Immediate imports `uuid`, `advapi32`, `ws2_32`, `kernelbase`; delayed imports include shell/UI/setup/network stacks (`shell32`, `setupapi`, `newdev`, `wininet`, etc.).
- **Integration role:** Declares wineboot as a console program with optional GUI resources/dialogs and ties runtime behavior to many Win32 subsystems.
- **Risks:** Delay-loaded DLL usage means runtime paths can fail later (not at process start), making startup-time error handling important.
- **Study notes:** This file is the module contract: it tells you which source files and DLL families drive functionality before reading C code.

## FILE: `sources/gaming/wine/programs/wineboot/resource.h`
- **Purpose:** Resource ID registry for dialogs/controls used by shutdown/update UI.
- **Important symbols/config:** `IDC_WAITICON`, `IDC_WAITTEXT`, dialog IDs `IDD_ENDTASK` and `IDD_WAITDLG`.
- **Dependencies:** Includes `windef.h` and `winuser.h`; consumed by `wineboot.rc`, `shutdown.c`, and `wineboot.c`.
- **Integration role:** Keeps resource IDs stable across resource script and dialog procedures.
- **Risks:** ID drift between header and `.rc`/code would break controls silently.
- **Study notes:** Small but central to UI wiring for hung-app termination prompt and prefix-update wait dialog.

## FILE: `sources/gaming/wine/programs/wineboot/shutdown.c`
- **Purpose:** Implements graceful session-end/shutdown mechanics and fallback force-kill behavior.
- **Important symbols/config:**
- `MESSAGE_TIMEOUT` (5000 ms) for hung-window detection.
- `shutdown_close_windows()`, `shutdown_all_desktops()`, `kill_processes()`.
- `send_messages_with_timeout_dialog()` handles `WM_QUERYENDSESSION`/`WM_ENDSESSION` with timeout dialog (`IDD_ENDTASK`).
- **Dependencies:** Win32 windowing/process APIs (`EnumWindows`, `SendMessageCallbackW`, `MsgWaitForMultipleObjects`, Toolhelp snapshot APIs), plus resource IDs from `resource.h`.
- **Integration role:** Called by `main()` in `wineboot.c` when `--end-session`, `--kill`, or shutdown flows are requested.
- **Risks:**
- Multi-desktop handling is partial (`get_all_windows` comment says FIXME).
- Timing logic uses `GetTickCount` delta; edge/time-wrap handling is basic.
- Forced termination can lose app data by design.
- **Study notes:** Key pattern is process-grouped top-level windows, asynchronous end-session messaging, then escalation to kill if app does not exit.

## FILE: `sources/gaming/wine/programs/wineboot/wineboot.c`
- **Purpose:** Core orchestration for Wine “boot” lifecycle: init/update/shutdown/restart tasks, registry/env setup, service startup, run-key execution.
- **Important symbols/config:**
- CLI flags: `-e -f -i -k -r -s -u`.
- `get_wine_inf_path()`, `update_wineprefix()` drive `wine.inf`-based prefix install/update through `rundll32 setupapi,InstallHinfSection`.
- Registry-population helpers: hardware/SMBIOS keys, dynamic keys, computer name, volatile environment, known DLLs.
- Startup/shutdown hooks: `wininit()`, `pendingRename()`, `ProcessRunKeys()`, `ProcessStartupItems()`, `start_services_process()`.
- Architecture-aware behavior: WOW64 self-restart into 64-bit, per-machine KnownDll directories, CPU/SMBIOS handling including ARM64-specific branches.
- **Dependencies:** Heavy Win32/NT native APIs (`Nt*`, registry, process/thread, shell COM, setupapi/newdev, wininet, ws2_32); links with `shutdown.c` externs and resource dialogs.
- **Integration role:** Entry point for `wineboot.exe`; coordinates system state before/after services and user startup programs, and signals completion via `__wineboot_event`.
- **Risks:**
- Broad side effects (registry/process termination/file moves) make failures impactful.
- Many best-effort calls continue after errors; partial initialization states are possible.
- `PendingFileRenameOperations` parsing is permissive (also acknowledged in comments).
- KnownDLL and SMBIOS parsing involve low-level assumptions; malformed firmware data could degrade fidelity.
- **Study notes:** Read `main()` as the execution timeline; most helper functions map directly to classic Windows boot phases and compatibility shims.

## FILE: `sources/gaming/wine/programs/wineboot/wineboot.man.in`
- **Purpose:** Man page source template for `wineboot` CLI documentation.
- **Important symbols/config:** Documents options and operational modes (init/update/restart/shutdown/session-end/kill/force).
- **Dependencies:** Substitutes `@PACKAGE_STRING@` at build/doc generation.
- **Integration role:** User-facing contract for command behavior matching `usage()` and CLI parsing in `wineboot.c`.
- **Risks:** Dated wording can drift from implementation as code evolves.
- **Study notes:** Useful for validating intended semantics of options before changing runtime behavior.

## FILE: `sources/gaming/wine/programs/wineboot/wineboot.manifest`
- **Purpose:** Windows application manifest for visual styles and DPI-awareness.
- **Important symbols/config:** Assembly identity `Wine.Wineboot`; dependency on `Microsoft.Windows.Common-Controls` v6; `<dpiAware>true</dpiAware>`.
- **Dependencies:** Embedded via resource script (`RT_MANIFEST` in `wineboot.rc`).
- **Integration role:** Ensures dialogs use modern common controls and declared DPI behavior.
- **Risks:** `dpiAware=true` (system DPI aware style) can still have scaling quirks on mixed/high-DPI setups.
- **Study notes:** Primarily affects runtime UI rendering, not core boot logic.

## FILE: `sources/gaming/wine/programs/wineboot/wineboot.rc`
- **Purpose:** Resource script defining wineboot dialogs and embedding manifest.
- **Important symbols/config:**
- `IDD_ENDTASK`: timeout/hung-program prompt with `Terminate Process` and `Cancel`.
- `IDD_WAITDLG`: update-progress dialog with icon/text placeholders.
- `1 RT_MANIFEST wineboot.manifest` embeds app manifest.
- **Dependencies:** Uses IDs from `resource.h`; dialog procedures in `shutdown.c` and `wineboot.c` expect these controls/text formats.
- **Integration role:** Provides minimal GUI surfaces for shutdown escalation and prefix-update progress while binary remains console-oriented.
- **Risks:** Text/layout are static and English-only in this file; localization or dynamic sizing changes depend on runtime adjustment code.
- **Study notes:** `set_wait_dialog_text()` in `wineboot.c` compensates for variable string length, reducing clipping risk from translated/long paths.

