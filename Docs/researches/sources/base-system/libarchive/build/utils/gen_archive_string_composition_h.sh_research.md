# Research: sources/base-system/libarchive/build/utils/gen_archive_string_composition_h.sh

Source group: `group-003604-1045ccbf999f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/build/utils/gen_archive_string_composition_h.sh`

### Purpose
Generates `archive_string_composition.h` from Unicode Character Database input (`UnicodeData.txt`, specifically Unicode 6.0.0 format) for libarchive’s internal Unicode normalization support (NFD↔NFC composition/decomposition and canonical combining class lookup).

### Important symbols/configuration
- `inputfile="$1"`: required UnicodeData source file.
- `outfile=archive_string_composition.h`: generated header target.
- Temp files:
  - `pickout`, `pickout2`: generated AWK scripts in `/tmp`.
  - `nfdtmp="nfdtmpx"`: intermediate decomposition table data (not randomized; fixed filename).
- `append_copyright()`: writes C header preamble, guards, and `unicode_composition_table` struct.
- AWK script 1 (`pickout`) emits:
  - `u_composition_table[]` (NFD pair -> NFC code point).
  - CCC metadata/macros:
    - `CANONICAL_CLASS_MIN`, `CANONICAL_CLASS_MAX`
    - `IS_DECOMPOSABLE_BLOCK(uc)`
    - `CCC(uc)`
  - lookup tables: `u_decomposable_blocks`, `ccc_val`, `ccc_val_index`, `ccc_index`.
  - writes NFC->NFD triples to `nfdtmp`.
- AWK script 2 (`pickout2`) emits:
  - `struct unicode_decomposition_table`
  - `u_decomposition_table[]` from `nfdtmp`.

### Dependencies
- POSIX shell (`/bin/sh`), `awk`, `sort`, writable `/tmp`.
- Input schema assumptions match semicolon-delimited UnicodeData fields.
- Hardcoded logic mirrors Unicode 6.0.0 composition exclusions via regex filters.

### Integration role
Build-time code generation utility under libarchive’s build utilities; output header is internal-only (`#ifndef __LIBARCHIVE_BUILD` guard) and supplies static tables/macros consumed by libarchive string normalization/composition paths.

### Risks
- Unicode version lock: exclusions and data interpretation are fixed to 6.0.0-era rules.
- `nfdtmp` uses fixed filename (`nfdtmpx`), creating collision/race risk in concurrent runs.
- Temporary AWK filenames are PID-based in `/tmp`; safer than fixed names but still unquoted variables overall.
- Minimal error handling after pipeline stages; malformed input may generate incomplete tables.
- Reliance on external `sort` locale/environment could affect ordering if environment is unusual.

### Study notes
- To understand behavior, inspect generated `archive_string_composition.h` and compare against current Unicode normalization expectations.
- Focus review on:
  - exclusion regex blocks (script-specific, singleton, non-starter, etc.),
  - CCC table compaction strategy (`ccc_val*` + `ccc_index` indirection),
  - decomposable block map treatment (including hardcoded Hangul ranges).
- If modernizing, prioritize Unicode data version upgrade and safer temp-file handling (`mktemp`).

