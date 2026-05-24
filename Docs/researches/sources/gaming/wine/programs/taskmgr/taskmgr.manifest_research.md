# Research: sources/gaming/wine/programs/taskmgr/taskmgr.manifest

Source group: `group-020432-5279489ccd41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/taskmgr/taskmgr.ico`
- **Purpose:** Primary Task Manager application icon bundle.
- **Important symbols/config:** ICO container holds multiple image variants (observably 16x16/32x32/48x48 and a PNG-compressed large image block), with mixed bit depths (4/8/32-bit entries visible in header bytes).
- **Dependencies:** Loaded via resource script as `IDI_TASKMANAGER`.
- **Integration role:** Provides the executable/window identity icon across shell/taskbar/title contexts depending on requested size/depth.
- **Risks:** Asset drift versus `taskmgr.svg`; binary format is hard to diff/review; large embedded PNG and palette variants can become inconsistent.
- **Study notes:** If icon updates are needed, verify all sizes and alpha/mask behavior, not just one rendered size.

### `sources/gaming/wine/programs/taskmgr/taskmgr.manifest`
- **Purpose:** Win32 side-by-side/visual-style and DPI behavior manifest.
- **Important symbols/config:**  
  - `assemblyIdentity name="Wine.Taskmgr" version="0.0.0.0"`  
  - `dependency` on `Microsoft.Windows.Common-Controls` `6.0.0.0`  
  - `dpiAware` set to `true`.
- **Dependencies:** Windows activation context loader; common-controls v6 runtime.
- **Integration role:** Enables themed controls and declares DPI awareness for the process.
- **Risks:** `dpiAware=true` is system-DPI-era behavior; per-monitor DPI behavior is not declared here.
- **Study notes:** Compare runtime scaling issues against dialog/layout definitions in `taskmgr.rc`.

### `sources/gaming/wine/programs/taskmgr/taskmgr.rc`
- **Purpose:** Central resource definition for menus, strings, dialogs, icons, bitmaps, and manifest embedding.
- **Important symbols/config:**  
  - Menu trees: `IDR_TASKMANAGER`, context menus, tray popup, process/app page menus.  
  - Dialogs: main tabbed window and pages (`IDD_TASKMGR_DIALOG`, `IDD_APPLICATION_PAGE`, `IDD_PROCESS_PAGE`, `IDD_PERFORMANCE_PAGE`, affinity/columns/debug dialogs).  
  - String tables for UI labels/tooltips/warnings/status format strings.  
  - Embedded resources: `RT_MANIFEST`, `IDI_TASKMANAGER`, `IDI_WINDOW`, `IDI_WINDOWSM`, `IDB_TRAYMASK`, `IDB_TRAYICON`.  
  - `#pragma makedep po` and `@makedep` hints for build dependency tracking/localization.
- **Dependencies:** `resource.h` IDs, runtime command handlers in C sources, bitmap/icon assets, manifest file.
- **Integration role:** Defines most visible UI structure and text, and binds symbolic IDs used by message handlers.
- **Risks:** ID mismatch with code can silently break commands; hardcoded dialog sizes/fonts may scale poorly; strings include legacy concepts (e.g., 16-bit tasks).
- **Study notes:** For behavioral tracing, map each menu/control ID to its `WM_COMMAND`/dialog proc handler in source files.

### `sources/gaming/wine/programs/taskmgr/taskmgr.svg`
- **Purpose:** Editable source artwork for Task Manager icon family.
- **Important symbols/config:** Inkscape-authored SVG with extensive `defs` (gradients/filters) plus embedded PNG image layers for size variants (`icon:16-*`, `icon:32-*`, `icon:48-*`, etc.) and vector groups.
- **Dependencies:** Inkscape/SVG toolchain for editing/export.
- **Integration role:** Design-time source likely used to generate/update `.ico` assets.
- **Risks:** Very large, duplicated gradient/filter definitions and embedded rasters increase maintenance overhead; generated/exported outputs can diverge from shipped `.ico`.
- **Study notes:** Treat as source-of-truth candidate only if build/update process is documented; otherwise current runtime truth is the compiled resource icons.

