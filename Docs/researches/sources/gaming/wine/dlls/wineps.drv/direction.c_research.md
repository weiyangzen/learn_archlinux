# Research: sources/gaming/wine/dlls/wineps.drv/direction.c

Source group: `group-019753-127c33f9810a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wineps.drv/direction.c`
- **Purpose:** Auto-generated Unicode BiDi classification data blob (`bidi_direction_table[5862]`) for fast direction lookup.
- **Important symbols/config:** Single exported constant table; comments show a multi-level compressed layout (`level 1 offsets`, `level 2 offsets`, `level 3 offsets`, `values`).
- **Dependencies:** Only `windef.h` for basic Win32 types.
- **Integration role:** Data-only module likely consumed by a separate lookup routine in `wineps.drv` text handling to classify codepoints into BiDi classes during text output.
- **Risks:** Regeneration-sensitive; manual edits are explicitly forbidden. Any Unicode/BiDi version drift must be fixed in the generator, not here.
- **Study notes:** Treat as generated artifact; focus review effort on the code that indexes this table, not the literal contents.

### `sources/gaming/wine/dlls/wineps.drv/download.c`
- **Purpose:** Implements downloadable-font flow for PostScript output (font naming, font cache/list management, glyph naming, glyph download, and cleanup).
- **Important symbols/config:**
  - `MS_MAKE_TAG`, `GET_BE_WORD`, `GET_BE_DWORD`: helpers for TrueType/OpenType big-endian table parsing.
  - `get_download_name()`: derives PostScript font name from `name` table (prefers Mac/Windows name ID 6), sanitizes reserved chars, adds `"_vert"` suffix for vertical mode.
  - `get_bbox()`, `calc_ppem_for_height()`: derive font metrics directly from `head`, `OS/2`, `hhea` tables.
  - `is_fake_italic()`: detects synthetic italic (`tmItalic` set but `head.macStyle` italic bit clear).
  - `PSDRV_WriteSetDownloadFont()`: central path that sets transform-aware font matrix, allocates `DOWNLOAD`, chooses Type42 vs Type1 header generation, primes `.notdef` for Type42.
  - Glyph naming: `get_glyph_name()` parses `post` table (format 1 and 2), falls back to `g%04x`.
  - `PSDRV_WriteDownloadGlyphShow()`: downloads glyph then emits show command.
  - `PSDRV_EmptyDownloadList()`: frees downloaded fonts and optionally emits `undefinefont`.
- **Dependencies:** GDI APIs (`GetFontData`, `GetOutlineTextMetricsA`, `GetTransform`, `GetGraphicsMode`, `GetObjectW`, `GetTextMetricsW`), heap APIs, and internal Type1/Type42/PS writer helpers.
- **Integration role:** Bridge between Windows font objects and printer-resident PostScript fonts; critical for non-builtin font rendering.
- **Risks:**
  - `WideCharToMultiByte(..., 1252, ...)` can lose non-CP1252 PostScript names.
  - Name-table parsing trusts internal structure after size fetch; many paths are guarded, but malformed fonts remain a complexity hotspot.
  - Font cache policy is simplistic (`<=2` fonts), potentially causing churn on multi-font pages.
  - Uses magic transform selector `0x204` (world->device) and compatibility-mode adjustments that are easy to regress.
- **Study notes:** If debugging wrong glyphs or missing text, inspect `post` table parsing and Type42/Type1 fallback behavior first.

### `sources/gaming/wine/dlls/wineps.drv/driver.c`
- **Purpose:** Implements printer-driver exported configuration/capability surface: devmode merge logic, document property sheet UI, and `DrvDeviceCapabilities`.
- **Important symbols/config:**
  - Lookup helpers: `find_slot()`, `find_pagesize()`, `find_duplex()`.
  - `PSDRV_MergeDevmodes()`: selectively applies `dm2` fields into driver devmode with PPD validation.
  - UI handler: `PSDRV_PaperDlgProc()` manages paper/orientation/duplex/resolution/tray controls and applies changes.
  - Entry point: `DrvDocumentPropertySheets()` handles `DM_MODIFY`, `DM_PROMPT`, `DM_COPY`, `DM_UPDATE`.
  - Capability entry point: `DrvDeviceCapabilities()` maps many `DC_*` queries to PPD data.
