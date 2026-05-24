# Research: sources/gaming/wine/dlls/gdi32/resource.h

Source group: `group-018844-e000c71c40a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gdi32/objects.c`

**Purpose**
- Core GDI object lifecycle and type plumbing in `gdi32`: handle validation/normalization, object creation wrappers, selection/deletion behavior, palette/bitmap/region helpers, and a few compatibility stubs.

**Important symbols / configuration**
- `get_gdi_shared()`, `handle_entry()`, `entry_to_handle()`, `get_full_gdi_handle()`:
  - Convert between exposed handles and internal `GDI_SHARED_MEMORY` entries, including WOW64 TEB64/PEB64 path.
- `GetObjectType()`: maps internal `NTGDI_OBJ_*` to Win32 `OBJ_*`.
- Object-to-DC subscription map:
  - `struct obj_map_entry`, `struct hdc_list`, global `obj_map` (`wine_rb_tree`) + `obj_map_cs`.
  - `GDI_hdc_using_object()` / `GDI_hdc_not_using_object()` register/remove delete notifications.
  - `DeleteObject()` notifies interested HDCs before `NtGdiDeleteObjectApp()`.
- `GetStockObject()`:
  - Uses predictable stock-object slot layout (`FIRST_GDI_HANDLE=32`) and DPI-sensitive remapping for system fonts.
- Many wrappers around win32u/syscalls (`NtGdi*`, `NtUser*`) plus notable stubs:
  - `CreateColorSpaceA/W`, `GetColorSpace`, `SetColorSpace`, `GdiInitializeLanguagePack`, `GdiGetBatchLimit`, `GdiSetBatchLimit`, `GdiDllInitialize`.

**Dependencies**
- Internal Wine headers/APIs: `gdi_private.h`, `ntuser.h`, shared handle table structs.
- Kernel/user syscall surface: `NtGdi*`, `NtUser*`.
- Utility infra: `wine/rbtree.h`, critical sections, heap alloc/free.

**Integration role**
- Acts as the public GDI32 object API facade: enforces Win32-like semantics, then forwards to lower layers (`win32u`/driver).
- Coordinates cross-object cleanup between drawing contexts and selected objects.

**Risks / edge cases**
- Concurrency correctness depends on strict use of `obj_map_cs`; mistakes would leak callbacks or race on delete.
- Several compatibility stubs return placeholder values and may break apps expecting full behavior.
- Handle validity depends on `Unique`/index checks; callers passing truncated or stale handles can fail with `ERROR_INVALID_HANDLE`.

**Study notes**
- Trace `DeleteObject` + `GDI_hdc_using_object` to understand object deselection/cleanup flow.
- Compare stock-object/DPI behavior with Windows tests for font identity assumptions.
- Audit all `FIXME` paths for app-impact priority.

---

### `sources/gaming/wine/dlls/gdi32/opengl.c`

**Purpose**
- Thin forwarding layer for pixel-format and buffer-swap GDI exports to `opengl32.dll` WGL entrypoints.

**Important symbols / configuration**
- Lazy globals:
  - `opengl32` module handle.
  - Function pointers: `wglChoosePixelFormat`, `wglDescribePixelFormat`, `wglGetPixelFormat`, `wglSetPixelFormat`, `wglSwapBuffers`.
- Each API (`ChoosePixelFormat`, `DescribePixelFormat`, `GetPixelFormat`, `SetPixelFormat`, `SwapBuffers`) lazy-loads DLL/proc then forwards.

**Dependencies**
- `LoadLibraryW(L"opengl32.dll")`, `GetProcAddress`.
- No direct GL logic here; depends entirely on `opengl32` implementation.

**Integration role**
- Keeps app-facing GDI32 exports available while delegating actual OpenGL behavior to WGL layer.

**Risks / edge cases**
- No explicit thread-safe initialization around global function pointers (benign in most cases, but racy initialization pattern).
- If load/proc lookup fails, returns 0/`FALSE` without richer diagnostics.

**Study notes**
- Useful breakpoint location when debugging legacy apps that call GDI32 pixel-format APIs instead of direct WGL imports.
- Validate error propagation expectations vs native Windows in failure paths.

---

### `sources/gaming/wine/dlls/gdi32/resource.h`

