# Research: sources/multimedia/v4l-utils/contrib/gconv/arib-std-b24.c

Source group: `group-026250-2e3c4ea3717a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/arib-std-b24.c`

- **Purpose:** Implements a bidirectional `gconv` module between ARIB STD-B24 (Japanese digital TV, ISO-2022-like stateful encoding) and UCS-4.
- **Important symbols/configuration:**
  - Charset wiring macros: `CHARSET_NAME`, `FROM_LOOP`/`TO_LOOP`, `EMIT_SHIFT_TO_INIT`, min/max input/output sizes.
  - Stateful parser structs: `state_from` (decode path, ESC/control/shift state) and `state_to` (encode path, designated G-sets, pending combining char).
  - Core converter: `b24_char_conv(set, c1, c2, out)` handles ASCII/KANA/KANJI/JISX0213/EXTRA_SYMBOLS/DRCS.
  - Large mapping assets: `extra_kanji`, `extra_symbols`, `ucs4_to_extsym`, composition data (`comp_table_data`), transliteration helpers (`ext_sym_smallk`, `ext_sym_music`).
- **Dependencies:**
  - glibc gconv framework via `<gconv.h>`, `<iconv/loop.c>`, `<iconv/skeleton.c>`, macros like `STANDARD_*_ERR_HANDLER`.
  - JIS helpers: `jis0201.h`, `jis0208.h`, `jisx0213.h` and their external tables/functions.
- **Integration role:** Provides shared module `ARIB-STD-B24` loaded by gconv using `gconv-modules`; sits as a conversion endpoint to/from `INTERNAL` (UCS-4).
- **Risks / edge cases:**
  - Complex state machine (ESC designations, GL/GR, SS2/SS3, control-sequence skipping) is easy to regress.
  - Intentional lossy behavior: unsupported mosaic/DRCS/macro/control chars become skipped or `__UNKNOWN_10646_CHAR`; `irreversible` counts matter.
  - Duplicate/ambiguous mappings (e.g., some symbols appear in multiple sets) resolved by code-path preference, so behavior depends on ordering.
  - Potential subtle bug surface in designation bookkeeping (e.g., G2/G3 assignment in `out_jisx0213`/`out_extsym`) and buffered combining logic.
- **Study notes:** Trace both `BODY` macros as explicit state machines; then verify external JIS tables and test vectors for round-trip stability on subtitles/caption streams.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/en300-468-tab00.c`

- **Purpose:** Implements bidirectional conversion for ETSI EN 300 468 Table 00 (ISO-6937 variant with Euro at `0xA4`) and UCS-4.
- **Important symbols/configuration:**
  - Main decode map: `to_ucs4[256]`.
  - Combining decode map: `to_ucs4_comb[15][96]` for lead bytes `0xC1..0xCF` plus trailing `0x20..0x7F`.
  - Reverse map: `from_ucs4[][2]` with compact holes handled in encode switch cases.
  - gconv loop macros: `FROM_LOOP`/`TO_LOOP`, one-byte fast path `ONEBYTE_BODY`.
- **Dependencies:**
  - glibc gconv loop/skeleton machinery and error macros.
  - Only std headers (`dlfcn.h`, `stdint.h`) directly; no local JIS header usage in this file.
- **Integration role:** Shared module `EN300-468-TAB00` exposed through `gconv-modules` for `INTERNAL` conversion.
- **Risks / edge cases:**
  - Many illegal-byte slots intentionally mapped to `0`; correctness relies on strict `STANDARD_*_ERR_HANDLER` paths.
  - Combining sequences require lookahead; incomplete tail byte yields `__GCONV_INCOMPLETE_INPUT`.
  - Reverse mapping has special-case logic outside `from_ucs4`; mismatches can occur if table and switch drift.
- **Study notes:** Validate round-trip for combining accents and special symbols (`€`, arrows, fractions, quotes, music note), and fuzz invalid composed pairs.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/gconv-modules`

- **Purpose:** Runtime registry telling glibc gconv which module handles which charset pair.
- **Important symbols/configuration:**
  - Alias: `ARIB-B24// -> ARIB-STD-B24//`.
  - Module lines for both directions:
    - `ARIB-STD-B24// <-> INTERNAL` via module `ARIB-STD-B24`.
    - `EN300-468-TAB00// <-> INTERNAL` via module `EN300-468-TAB00`.
  - `cost` set to `1` for all routes.
