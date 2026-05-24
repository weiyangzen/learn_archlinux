## [sources/gaming/wine/nls/sortdefault.nls](/home/sansha/Github/learn_archlinux/sources/gaming/wine/nls/sortdefault.nls) — Chunk `chunk-bddc6703a395-00011-of-00013`

- **Purpose**
  - Binary collation/sort-key table data used by Wine NLS.
  - This chunk appears to encode sort weights for supplementary Unicode code points (inferred from surrogate-pair structure).

- **Observed structure in this chunk (offset `0x280000`–`0x2c0000`)**
  - Size is exactly `262144` bytes (`32768` records at `8` bytes each).
  - Record shape is consistently 4 little-endian 16-bit words.
  - Word0 is always `0xD8xx` and Word1 is always `0xDCxx`–`0xDFxx` in this slice (`32768/32768` surrogate-like pairs).
  - Word2 range: `0xC002`–`0xD1FB`; Word3 range: `0x0207`–`0x02FD`.
  - Ordering is highly regular (Word0 monotonic in runs; Word1 nearly monotonic), consistent with table/indexed collation data.

- **Important symbols/configuration (from generator path)**
  - Built by `dump_sortkey_table("nls/sortdefault.nls")` in [tools/make_unicode](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/make_unicode).
  - Parser sections include `SORTKEY.DEFAULT` and `SORTTABLES.*` (e.g. `RELEASE`, `REVERSEDIACRITICS`, `DOUBLECOMPRESSION`, `INVERSECASING`).
  - Flags include `HAS_3_BYTE_WEIGHTS`, `REVERSEDIACRITICS`, `DOUBLECOMPRESSION`, `INVERSECASING`.
  - Reads `NLSVERSION` in release section and tracks GUID/locale mappings.

- **Dependencies and integration role**
  - Generation depends on the Unicode/sorting input data consumed by `tools/make_unicode`.
  - `dump_sortkey_table` return value (`$chartypes`) feeds `dump_locales("nls/locale.nls", $chartypes)`, so this file affects locale behavior too.
  - File is installed as an NLS sort file via [loader/wine.inf.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/loader/wine.inf.in) `[SortFiles]`.

- **Risks**
  - Manual edits are high-risk: binary, dense, and hard to review semantically.
  - Any byte-level corruption or record misalignment can silently break collation behavior.
  - Endianness/packing assumptions are implicit and critical.
  - Regressions can be locale- and script-specific, especially for supplementary-plane characters.

- **Study notes**
  - Treat this as generated artifact; inspect via generator (`tools/make_unicode`) and upstream sort definitions rather than hand-editing.
  - For future validation: compare record counts/alignment, surrogate-pair distribution, and smoke-test locale sorting behavior across BMP + supplementary characters.