**Purpose**
- Resource ID constants for script/charset names, aligned to `FONTSIGNATURE.fsCsb[0]` bit ordering.

**Important symbols / configuration**
- `IDS_FIRST_SCRIPT` base (`16`) and derived constants:
  - e.g. `IDS_WESTERN`, `IDS_CYRILLIC`, `IDS_ARABIC`, `IDS_JAPANESE`, `IDS_SYMBOL`, `IDS_OTHER`.
- Ordering explicitly tied to codepage signature bit layout.

**Dependencies**
- Included by text/font enumeration code (`text.c`) that loads localized script names from string-table resources.

**Integration role**
- Provides stable ID contract between compiled resources and runtime script-name resolution.

**Risks / edge cases**
- Reordering/changing IDs breaks script-name lookup correctness.
- Gaps (non-contiguous increments) are intentional; accidental normalization would be harmful.

**Study notes**
- Cross-check with `load_script_name()` logic in `text.c` to understand `id >> 4` string-table block mapping.

---

### `sources/gaming/wine/dlls/gdi32/text.c`

**Purpose**
- Main text/font subsystem for `gdi32`: ANSI/Unicode conversion, bidi reordering and shaping, text output/measurement, glyph metrics, kerning, charset mapping, font enumeration/resource add/remove.

**Important symbols / configuration**
- Bidi engine:
  - Flags `WINE_GCPW_*`, direction enum, `classify()`, `resolveParagraphs()`, `resolveLines()`, `resolveWhitespace()`, `BidiLines()`, `BIDI_Reorder()`.
  - Uses Uniscribe (`ScriptItemize`, `ScriptLayout`, `ScriptShape`, `ScriptFreeCache`) and can return glyph/cluster maps.
- Text output path:
  - `ExtTextOutW/A` does optional bidi+glyph shaping before `NtGdiExtTextOutW`.
- Conversion helpers:
  - `text_mbtowc()`, `logfont_AtoW/WtoA`, `text_metric_WtoA`, `text_metric_ex_WtoA`.
- Metrics/placement:
  - `GetCharacterPlacementA/W`, `GetTextExtentExPointA/W/I`, `GetTextMetricsA/W`, `GetOutlineTextMetricsA/W`.
- Width/ABC/glyph access:
  - `GetCharWidth*`, `GetCharABCWidths*`, `GetGlyphOutline*`, `GetGlyphIndicesA`.
- Font enumeration/resources:
  - `EnumFontFamiliesExA/W` (+ shims), `Add/RemoveFontResource*`, `CreateScalableFontResource*`, `.FOT` generation (`create_fot`), NE resource parsing (`find_resource`, `get_scalable_filename`).
- Charset mapping:
  - `charset_info[]`, `TranslateCharsetInfo()`.

**Dependencies**
- Heavy dependence on `NtGdi*` syscall layer for actual rendering/metrics/font ops.
- Uniscribe (`usp10`) for complex script handling.
- Module resource usage via `gdi32_module` and `resource.h` IDs.
- Win32 file/mapping APIs for scalable font resource processing.

**Integration role**
- Bridges Win32 text APIs to Wine internals while emulating Windows-compatible ANSI behavior, codepage semantics, bidi reordering, and font-resource edge cases.
- Central adapter for both legacy (`A`) and Unicode (`W`) call surfaces.

**Risks / edge cases**
- Documented partial implementations (`FIXME`): incomplete GCP features (classes/caret in complex scripts), stubs like `EnableEUDC`, `GetAspectRatioFilterEx`, `GetFontResourceInfoW`.
- Memory pressure paths are numerous; generally checked, but complex realloc flows in `BIDI_Reorder()` are high-risk areas.
- DBCS handling (`ExtTextOutA`, `get_chars_by_range`) has compatibility-sensitive branch logic.
- Font resource manipulation parses legacy NE structures manually; malformed input robustness is critical.

**Study notes**
- For rendering correctness, follow `ExtTextOutA/W -> BIDI_Reorder -> NtGdiExtTextOutW`.
- For measurement mismatches, inspect `GetTextExtentExPointW` cluster/glyph extent path and fallback behavior.
- For locale/charset bugs, inspect `GdiGetCodePage`, `TranslateCharsetInfo`, and ANSI conversion helpers first.

