# Research: sources/gaming/wine/dlls/comdlg32/printdlg.c

Source group: `group-018545-d65a426092ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comdlg32/printdlg.c`

### Purpose
Implements Wine `comdlg32` print-related common dialogs and bridges app-facing Win32 APIs to printer/driver state:
- `PrintDlgA/W`
- `PrintDlgExA/W` (partial/semi-stub behavior)
- `PageSetupDlgA/W`
- Internal dialog procs, control wiring, DEVMODE/DEVNAMES management, and preview painting.

### Important Symbols and Configuration
- Context structs: `PRINT_PTRA`, `PRINT_PTRW`, `pagesetup_data`.
- Flag-debug tables: `pd_flags[]`, `psd_flags[]`.
- Dialog/window properties: `printdlg_prop`, `pagesetupdlg_prop`.
- Core helper families:
  - Printer/driver fetch: `get_printer_info[A/W]`, `get_driver_info[A/W]`, `PRINTDLG_OpenDefaultPrinter`.
  - Memory handles: `update_devmode_handle[A/W]`, `PRINTDLG_CreateDevNames[W]`, `pagesetup_set_devnames`.
  - Dialog sync/update: `PRINTDLG_UpdatePrintDlg[A/W]`, `PRINTDLG_ChangePrinter[A/W]`, `pagesetup_*` setters/getters.
  - Rendering: `PRINTDLG_PagePaintProc`, `default_page_paint_hook`.
- UI constants: `UPDOWN_ID`, `MAX_COPIES`.
- Heavy flag-driven behavior (`PD_*`, `PSD_*`) controls template selection, hooks, return-default mode, metric/inch units, margin/orientation/paper enablement.

### Dependencies
- Win32/GDI/spooler APIs: `GetDefaultPrinter*`, `OpenPrinter*`, `GetPrinter*`, `GetPrinterDriver*`, `DocumentProperties*`, `DeviceCapabilities*`, `CreateDC*`, `CreateIC*`, `DialogBoxIndirectParam*`, control/message APIs.
- COM callback support for `PrintDlgEx*`: `IPrintDialogCallback`, `IObjectWithSite` (only partially exercised).
- Wine infra: debug channel `commdlg`, internal resource IDs and error setters (`COMDLG32_SetCommDlgExtendedError`).

### Integration Role
- Serves as the compatibility layer between Windows app expectations and Wine’s printer stack.
- Converts/normalizes ANSI vs Unicode paths and `DEVMODEA/W` handling.
- Owns runtime dialog population (printers, paper sizes, bins, quality, margins) and writes selections back into caller-provided structs/handles.
- Provides Page Setup preview paint pipeline and optional hook invocation order matching Win32 expectations.

### Risks / Notable Gaps
- Explicit partial implementation markers:
  - `PrintDlgExA/W` labeled semi-stub; custom property pages not supported.
  - Several `FIXME` notes (collate icon behavior, envelope/stamp paint, printer name decoration, etc.).
- Resource/handle lifecycle risk in some error paths:
  - `PRINTDLG_ChangePrinterA/W` and `pagesetup_change_printer` can return early after `OpenPrinter*` without always closing `hprn`.
- Potential ANSI/Wide inconsistency bug:
  - In `PRINTDLG_SetUpPaperComboBoxW`, one selection comparison uses `SendDlgItemMessageA` instead of `W`.
- Global static proc pointers (`lpfnStaticWndProc`, `edit_wndproc`) and shared text buffer may be fragile under concurrent dialog instances.
- Many manual `GlobalLock/Unlock` and heap operations increase chance of lock-count or leak regressions if touched.

### Study Notes
- Best reading order:
  1. Public entrypoints (`PrintDlg*`, `PageSetupDlg*`, `PrintDlgEx*`).
  2. Dialog lifecycle (`*_WMInitDialog`, `*_WMCommand`, `*DlgProc`).
  3. State marshalling helpers (`DEVNAMES`, `DEVMODE`, conversion helpers).
  4. Page preview path (`pagesetup_change_preview` + `PRINTDLG_PagePaintProc` + hooks).
- High-value validation targets for future research/tests:
  - Return-default flows (`PD_RETURNDEFAULT`, `PSD_RETURNDEFAULT`).
  - A/W parity in combo/setup behavior.
  - Hook callback sequencing.
  - Error-path handle cleanup and lock-count stability.

