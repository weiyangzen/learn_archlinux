### FILE: `sources/base-system/glibc/iconvdata/iso_6937-2.c`

- **Purpose:** `gconv` module implementing bidirectional conversion between `ISO_6937-2` and UCS-4.
- **Important symbols/configuration:**  
  `to_ucs4[256]` (single-byte decode), `to_ucs4_comb[15][96]` (lead bytes `0xC1..0xCF` + trailing `0x20..0x7F` composed decode), `from_ucs4[][2]` (encode map, 1 or 2 bytes).  
  Macro wiring: `CHARSET_NAME "ISO_6937-2//"`, `FROM_LOOP`, `TO_LOOP`, `MIN_NEEDED_FROM=1`, `MAX_NEEDED_FROM=2`, `MIN_NEEDED_TO=4`.
- **Dependencies:** `<iconv/loop.c>` and `<iconv/skeleton.c>` provide loop/toplevel machinery; relies on gconv helper macros (`STANDARD_*_ERR_HANDLER`, `UNICODE_TAG_HANDLER`, `get32`, `put32`).
- **Integration role:** Plug-in conversion unit in glibc iconvdata; exposes standard generated loop entry points for runtime iconv dispatch.
- **Risks/edge cases:**  
  Many `0` table entries mean illegal mappings (except real NUL), so correctness depends on the explicit `ch==0 && input!=0` checks.  
  Two-byte composed sequences must have valid second byte and enough input; otherwise incomplete/illegal paths trigger.  
  Sparse Unicode points are hardcoded in `switch`; future table edits must keep this in sync.
- **Study notes:** Compared to `iso_6937.c`, this variant changes several direct-byte mappings (e.g., `0xA0`, `0xA4`, `0xA6`, `0xD6`, `0xD7`, `0xFF`) and has small encode-path control-flow differences (`cp==NULL` check style).

### FILE: `sources/base-system/glibc/iconvdata/iso_6937.c`

- **Purpose:** Base `ISO_6937` <-> UCS-4 converter using the same generated-loop pattern as `iso_6937-2.c`.
- **Important symbols/configuration:** Same core layout (`to_ucs4`, `to_ucs4_comb`, `from_ucs4`, `FROM_LOOP`/`TO_LOOP` macros), with `CHARSET_NAME "ISO_6937//"`.
- **Dependencies:** Same iconv framework dependencies (`loop.c`, `skeleton.c`, gconv macros).
- **Integration role:** Canonical ISO-6937 converter module loaded by glibc iconv.
- **Risks/edge cases:**  
  Uses sparse table + special-case switch for code points outside compact table coverage.  
  GNU C range cases (`case 0x2d8 ... 0x2db`) and statement-expression-like patterns are compiler-sensitive (expected in glibc/GCC context).  
  Encode function uses `size(from_ucs4)` bound check + sentinel-zero slots, so mapping-table corruption would surface as conversion errors.
- **Study notes:** Diff against `ISO_6937-2` is mostly mapping data, not architecture; useful file pair for understanding how national variants are implemented by swapping tables + minor special-case logic.

### FILE: `sources/base-system/glibc/iconvdata/jis0201.c`

- **Purpose:** Data-only mapping table from JIS X 0201 byte values to UCS-4 (`__jisx0201_to_ucs4`).
- **Important symbols/configuration:**  
  `__jisx0201_to_ucs4[256]` includes ASCII-like range with JIS-specific substitutions (`0x5C -> U+00A5`, `0x7E -> U+203E`) and halfwidth katakana block (`0xA1..0xDF -> U+FF61..U+FF9F`).
- **Dependencies:** Only `<stdint.h>`; no conversion logic here.
- **Integration role:** Shared lookup table consumed by inline helpers in `jis0201.h` and by higher-level Japanese encoders/decoders.
- **Risks/edge cases:**  
  `0` marks both NUL and unmapped positions, so callers must apply a nonzero-input guard (as `jis0201.h` does).  
  As exported global data, ABI stability and table immutability are important.
- **Study notes:** Good foundational table for understanding Japanese single-byte behavior before mixed-state encodings (EUC-JP/ISO-2022-JP/Shift-JIS layers).

### FILE: `sources/base-system/glibc/iconvdata/jis0201.h`

- **Purpose:** Inline conversion helpers wrapping the JIS0201 table for decode/encode.
- **Important symbols/configuration:**  
  `jisx0201_to_ucs4(char ch)` and `ucs4_to_jisx0201(uint32_t wch, unsigned char *s)`.  
  Uses `__UNKNOWN_10646_CHAR` as failure sentinel.
- **Dependencies:** `<stdint.h>` plus external table symbol; expects `size_t` and `__UNKNOWN_10646_CHAR` to be available via including context.
- **Integration role:** Lightweight reusable primitives for converters that embed JIS X 0201 logic.
- **Risks/edge cases:**  
  Encode path returns either byte count (`1`) or error sentinel in `size_t`; callers must test explicitly for sentinel.  
  Intentional asymmetry around yen/backslash and overline/tilde mappings can surprise round-trip expectations.
- **Study notes:** Decode function’s `if (val==0 && ch!='\0')` pattern is the canonical way this codebase disambiguates “NUL mapping” vs “unmapped”.

### FILE: `sources/base-system/glibc/iconvdata/jis0208.h`

- **Purpose:** Inline helpers for JIS X 0208 two-byte plane conversions.
- **Important symbols/configuration:**  
  `struct jisx0208_ucs_idx` (range index accelerator), extern mapping tables (`__jis0208_to_ucs`, `__jisx0208_from_ucs4_lat1`, `..._greek`, `..._idx`, `..._tab`).  
  Constants `JIS0208_LAT1_MIN/MAX`; decode index formula `(row * 94 + cell)` with bounds check `idx < 0x1e80`.
- **Dependencies:** `<gconv.h>` (sentinel + types) and `<stdint.h>`.
- **Integration role:** Core reusable conversion logic for encodings that carry JIS0208 payload with varying byte offsets.
- **Risks/edge cases:**  
  `jisx0208_to_ucs4` returns `0` when `avail < 2` (incomplete input signal); callers must distinguish that from real mapping results.  
  Decode temporarily advances `*s` then rolls back on unmapped entries via GNU `?:` idiom; easy to misread during maintenance.  
  `ucs4_to_jisx0208` range search assumes properly terminated/sorted `__jisx0208_from_ucs_idx`.
- **Study notes:** `offset` parameter is key: same logic can handle different external byte domains by shifting into JIS row/column space.