- **Dependencies:** Must match actual installed shared module names and exported gconv entry points.
- **Integration role:** Critical discovery point; without this file, modules won’t be selected by iconv/gconv resolution.
- **Risks:** Charset name mismatches or install-path mismatch silently break conversion availability.
- **Study notes:** Confirm installed file location aligns with glibc `gconv` search path and module basename.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/gconv.map`

- **Purpose:** Linker version script limiting symbol exports.
- **Important symbols/configuration:** Exports only `gconv`, `gconv_end`, `gconv_init`; everything else local.
- **Dependencies:** Must align with glibc module ABI expectations for loadable converters.
- **Integration role:** Prevents unintended symbol leakage/conflicts across shared modules.
- **Risks:** Missing/renamed required exports would cause module load/runtime failure.
- **Study notes:** Keep synchronized with build/link flags and any future ABI changes.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/jis0201.h`

- **Purpose:** Inline helpers for JIS X 0201 <-> UCS conversion.
- **Important symbols/configuration:**
  - External table: `__jisx0201_to_ucs4[]`.
  - `jisx0201_to_ucs4(char)` with illegal mapping fallback to `__UNKNOWN_10646_CHAR`.
  - `ucs4_to_jisx0201(uint32_t, unsigned char*)` handles yen/overline special cases and half-width katakana block.
- **Dependencies:** Requires external table definitions and gconv sentinel `__UNKNOWN_10646_CHAR`.
- **Integration role:** Utility layer used by ARIB and potentially other Japanese encoders.
- **Risks:** Special-case semantics (`U+00A5`↔`0x5C`, `U+203E`↔`0x7E`) can surprise consumers expecting strict ASCII identity.
- **Study notes:** Ensure tests cover ambiguous/backward-compat characters and full half-width katakana range.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/jis0208.h`

- **Purpose:** Inline helpers for JIS X 0208 multibyte mapping.
- **Important symbols/configuration:**
  - External tables/indexes: `__jis0208_to_ucs`, `__jisx0208_from_ucs4_*`, `__jisx0208_from_ucs_idx`, `__jisx0208_from_ucs_tab`.
  - `jisx0208_to_ucs4(const unsigned char **s, size_t avail, unsigned char offset)` validates byte ranges, consumes 2 bytes on success.
  - `ucs4_to_jisx0208(uint32_t, unsigned char *s, size_t avail)` uses segmented reverse-index lookup.
- **Dependencies:** gconv sentinel macros, table data from other compilation units.
- **Integration role:** Core mapping primitive reused by higher-level encoders (including ARIB path decisions).
- **Risks:** Pointer-advance/rollback behavior on invalid mappings is subtle; caller must handle `0` (incomplete) vs unknown sentinel correctly.
- **Study notes:** Review callers for correct handling of `avail < 2`, and verify table index bounds (`0x1e80`) assumptions.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/jisx0213.h`

- **Purpose:** Inline helpers for JIS X 0213 (planes 1/2) forward and reverse mapping plus 2004-added-char detection.
- **Important symbols/configuration:**
  - External mapping tables: `__jisx0213_to_ucs_*`, `__jisx0213_from_ucs_*`.
  - `jisx0213_to_ucs4(row,col)` remaps allowed row ranges into compact table indices.
  - `ucs4_to_jisx0213(ucs)` performs two-level indexed lookup.
  - `jisx0213_added_in_2004_p(val)` identifies ten 2004 additions.
- **Dependencies:** External generated tables; macro `NELEMS`.
- **Integration role:** Enables ARIB conversions for JISX0213 sets and combining behavior.
- **Risks:** Complex row remapping logic is brittle; any off-by-one corrupts large ranges silently.
- **Study notes:** Cross-check row translation cases against JISX0213 spec tables and regression-test 2000 vs 2004 compatibility expectations.

## FILE: `sources/multimedia/v4l-utils/contrib/gconv/meson.build`

- **Purpose:** Build/install definition for gconv modules and metadata file.
- **Important symbols/configuration:**
  - `gconv_install_dir = <libdir>/gconv`.
  - Builds shared modules `ARIB-STD-B24` and `EN300-468-TAB00` (`name_prefix: ''` required for exact module names).
  - Installs `gconv-modules` into same directory.
  - Declares link dependencies: `dep_jis`, `dep_jisx0213`.
- **Dependencies:** Meson targets/deps from parent project (`dep_jis`, `dep_jisx0213`, `v4l2_utils_incdir`).
- **Integration role:** Ensures runtime-loadable modules are produced and discoverable by glibc gconv.
- **Risks:** Misconfigured `libdir` or missing dependency targets leads to build success without usable runtime conversion.
- **Study notes:** Verify packaging preserves `<libdir>/gconv` contents and that module filenames match `gconv-modules` entries exactly.

