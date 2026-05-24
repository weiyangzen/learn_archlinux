# Research: sources/gaming/wine/programs/wordpad/wordpad.manifest

Source group: `group-020467-fa000c3dfb4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/wordpad/Makefile.in`
- **Purpose:** Build definition for `wordpad.exe` in Wine’s build system.
- **Key config/symbols:** `MODULE = wordpad.exe`, `IMPORTS` (`comdlg32`, `ole32`, `shell32`, `user32`, `gdi32`, `advapi32`, `comctl32`, `uuid`), `EXTRADLLFLAGS = -mwindows`, `SOURCES` list (C, RC, SVG assets).
- **Dependencies:** Links against Win32 UI/printing/OLE/common-controls stacks; resource compilation depends on listed art files.
- **Integration role:** Top-level wiring that binds code modules (`wordpad.c`, `print.c`, `registry.c`, `olecallback.c`) and resources into the final PE.
- **Risks:** Asset list includes SVG while `.rc` binds BMP/ICO/CUR; possible source/runtime asset drift if SVGs are edited without regenerating bitmaps.
- **Study notes:** Start here to map module boundaries and external DLL surface.

## `sources/gaming/wine/programs/wordpad/formatbar.bmp`
- **Purpose:** Binary bitmap strip used by the format toolbar resource (`IDB_FORMATBAR`).
- **Important data:** Raw BMP blob (not human-maintainable), likely icon cells matching format commands (bold/italic/underline/alignment/list).
- **Dependencies:** Loaded via `wordpad.rc`, consumed by toolbar creation in `wordpad.c` (`CreateToolbarEx(..., IDB_FORMATBAR, ...)`).
- **Integration role:** Runtime toolbar glyphs for format commands.
- **Risks:** Binary-only maintenance; easy to desync from `formatbar.svg`.
- **Study notes:** Treat as generated/asset artifact; review `formatbar.svg` for editable source intent.

## `sources/gaming/wine/programs/wordpad/formatbar.svg`
- **Purpose:** Editable vector/source asset for format toolbar imagery.
- **Important symbols/config:** `<svg id="bitmap:128-32" width="128" height="16">`; embedded PNG fragments and vector primitives for list/alignment-style icons.
- **Dependencies:** Not directly loaded at runtime by `.rc`; likely upstream authoring source for BMP generation.
- **Integration role:** Design-source counterpart to `formatbar.bmp`.
- **Risks:** Contains embedded base64 rasters plus vector overlays, so partial edits can be confusing; not authoritative at runtime unless conversion step is run.
- **Study notes:** Use this to understand icon semantics and update workflow before touching BMP.

## `sources/gaming/wine/programs/wordpad/olecallback.c`
- **Purpose:** Implements `IRichEditOleCallback` for RichEdit OLE embedding behavior.
- **Important symbols/config:** `IRichEditOleCallbackImpl`, global singleton `olecallback`, vtable `olecallbackVtbl`, `setup_richedit_olecallback(HWND)`.
- **Dependencies:** `richedit.h`, `richole.h`, `ole2.h`; runtime IDs from `wordpad.h` (`IDM_POPUP`).
- **Integration role:** Attached via `EM_SETOLECALLBACK` in `setup_richedit_olecallback`; enables object storage allocation (`GetNewStorage`) and context menu handling.
- **Risks:** Many methods are permissive stubs (`S_OK`) or `E_NOTIMPL`; `GetInPlaceContext` returns `E_INVALIDARG`; callback is installed even if `StgCreateDocfile` fails; menu handle lifetime is minimalistic.
- **Study notes:** If OLE paste/embed issues appear, this file is first stop; verify storage creation and callback error paths.

## `sources/gaming/wine/programs/wordpad/print.c`
- **Purpose:** Printing, page setup, ruler rendering, and print preview subsystem.
- **Important symbols/config:** Global `devMode`, `devNames`, `margins`, `preview` (`previewinfo`); unit conversion helpers; preview window proc (`preview_proc`) and command handler (`preview_command`).
- **Dependencies:** RichEdit pagination (`EM_FORMATRANGE`), common dialogs (`PrintDlgW`, `PageSetupDlgW`, `GetSaveFileNameW`), rebar/buttons/status UI, registry helpers.
- **Integration role:** Called by main command flow (`ID_PRINT`, `ID_PRINT_QUICK`, `ID_PREVIEW`, `ID_PRINTSETUP`), also drives ruler updates and wrap-to-printer target device.
- **Risks:** Heavy global mutable state; preview memory/DC ownership is complex; possible subtle page-range logic pitfalls; device handles and global print structs rely on careful lifecycle discipline.
- **Study notes:** Trace `init_preview -> preview_proc(WM_CREATE) -> update_preview -> print_preview` for rendering flow; trace `target_device()` for word-wrap behavior coupling.