- **Dependencies:** Win32 UI (`PROPSHEET`, dialog messages), GDI/DEVMODE structures, PPD model lists (`PageSizes`, `InputSlots`, `Duplexes`, `Resolutions`), printer info lookup.
- **Integration role:** Main control-plane layer between spooler/UI and PPD-backed driver internals.
- **Risks:**
  - Many `DC_*` cases are stubs (`FIXME`, often `-1`), which may affect app compatibility.
  - `DM_UPDATE` is not truly persisted (falls back to copy semantics).
  - Paper-size merge semantics intentionally mimic Windows quirks; easy to break if “cleaned up.”
  - Mixed ANSI/Wide dialog message calls require care around localization/encoding.
- **Study notes:** For user-facing printer setting bugs, start with `PSDRV_MergeDevmodes()` and the paper dialog state transitions (`PSM_CHANGED`, `PSN_APPLY`).

### `sources/gaming/wine/dlls/wineps.drv/encode.c`
- **Purpose:** Provides PostScript stream encoders: RunLength (`RLE_encode`) and ASCII85 (`ASCII85_encode`).
- **Important symbols/config:**
  - `RLE_encode()`: emits PostScript RLE packets (literal vs repeat runs), terminates with `128`.
  - `ASCII85_encode()`: encodes 4-byte groups to base-85, uses `'z'` shorthand for zero dword, handles tail bytes.
- **Dependencies:** Only C runtime headers and `psdrv.h`.
- **Integration role:** Utility layer for compact/print-friendly embedding of binary data (fonts/images/procedures) in PS output.
- **Risks:**
  - Caller must provision enough output buffer; functions do not enforce capacity.
  - Tail/edge cases are hand-rolled; regressions likely if refactoring without vector tests.
- **Study notes:** Good target for property-based tests (roundtrip encode/decode against reference implementations).

### `sources/gaming/wine/dlls/wineps.drv/escape.c`
- **Purpose:** Handles Escape/ExtEscape behaviors, raw spool writes, page lifecycle hooks, and path/clip escape handling.
- **Important symbols/config:**
  - `flush_spool()` / `write_spool()`: buffered write path over `WritePrinter`.
  - `PSDRV_ExtEscape()`: supports `POSTSCRIPT_DATA`, `PASSTHROUGH`, `POSTSCRIPT_PASSTHROUGH`, `POSTSCRIPT_IGNORE`, path and clip escapes.
  - `PSDRV_StartPage()` / `PSDRV_EndPage()`: transitions page state and emits begin/end PS plus font-download cleanup.
- **Dependencies:** Winspool (`WritePrinter`), GDI escape constants, internal PS writer and passthrough state helpers.
- **Integration role:** Escape-command gateway for apps emitting direct PostScript and for stateful page/spool coordination.
- **Risks:**
  - Passthrough path trusts embedded WORD length by design (Photoshop workaround); malformed input could desync expectations.
  - Partial path support (`RENDERMODE_*` and `CLIP_EXCLUSIVE` not fully implemented).
  - Buffering logic returns `SP_OUTOFDISK` on write failures regardless of root cause.
- **Study notes:** If raw PostScript jobs fail intermittently, inspect passthrough enter/leave and buffer flush boundaries around page transitions.

### `sources/gaming/wine/dlls/wineps.drv/font.c`
- **Purpose:** Font-selection and setfont dispatch shim for builtin vs downloadable fonts.
- **Important symbols/config:**
  - `PSDRV_SelectFont()`: probes builtin font availability via `ExtEscape(PSDRV_GET_BUILTIN_FONT_INFO)` and sets `ctx->font.fontloc`.
  - `PSDRV_SetFont()`: writes color, avoids redundant setfont via horizontal/vertical cache flags, dispatches to builtin or download path.
- **Dependencies:** GDI `ExtEscape`, internal writer functions (`PSDRV_WriteSetBuiltinFont`, `PSDRV_WriteSetDownloadFont`, `PSDRV_WriteSetColor`).
- **Integration role:** Thin decision layer connecting DC font selection to the correct PostScript emission strategy.
- **Risks:**
  - `assert(1)` in default branch is effectively a no-op; unexpected `fontloc` values only log error.
  - Return value from called setfont helpers is not propagated/checked consistently.
- **Study notes:** Minimal but central control point; useful breakpoint when diagnosing “wrong font path selected” issues.

