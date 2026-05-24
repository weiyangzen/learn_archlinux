# Research: sources/gaming/wine/dlls/shdoclc/Makefile.in

Source group: `group-019433-66ac9e7b396f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shdoclc/ERROR.HTM`
- **Purpose:** Minimal fallback error page titled “Page Load Error,” shown when a page cannot be loaded.
- **Important symbols/configuration:** `body onload` script reads `window.location.search`, strips leading `?`, runs `unescape(...)`, and writes into `<b id="err">`.
- **Dependencies:** Browser DOM APIs (`window.location`, `document.getElementById`, `innerHTML`), legacy JS `unescape`.
- **Integration role:** Packaged as an HTML resource by `shdoclc.rc` and likely used by Wine’s IE/MSHTML stack for navigation/load errors.
- **Risks:** Writes query-string content directly to `innerHTML` with no sanitization; this is an injection/XSS surface if attacker-controlled query text reaches this page.
- **Study notes:** Uses UTF-8 meta tag; default displayed error text is `Unknown` when no query is present.

## FILE: `sources/gaming/wine/dlls/shdoclc/Makefile.in`
- **Purpose:** Build definition for `shdoclc.dll`.
- **Important symbols/configuration:**  
  - `MODULE = shdoclc.dll`  
  - `EXTRADLLFLAGS = -Wb,--data-only` (resource/data-only DLL intent)  
  - `SOURCES = shdoclc.rc` (no C source listed).
- **Dependencies:** Wine build system + resource compiler toolchain.
- **Integration role:** Produces a resource-only module consumed by browser/UI components needing strings/menus/HTML resources.
- **Risks:** Any missing/incorrect resource IDs in `.rc`/headers break runtime lookups silently or with wrong UI text/menu behavior.
- **Study notes:** Strong indicator this DLL is localization/resource payload, not executable logic.

## FILE: `sources/gaming/wine/dlls/shdoclc/shdoclc.h`
- **Purpose:** Resource ID definitions shared by resource script(s).
- **Important symbols/configuration:**  
  - String IDs: `IDS_MESSAGE_BOX_TITLE`, `IDS_PRINT_HEADER_TEMPLATE`, `IDS_PRINT_FOOTER_TEMPLATE`  
  - Menu resource ID: `IDR_BROWSE_CONTEXT_MENU`  
  - Debug/command IDs: `IDM_TRACETAGS`, `IDM_RESOURCEFAILURES`, …, `_IDM_REFRESH`.
- **Dependencies:** Includes `windef.h` and `mshtmcid.h` (for many `IDM_*` command constants referenced in menus).
- **Integration role:** Bridges resource definitions in `.rc` with command routing expected by host components.
- **Risks:** ID mismatches/collisions can map menu items to wrong commands; underscore-prefixed `_IDM_REFRESH` indicates special handling that should be preserved.
- **Study notes:** Header mixes locally defined IDs with IDs sourced from `mshtmcid.h`, so both namespaces matter during maintenance.

## FILE: `sources/gaming/wine/dlls/shdoclc/shdoclc.rc`
- **Purpose:** Main resource script for `shdoclc.dll`: strings, print templates, context menus, and embedded error HTML.
- **Important symbols/configuration:**  
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`  
  - `STRINGTABLE` entries for IE title and print templates (`FIXME` notes missing `"of &P"` in header template).  
  - `IDR_BROWSE_CONTEXT_MENU MENU` with many popup variants (Default/Image/Control/Table/Anchor/Debug/Scrollbars, etc.).  
  - `ERROR.HTM HTML "ERROR.HTM"` plus `@makedep` comment.
- **Dependencies:** `#include "shdoclc.h"` and transitively `mshtmcid.h` command IDs; Wine resource compiler; external `ERROR.HTM` file.
- **Integration role:** Supplies UI text and right-click menu structure for browser/document contexts; debug menu exposes internal diagnostics commands.
- **Risks:**  
  - Large static menu definitions are brittle to ID drift.  
  - English-only language block here (localization handled elsewhere or absent).  
  - Embedded `ERROR.HTM` inherits its query-to-`innerHTML` injection risk.
- **Study notes:** The resource set closely mirrors legacy Internet Explorer context menus, suggesting compatibility-focused behavior rather than new UX design.

