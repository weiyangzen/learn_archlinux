# Research: sources/gaming/wine/dlls/wineps.drv/wineps.drv.spec

Source group: `group-019756-06dbc77701ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wineps.drv/type1afm.c`
- **Purpose:** Parses Type 1 AFM files and builds Wine `AFM`/`AFMMETRICS` objects for PostScript font metrics, then registers them into `PSDRV_AFMFontList`.
- **Key symbols/config:**
  - Line/key parsers: `ReadLine`, `FindLine`, `ReadFloat`, `ReadInt`, `ReadString`, `ReadStringW`, `ReadBBox`.
  - Semantic parsers: `ReadWeight`, `ReadFixedPitch`, `ParseW`, `ParseB`, `ParseN`, `ParseCharMetrics`.
  - Encoding/metrics logic: `IsWinANSI`, `Unicodify`, `ReadCharMetrics`.
  - Entry points: `ReadAFMDir`, `ReadAFMFile`, `PSDRV_GetType1Metrics`.
  - Config source: registry `HKCU\Software\Wine\Fonts\AFMPath` (colon-separated dirs).
- **Dependencies:**
  - Wine globals/helpers: `PSDRV_Heap`, `PSDRV_AddAFMtoList`, `PSDRV_CalcAvgCharWidth`, `PSDRV_AGLbyName`.
  - Win32/Wine APIs: registry (`Reg*`), Unicode conversion (`MultiByteToWideChar`), file enumeration (`_wfindfirst/_wfindnext`).
- **Integration role:** Supplies builtin Type 1 font metrics used later by text/layout and font selection paths in `wineps.drv`.
- **Risks/edge cases:**
  - Parser treats many content errors as non-fatal and silently drops fonts/metrics; may hide malformed AFM issues.
  - `FindLine` depends on caller starting at line boundary (documented infinite-loop risk if violated).
  - `BuildAFM` uses `if (retval == FALSE || metrics == FALSE)`; pointer-vs-boolean check is suspicious and worth audit.
  - `AFMPath` splitting on `:` can conflict with unusual path forms.
- **Study notes:** Focus on fatal vs non-fatal contract (return value vs `found`/NULL outputs), and on glyph-name-to-Unicode mapping fallback behavior (`FIXME unsupported glyph name`).

### `sources/gaming/wine/dlls/wineps.drv/type42.c`
- **Purpose:** Implements Type42 (embedded TrueType in PostScript) download path: emits font header/tables, then incremental glyph downloads.
- **Key symbols/config:**
  - Table model: `OTTable`, `tables_templ` (`cvt `, `fpgm`, `glyf`, `loca`, `head`, `maxp`, etc.).
  - Core state: `TYPE42` (`glyph_sent`, `glyf_blocks`, table indices).
  - Core functions: `LoadTable`, `get_glyf_pos`, `T42_download_header`, `T42_download_glyph`, `T42_free`.
  - Composite glyph flags: `MORE_COMPONENTS`, `WE_HAVE_A_SCALE`, etc.
- **Dependencies:**
  - GDI font access: `GetFontData`.
  - Spooling/output: `PSDRV_WriteSpool`.
  - Glyph naming: `get_glyph_name`.
  - Locale formatting: `_sprintf_l(..., c_locale, ...)`.
- **Integration role:** Used when printer/device path prefers Type42 over Type1; streams only needed glyph data to PostScript output.
- **Risks/edge cases:**
  - No explicit checks for some allocation/realloc failures (`HeapReAlloc` paths can null-deref on OOM).
  - Recursive composite glyph handling can recurse deeply on pathological fonts.
  - Assumes font table integrity; limited bounds validation while walking composite glyph data.
  - Fallback behavior: if required tables too large/invalid, returns `NULL` to trigger Type1 fallback.
- **Study notes:** Understand `glyf_blocks` chunking strategy (PostScript string limits/legacy RIP compatibility via extra byte writes `"00>\n"`).

### `sources/gaming/wine/dlls/wineps.drv/unixlib.c`
- **Purpose:** Unix-side GDI driver implementation for `wineps.drv`: DC lifecycle, device caps, devmode merge, font enumeration/selection, builtin font metrics, escape handling, and NTF font import.
- **Key symbols/config:**
  - Driver object: `PSDRV_PDEVICE`.
  - GDI hooks table: `psdrv_funcs` (`pCreateDC`, `pSelectFont`, `pGetCharWidth`, etc.).
  - Devmode processing: `merge_devmodes`, `update_dev_caps`, `reset_dc`.
  - Font pipeline: `add_ntf_fonts`, `map_glyph_to_unicode`, `select_font`, `select_builtin_font`, `uv_metrics`.
  - Unix call entrypoints: `import_ntf`, `open_dc`, `free_printer_info`; exported via `__wine_unix_call_funcs` (+ wow64 variants).