### `sources/gaming/wine/programs/taskmgr/trayicon.bmp`
- **Purpose:** Base color bitmap used for tray CPU-usage icon rendering.
- **Important symbols/config:** 16x16, 4bpp bitmap; contains static frame/background pixels where dynamic usage bars are overpainted.
- **Dependencies:** Loaded by `TrayIcon_GetProcessorUsageIcon()` via `IDB_TRAYICON`.
- **Integration role:** Color plane for tray icon generated at runtime.
- **Risks:** 4bpp palette constraints can limit visual fidelity on modern shells; modifying layout affects runtime bar overlay geometry.
- **Study notes:** Keep bar draw rectangle (`x=3..13`, y from `12-nLinesToDraw`) aligned with this bitmap’s intended chart area.

### `sources/gaming/wine/programs/taskmgr/trayicon.c`
- **Purpose:** Runtime tray icon creation, add/remove/update shell notification icon.
- **Important symbols/config:**  
  - `TrayIcon_GetProcessorUsageIcon()` builds icon from `IDB_TRAYICON` + `IDB_TRAYMASK`, fills green usage bars from `PerfDataGetProcessorUsage()`.  
  - Bar scaling: `nLinesToDraw = (ProcessorUsage + (ProcessorUsage / 10)) / 11` (maps 0–100 to ~0–10/11 rows).  
  - Shell operations: `Shell_NotifyIconW` with `NIM_ADD`, `NIM_DELETE`, `NIM_MODIFY`.  
  - Tooltip format from `IDS_STATUS_BAR_CPU_USAGE`; callback `WM_ONTRAYICON`.
- **Dependencies:** `taskmgr.h` globals (`hInst`, `hMainWnd`), `perfdata.h`, resource IDs/strings/bitmaps, Win32 GDI/Shell APIs.
- **Integration role:** Bridges performance sampling to user-visible tray telemetry and interaction entry-point.
- **Risks:** Frequent icon regeneration may be GDI-heavy; scaling formula is non-obvious; tooltip uses `wsprintfW` formatting assumptions; fixed green color is not theme-aware.
- **Study notes:** If modernizing, review update cadence and consider caching/reusing icon resources per usage bucket.

### `sources/gaming/wine/programs/taskmgr/traymask.bmp`
- **Purpose:** Transparency mask bitmap paired with tray color bitmap.
- **Important symbols/config:** 16x16, 4bpp mask resource used as `hbmMask` in `ICONINFO`.
- **Dependencies:** Loaded by `TrayIcon_GetProcessorUsageIcon()` via `IDB_TRAYMASK`.
- **Integration role:** Defines transparent/opaque regions for final tray icon compositing.
- **Risks:** Mask/color mismatch causes visual artifacts (halo/inverted edges).
- **Study notes:** Any edit to `trayicon.bmp` usually requires synchronized mask verification.

### `sources/gaming/wine/programs/taskmgr/window.ico`
- **Purpose:** Auxiliary window icon resource (likely for task/window list contexts).
- **Important symbols/config:** Single 32x32-style ICO entry with paletted data.
- **Dependencies:** Bound in `.rc` as `IDI_WINDOW`.
- **Integration role:** Used where a generic window glyph is needed distinct from app icon.
- **Risks:** Single-size legacy icon may look blurry when scaled.
- **Study notes:** Check call sites for `IDI_WINDOW` to confirm exact UI surface usage.

### `sources/gaming/wine/programs/taskmgr/windowsm.ico`
- **Purpose:** Small auxiliary window icon variant.
- **Important symbols/config:** Single 16x16-style ICO entry.
- **Dependencies:** Bound in `.rc` as `IDI_WINDOWSM`.
- **Integration role:** Small-icon companion to `IDI_WINDOW`, likely for list/small-view usage.
- **Risks:** Separate maintenance from `window.ico` can cause inconsistent visual language.
- **Study notes:** Verify both `IDI_WINDOW` and `IDI_WINDOWSM` are updated together during icon refreshes.

