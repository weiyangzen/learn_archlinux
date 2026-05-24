# Research: sources/gaming/wine/dlls/dwrite/opentype.c

Source group: `group-018806-53bdbfe7d2f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dwrite/opentype.c`

### Purpose
Core OpenType engine for Wine’s `dwrite` implementation. It handles:
- Font container/type detection (`TTF/OTF/TTC/Type1`, WOFF/WOFF2 signature checks)
- Safe table access/parsing (`cmap`, `name`, `OS/2`, `head`, `post`, `GPOS/GSUB/GDEF`, `COLR/CPAL`, `sbix/CBLC`, `kern`, `fvar`)
- Font metrics/properties extraction
- Unicode-to-glyph mapping
- OpenType shaping (substitution + positioning)
- Kerning and variable-axis exposure

### Important Symbols / Configuration
- Big-endian conversion + safe readers: `GET_BE_*`, `table_read_ensure()`, `table_read_be_word/dword/fixed()`
- Parser limits:
  - `GLYPH_CONTEXT_MAX_LENGTH` (64)
  - `SHAPE_MAX_NESTING_LEVEL` (6) for contextual lookup recursion control
- Table tags/constants: `MS_*_TAG` (e.g., `MS_CMAP_TAG`, `MS_GSUB_TAG`, `MS_GPOS_TAG`)
- Main entry points:
  - `opentype_analyze_font()`
  - `dwrite_cmap_init()`, `opentype_cmap_get_glyph()`
  - `opentype_get_font_metrics()`, `opentype_get_font_properties()`
  - `opentype_layout_apply_gsub_features()`, `opentype_layout_apply_gpos_features()`
  - `opentype_get_kerning_pairs()`
  - `opentype_get_font_var_axis()`

### Dependencies
- Internal: `dwrite_private.h` data structures and shaping abstractions
- COM DirectWrite stream interfaces:
  - `IDWriteFontFileStream_ReadFileFragment()`
  - `ReleaseFileFragment()`, `GetFileSize()`
- Win32/Nt helpers:
  - `MultiByteToWideChar`, `LCIDToLocaleName`, `GetSystemDefaultLocaleName`, `GetStringTypeW`
  - `RtlUshortByteSwap`, `RtlUlongByteSwap`
- Compiler intrinsics: `__popcnt`, `BitScanForward`, `BitScanReverse`

### Integration Role
This file is a central boundary between raw font binaries and higher-level text layout in Wine:
- Supplies parsed metadata and localized naming used by fontface objects
- Builds shaping caches from GSUB/GPOS/GDEF tables
- Executes script/language/feature-based lookup pipelines for glyph substitution/positioning
- Exposes color/bitmap glyph capabilities and variable-axis info to DirectWrite-compatible APIs

### Risks / Fragile Areas
- Large binary parser surface: robust bounds checks exist, but complexity is high and table-format branching is extensive.
- Multiple `FIXME` paths indicate partial spec coverage (some encodings, contextual cases, interpolation, anchor behavior, etc.).
- Potential correctness hazards visible in excerpt:
  - `opentype_ttc_analyzer()` reads `sizeof(header)` (pointer size) instead of `sizeof(*header)`.
  - `opentype_ttf_analyzer()` uses `sizeof(*header)` (DWORD) when probing `COLR` header.
  - `opentype_layout_check_feature()` indexes `glyphs[i]` inside inner `j` loop (likely intended `glyphs[j]`).
  - `opentype_set_subst_glyph_props()` sets `isZeroWidthSpace` from mark-class test, same as `isDiacritic`.
- Stateful shaping operations mutate glyph buffers in place; off-by-one/cluster-map drift is a recurring maintenance risk.

### Study Notes
- Read in this order for comprehension:
  1. Table IO primitives + type analyzers
  2. `cmap` loaders/mappers
  3. Metrics/properties/name decoding
  4. GSUB/GPOS table model + lookup collection/masking
  5. Iterator-based contextual matching + apply routines
- Focus review/testing on:
  - Contextual/chaining substitutions
  - Mark/cursive attachment propagation
  - Feature mask range handling
  - Kerning and variable-axis fallback behavior

