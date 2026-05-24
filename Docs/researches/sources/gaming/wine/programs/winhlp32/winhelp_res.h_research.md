# Research: sources/gaming/wine/programs/winhlp32/winhelp_res.h

Source group: `group-020461-4b86304d935c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/winhlp32/winhelp.ico`

- **Purpose:** Compiled Windows icon resource used by `winhlp32` (`IDI_WINHELP` in RC).
- **Important symbols/config:** Multi-image ICO container with multiple size/depth variants (e.g., 16/32/48 px and different bit depths), plus alpha-capable entries.
- **Dependencies:** Consumed by the Windows resource compiler via `ICON winhelp.ico`; no code-level symbols inside this file.
- **Integration role:** Runtime app/window icon source for Wine Help UI and shell presentation.
- **Risks:** Binary-only asset is hard to diff/review; easy for source/design drift against `winhelp.svg`; accidental loss of a size/depth variant can degrade icon quality on some systems.
- **Study notes:** Treat as generated artifact; when updating visuals, verify all target resolutions remain present and rendered correctly.

## FILE: `sources/gaming/wine/programs/winhlp32/winhelp.svg`

- **Purpose:** Editable master artwork for WinHelp icon set (Inkscape SVG).
- **Important symbols/config:** Large `<defs>` block with gradients/filters, multiple icon layers/groups, and embedded base64 PNG previews (`icon:16-*`, `icon:32-*`, `icon:48-*`, etc.), plus vector groups for higher-res composition.
- **Dependencies:** Inkscape-style metadata/namespaces and SVG rendering features (gradients, filters, transforms, embedded images).
- **Integration role:** Design/source asset likely used to regenerate `winhelp.ico` and maintain consistent icon variants.
- **Risks:** File is complex and verbose (many duplicated gradient defs/ids), making manual edits error-prone; embedded raster snapshots can go stale relative to vector geometry.
- **Study notes:** Prefer editing in Inkscape, then regenerate ICO deterministically; keep a clear “source-of-truth” workflow to avoid SVG/ICO mismatch.

## FILE: `sources/gaming/wine/programs/winhlp32/winhelp_res.h`

- **Purpose:** Central numeric ID header for WinHelp resources (menus, strings, dialogs, icon, accelerator tables).
- **Important symbols/config:**  
  - Menu command IDs: `MNID_*` (`FILE`, `EDIT`, `BKMK`, `OPTS`, `HELP`, context menu variants).  
  - Resource IDs: `MAIN_MENU`, `CONTEXT_MENU`, `MAIN_ACCEL`, `IDI_WINHELP`.  
  - String IDs: `STID_*` (UI labels/errors).  
  - Dialog/control IDs: `IDD_INDEX`, `IDC_INDEXLIST`, `IDD_SEARCH`.
- **Dependencies:** Includes `<windef.h>` and `<winuser.h>` for Win32 resource/ID context.
- **Integration role:** Shared contract between `.rc` definitions and C message/command handlers (e.g., `WM_COMMAND`, `LoadString`, `DialogBox`).
- **Risks:** ID collisions or header/RC divergence can silently misroute commands or load wrong strings/resources.
- **Study notes:** Keep this file authoritative for IDs; changes should be coordinated with both resource scripts and command-handling code.

## FILE: `sources/gaming/wine/programs/winhlp32/winhlp32.rc`

- **Purpose:** Resource script defining WinHelp UI resources: menus, context menu, strings, dialogs, accelerator, icon binding.
- **Important symbols/config:**  
  - `MAIN_MENU` with File/Edit/Bookmark/Options/Help command mapping.  
  - `CONTEXT_MENU` with annotation/copy/print/font-size entries.  
  - `STRINGTABLE` entries keyed by `STID_*` for labels/errors/status text.  
  - Dialogs `IDD_INDEX` (listbox) and `IDD_SEARCH` (placeholder text).  
  - `MAIN_ACCEL` mapping `F1` to `MNID_HELP_HELPON`.  
  - Icon resource: `IDI_WINHELP ICON winhelp.ico`.  
  - Language blocks (`LANG_ENGLISH` then `LANG_NEUTRAL`) and `#pragma makedep po`.
- **Dependencies:** `winhelp_res.h` IDs; resource compiler; referenced `winhelp.ico`.
- **Integration role:** Defines the UI/UX surface that runtime code consumes through resource loading and command dispatch.
- **Risks:**  
  - Several features are placeholders (“Not yet implemented”), so menu affordances may exceed functionality.  
  - English-only string definitions in this file imply localization burden elsewhere.  
  - Menu IDs must stay in sync with handlers; mismatch causes dead menu actions.
- **Study notes:** Verify command coverage in code for every `MNID_*`; keep string/dialog updates synchronized with header IDs and translation pipeline.