## `sources/gaming/wine/programs/wordpad/registry.c`
- **Purpose:** Persist/restore WordPad settings and recent-file state under HKCU.
- **Important symbols/config:** Registry root path `Software\Microsoft\Windows\CurrentVersion\Applets\Wordpad\`; functions for options, format opts, margins/preview pages delegation, MRU list formatting/truncation.
- **Dependencies:** Win32 registry APIs, shell path lookup (`SHGetFolderPathW`), menu APIs, shared constants/types from `wordpad.h`, `file_basename()` from `wordpad.c`.
- **Integration role:** Startup restore (`registry_read_*`) and shutdown save (`registry_set_*`) for window geometry, maximized state, bars/wrap mode, page settings, MRU menu items.
- **Risks:** Stateful menu-item-data pointer usage for MRU; truncation logic mutates buffers in place; stale registry entries are not aggressively cleaned.
- **Study notes:** Good file for understanding user-visible persistence contracts and default fallback values.

## `sources/gaming/wine/programs/wordpad/toolbar.bmp`
- **Purpose:** Binary bitmap strip for main toolbar resource (`IDB_TOOLBAR`).
- **Important data:** Raw BMP asset referenced by `.rc`; runtime icons correspond to file/edit/print/find actions.
- **Dependencies:** Loaded by toolbar creation in `wordpad.c`.
- **Integration role:** Visual command affordance for primary toolbar.
- **Risks:** Binary-edit friction and potential mismatch with `toolbar.svg`.
- **Study notes:** Modify via SVG/source pipeline, not direct hex edits.

## `sources/gaming/wine/programs/wordpad/toolbar.svg`
- **Purpose:** Editable vector/source representation of toolbar art.
- **Important symbols/config:** `<svg id="bitmap:16-32" width="16" height="16">` with embedded PNG payload.
- **Dependencies:** Authoring-time artifact; `.rc` still uses BMP at runtime.
- **Integration role:** Source-of-truth candidate for regenerating `toolbar.bmp`.
- **Risks:** Single embedded raster in SVG limits true vector editability; runtime may ignore SVG changes.
- **Study notes:** Confirm actual asset generation path before icon refresh work.

## `sources/gaming/wine/programs/wordpad/wordpad.c`
- **Purpose:** Main application logic: window lifecycle, command routing, file I/O, formatting, dialogs, toolbars/rebar/statusbar, find/replace, preview handoff.
- **Important symbols/config:** Globals (`hMainWnd`, `hEditorWnd`, `fileFormat`, `wordWrap[]`, `barState[]`), `WndProc`, `OnCreate/OnCommand/OnNotify/OnSize`, stream callbacks, font list model (`font_array`), many dialog procs.
- **Dependencies:** RichEdit control APIs, common controls/dialogs, shell/about, drag-drop, printing/registry/OLE callback modules.
- **Integration role:** Central orchestrator connecting UI resources (`wordpad.rc`), runtime settings (`registry.c`), printing (`print.c`), and OLE behavior (`olecallback.c`).
- **Risks:** Large monolithic command handler with extensive global state; many manual buffer and message-path interactions; behavior coupling across format mode, wrap mode, and toolbar visibility.
- **Study notes:** Read in passes: startup (`WinMain`/`OnCreate`), file flow (`DoOpenFile`/`DoSaveFile`), formatting commands, then preview/print transitions.

## `sources/gaming/wine/programs/wordpad/wordpad.h`
- **Purpose:** Shared constants, resource IDs, and cross-module function declarations.
- **Important symbols/config:** Command IDs (`ID_*`), control IDs (`IDC_*`), dialog/menu/resource IDs, string IDs, band IDs, wrapping constants, unit constants (`TWIPS_PER_INCH`, `CENTMM_PER_INCH`).
- **Dependencies:** Included by C modules and `.rc`; anchors message/resource contract.
- **Integration role:** ABI-like glue between code and resources; keeps command dispatch and resource binding coherent.
- **Risks:** ID collisions are possible if modified carelessly; this file is high blast-radius.
- **Study notes:** Keep this open while tracing `WM_COMMAND` and resource scripts.

## `sources/gaming/wine/programs/wordpad/wordpad.ico`
- **Purpose:** Application icon bundle (multi-size/multi-depth, includes PNG chunks).
- **Important data:** Binary ICO with several resolutions/bit depths for shell/window/taskbar representation.
- **Dependencies:** Bound in `.rc` as `IDI_WORDPAD`.
- **Integration role:** Branding and shell identity for the executable.
- **Risks:** Binary-only editing complexity; easy to regress legacy size variants if replaced improperly.
- **Study notes:** Preserve full size matrix when updating icon assets.

## `sources/gaming/wine/programs/wordpad/wordpad.manifest`
- **Purpose:** PE manifest for visual styles and DPI behavior.
- **Important symbols/config:** Common Controls dependency (`Microsoft.Windows.Common-Controls` v6), `<dpiAware>true</dpiAware>`.
- **Dependencies:** Loaded as RT_MANIFEST via `.rc`.
- **Integration role:** Enables themed controls and opts process into DPI awareness.
- **Risks:** `dpiAware=true` is system-DPI aware, not per-monitor-v2; mixed manual sizing code may still have high-DPI edge cases.
- **Study notes:** Relevant when diagnosing scaling/layout issues in toolbar/ruler/preview.

## `sources/gaming/wine/programs/wordpad/wordpad.rc`
- **Purpose:** Full resource script: menus, popup menus, strings, dialogs, accelerators, and binary resource bindings.
- **Important symbols/config:** `IDM_MAINMENU`, `IDM_POPUP`, `IDM_COLOR_POPUP`, dialog templates (`IDD_*`), string tables, `MAINACCELTABLE`, resource includes (`BITMAP`, `ICON`, `CURSOR`, `RT_MANIFEST`).
- **Dependencies:** `wordpad.h` IDs; consumed extensively by `wordpad.c` and `print.c`.
- **Integration role:** Defines nearly all user-visible text and command wiring presented by UI.
- **Risks:** Accelerator/menu ID mismatch can silently break commands; hardcoded dialog metrics/fonts can be fragile under DPI/localization.
- **Study notes:** Cross-check `WM_COMMAND` handling in `wordpad.c` against menu/accelerator IDs here for behavior audits.

