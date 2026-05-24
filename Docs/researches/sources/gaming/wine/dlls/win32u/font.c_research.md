# Research: sources/gaming/wine/dlls/win32u/font.c

Source group: `group-019633-babf25d78eed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/font.c`

### Purpose
Implements Wine’s core GDI font subsystem in `win32u`: font discovery/loading, registry-driven substitution/linking, font selection/matching, glyph/metrics retrieval, text measurement/output plumbing, and exported `NtGdi*` font APIs.

### Important symbols and configuration
- `struct gdi_font_family`, `struct gdi_font_face`, `struct gdi_font`: canonical in-memory model for families/faces/realized fonts.
- Global indices/caches:
- `family_name_tree`, `family_second_name_tree`, `face_full_name_tree` (RB trees).
- `gdi_font_list` + `unused_gdi_font_list` (realized font cache/LRU-like reuse).
- `font_handles[MAX_FONT_HANDLES]` (instance-id handle table for realized fonts).
- Registry roots/keys:
- `wine_fonts_key`, `wine_fonts_cache_key`, `hkcu_key`.
- Windows-compatible keys for `FontSubstitutes`, `SystemLink`, codepage/font-assoc, Win9x/WinNT Fonts lists.
- Backend boundary: `font_funcs` (`init_freetype_lib()` provider) supplies font I/O and raster operations.
- Matching/fallback pipeline:
- `load_gdi_font_subst()`, `load_gdi_font_replacements()`, `load_system_links()`.
- `find_matching_face()` / `find_any_face()` / `select_font()`.
- Rendering/text APIs: driver callbacks (`font_driver`) and exports like `NtGdiExtTextOutW`, `NtGdiGetGlyphOutline`, `NtGdiGetTextMetricsW`.
- Config knobs:
- antialiasing and gamma (`font_smoothing`, `subpixel_orientation`, `antialias_fakes`, `font_gamma_ramp`).
- locale/codepage tables (`ansi_cp`, `oem_cp`, `utf8_cp`, `charset_info`, `nls_update_font_list`).

### Dependencies
- NT/Wine internals: `Nt*` syscalls, `Rtl*` NLS/codepage conversion, GDI object/DC internals (`DC`, `PHYSDEV`, handle manager), Wine list/rbtree helpers.
- Font backend abstraction via `font_funcs` (FreeType-backed implementation).
- Registry as persistent/volatile state for font list cache and Windows-compatible font config.
- Math/transform helpers for logical↔device coordinate conversion and rotated text placement.

### Integration role
- Acts as the bridge between high-level GDI text APIs and low-level font backend rendering.
- Initializes font world in `font_init()`:
- opens HKCU keys, loads options/codepage defaults,
- loads filesystem/registry fonts,
- builds substitution/replacement/system-link maps,
- populates in-memory trees/caches.
- Provides per-DC font device (`font_physdev`) and driver hook implementations used by broader drawing pipeline.
- Maintains compatibility behaviors expected by Windows apps (legacy charsets, bitmap font scaling quirks, system link defaults, registry updates).

### Risks and sharp edges
- Concurrency complexity:
- global `font_lock` guards many mutable structures; callback paths intentionally unlock/relock around user proc (`enum_face_charsets`), increasing reentrancy sensitivity.
- Cache/handle lifetime complexity:
- multiple refcounted layers (family/face/font + handle table + unused list) are error-prone under edge-case flows.
- Incomplete functionality:
- `NtGdiRemoveFontMemResourceEx()` is stubbed (`FIXME`), so add/remove mem-font semantics are not fully symmetric.
- Locale/config side effects:
- `update_codepage()` mutates several registry trees; wrong codepage assumptions can alter substitution/link behavior globally.
- Large hardcoded system-link defaults:
- easy to drift from native Windows behavior; many entries are marked unverified in related tables.

### Study notes
- Start tracing at `font_init()` to understand load order and cache/key population.
- For font choice bugs, follow:
- `NtGdiSelectFont` → `font_SelectFont` → `select_font` → `find_matching_face`.
- For missing glyph/fallback issues, inspect:
- `get_glyph_index_linked`, `create_child_font_list`, `load_system_links`, and `FontSubstitutes` parsing.
- For metrics mismatches, compare:
- `font_GetTextMetrics`, `font_GetOutlineTextMetrics`, scaling helpers, and DC transform paths (`GM_ADVANCED` vs `GM_COMPATIBLE`).