- **Dependencies:**
  - Wine internals: `NtGdi*`, `wine/gdi_driver.h`, `IFIMETRICS`, list utilities.
  - Shared structs/constants from `unixlib.h`.
  - NTF format structures from `ntf.h`.
- **Integration role:** Main runtime glue between printer devmode/font metadata and actual GDI print rendering behavior.
- **Risks/edge cases:**
  - Many `ExtEscape` operations are stubbed (`FIXME`), so app compatibility may vary.
  - NTF parsing is defensive but complex; malformed inputs can still be a hotspot.
  - Builtin font fallback heuristics (Arial→Helvetica, etc.) may not match user expectations.
  - `UNICODE_STRING` length initialization in `open_dc` is worth verifying against expected units.
- **Study notes:** Best reading order: `create_physdev` → `merge_devmodes`/`update_dev_caps` → `select_font`/builtin paths → width/extent metric functions.

### `sources/gaming/wine/dlls/wineps.drv/unixlib.h`
- **Purpose:** Shared ABI/header for Unix-call interface and printer-driver data layout used by `wineps.drv`.
- **Key symbols/config:**
  - Custom escapes: `PSDRV_CHECK_WCHAR`, `PSDRV_GET_BUILTIN_FONT_INFO`.
  - Packed devmode extension: `PSDRV_DEVMODE` plus variable `data[]` segments.
  - Data model structs: `input_slot`, `resolution`, `page_size`, `font_sub`, `installed_font`, `font_info`.
  - Unix call contract: `enum wineps_funcs`, `import_ntf_params`, `open_dc_params`.
- **Dependencies:** `ntuser.h`, `wine/unixlib.h`, Win32 types (`DEVMODEW`, `HDC`, `SIZE`, etc.).
- **Integration role:** Contract boundary between PE-side and Unix-side driver code; structure offsets/order are critical.
- **Risks/edge cases:** `BYTE data[1]` flexible-tail style requires strict producer/consumer agreement; any mismatch in segment ordering/count fields breaks parsing.
- **Study notes:** Keep this file synchronized with all code computing offsets into `PSDRV_DEVMODE::data`.

### `sources/gaming/wine/dlls/wineps.drv/vertical.c`
- **Purpose:** Generated lookup table for Unicode Vertical Orientation properties.
- **Key symbols/config:**
  - `vertical_orientation_table[1294]` with multi-level offset/value encoding.
  - Header indicates source: Unicode `VerticalOrientation.txt` (UCD 17.0.0), generated file, do not edit.
- **Dependencies:** Minimal (`windef.h` types); consumed by other text-layout code in driver.
- **Integration role:** Fast runtime classification for vertical text orientation behavior.
- **Risks/edge cases:** Regeneration/version drift risk if Unicode data updates but table is stale.
- **Study notes:** Treat as data artifact; inspect generator/upstream logic rather than hand-editing this table.

### `sources/gaming/wine/dlls/wineps.drv/wineps.drv.spec`
- **Purpose:** Export specification for `wineps.drv` entrypoints and calling conventions.
- **Key symbols/config:**
  - Driver open: `wine_driver_open_dc` → `PSDRV_open_printer_dc`.
  - Registration: private `DllRegisterServer`.
  - Printer config exports: `DrvDeviceCapabilities`, `DrvDocumentPropertySheets`.
  - Print processor exports: `EnumPrintProcessorDatatypesW`, `OpenPrintProcessor`, `PrintDocumentOnPrintProcessor`, `ControlPrintProcessor`, `ClosePrintProcessor`.
- **Dependencies:** Wine spec build system and corresponding C implementations.
- **Integration role:** Defines external ABI surface visible to spooler/driver infrastructure.
- **Risks/edge cases:** Signature/calling-convention drift between `.spec` and implementation is a hard break.
- **Study notes:** Cross-check each symbol against implementation and tests whenever touching export signatures.

### `sources/gaming/wine/dlls/wineps.drv/wineps.rc`
- **Purpose:** Resource script for printer UI dialog and localized strings.
- **Key symbols/config:**
  - `PAPER` dialog layout: paper size list, orientation radio buttons, duplex/quality/tray combos.
  - String resource: `IDS_DPI` with msgctxt markup.
  - Uses IDs from `psdlg.h`.
- **Dependencies:** Resource compiler, `psdlg.h`, translation tooling (`#pragma makedep po`).
- **Integration role:** Provides user-facing print preference UI for Paper settings.
- **Risks/edge cases:** Hardcoded geometry/font may not scale well on high-DPI/localized text expansion.
- **Study notes:** Any control ID change must stay aligned with dialog-handling code and resource headers.

