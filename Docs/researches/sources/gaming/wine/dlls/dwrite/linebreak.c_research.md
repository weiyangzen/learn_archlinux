# Research: sources/gaming/wine/dlls/dwrite/linebreak.c

Source group: `group-018805-987acc5003cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dwrite/linebreak.c`
- **Purpose:** Generated Unicode line-break property data table for DWrite text layout/analysis.
- **Important symbols/configuration:** `const unsigned short wine_linebreak_table[10515]`; comment states source is Unicode 17.0.0 `LineBreak.txt`; marked `DO NOT EDIT`.
- **Structure:** Multi-level compressed lookup layout (`level 1 offsets`, `level 2 offsets`, `level 3 offsets`, then `values`) to map code points to compact property codes.
- **Dependencies:** Only `windef.h` at compile time; runtime meaning depends on consumer code that interprets numeric property IDs.
- **Integration role:** Pure data module used by line-breaking logic elsewhere in `dwrite` (no behavior here, just lookup payload).
- **Risks:** Manual edits would desync with Unicode data and compression layout; numeric value semantics are opaque here, so misuse in consumers can silently break line breaking.
- **Study notes:** Track call sites of `wine_linebreak_table` and the enum/decoder for value codes to understand actual break-class behavior.

### `sources/gaming/wine/dlls/dwrite/main.c`
- **Purpose:** Core DWrite DLL implementation glue in Wine: process lifecycle, factory creation, COM vtables for multiple DWrite interface generations, and shared utilities (rendering params, localized strings, font collection/fontset wiring).
- **Important symbols/configuration:**
  - `DllMain`, `dwrite_module`, `shared_factory`, `DWriteCreateFactory`.
  - COM implementations: `struct renderingparams`, `struct localizedstrings`, `struct dwritefactory`, `IDWriteFontDownloadQueue`.
  - Factory vtables: `dwritefactoryvtbl` (normal) and `shareddwritefactoryvtbl` (shared singleton behavior).
  - System-font discovery via registry key `HKLM\Software\Microsoft\Windows NT\CurrentVersion\Fonts`.
- **Dependencies:**
  - Win32 APIs (`Reg*`, `MonitorFromPoint`, `CriticalSection`, COM patterns).
  - Wine internals (`dwrite_private.h`, `unixlib.h`, `UNIX_CALL`, many `create_*`/`get_*` helpers).
  - OpenType analysis/path utilities (`opentype_analyze_font`, `create_font_file`, `create_font_collection`, etc.).
- **Integration role:**
  - Entry point for client API use (`DWriteCreateFactory`).
  - Caches and exposes system/eudc collections, font sets, and font fallback.
  - Bridges Windows-side DWrite API to Wine internal/unix-backed services.
  - Hosts registration and lifetime of custom font loaders and cached font faces.
- **Risks / correctness gaps visible in this file:**
  - Several features are explicitly stubbed (`CreateHttpFontFileLoader`, `UnpackFontFile`, download queue listener/download methods), returning `E_NOTIMPL`.
  - `create_renderingparams()` validates gamma/contrast/geometry/gridfit but does not bounds-check `mode`; later `rendering_mode_from_mode1()` indexes an array by `mode`.
  - `clone_localizedstrings()` duplicates entries without checking per-entry `wcsdup()` failure, so partial allocation failure handling is weak.
  - Shared-factory refcount methods are intentionally nonstandard (`AddRef` returns `2`, `Release` returns `1`), so ownership is module-managed, not regular COM lifetime.
- **Study notes:**
  - For behavior tracing, start from `DWriteCreateFactory()` and follow `IDWriteFactory7` methods into helper constructors in `dwrite_private` implementations.
  - For font refresh semantics, focus on `create_system_fontset()` + registry timestamp check (`CompareFileTime`).
  - For thread safety, inspect all paths guarded by `factory->cs` (cache and system set operations).

### `sources/gaming/wine/dlls/dwrite/mirror.c`
- **Purpose:** Generated Unicode BiDi mirroring map used for character mirroring in right-to-left contexts.
- **Important symbols/configuration:** `const unsigned short wine_mirror_map[1428]`; generated from Unicode 17.0.0 `BidiMirroring.txt`; `DO NOT EDIT`.
- **Structure:** Compressed table with `level 1 offsets`, `level 2 offsets`, then `values`; values appear to be mirrored code points (or `0x0000` when no mirror mapping).
- **Dependencies:** `windef.h` only; mirror semantics are interpreted by higher-level bidi/text shaping code.
- **Integration role:** Data source for bidi mirroring decisions in DWrite text analysis/rendering pipeline.
- **Risks:** Regeneration/version drift can break RTL punctuation/math symbol rendering; direct manual edits are high-risk because lookup compression and value consistency are tightly coupled.
- **Study notes:** Inspect consumers of `wine_mirror_map` to confirm fallback behavior when entry is `0x0000` and how mirroring interacts with bidi levels.

