# Research: sources/base-system/glibc/iconvdata/unicode.c

Source group: `group-002313-973ad63b1a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/uhc.c`
- **Purpose:** Implements bidirectional `UHC//` (CP949/UHC) ↔ internal UCS-4-like conversion for glibc `iconv`.
- **Important symbols/configuration:** `uhc_extra_to_ucs[8822]` maps UHC-only extension bytes to Unicode; `uhc_hangul_from_ucs[11172][2]` maps Hangul syllables `U+AC00..U+D7A3` back to UHC bytes; macro config sets `FROM_LOOP=from_uhc`, `TO_LOOP=to_uhc`, 1–2 byte input and 4-byte UCS output.
- **Key conversion behavior:** ASCII passes through; 2-byte UHC path splits into UHC-extension path (`0x81..0xC6` + constrained second byte) and KSC5601 shared path via `ksc5601_to_ucs4`; reverse path handles Hangul via table, Hanja range via `ucs4_to_ksc5601_hanja`, symbols via `ucs4_to_ksc5601_sym`; sets high bits for KSC5601 bytes.
- **Dependencies:** `ksc5601.h` helper functions/constants, `iconv/loop.c` loop templates, `iconv/skeleton.c` gconv entrypoints, glibc error-handler macros (`STANDARD_*_ERR_HANDLER`, `UNICODE_TAG_HANDLER`).
- **Integration role:** Provides Korean legacy encoding support in iconv while reusing shared KSC5601 mapping logic for overlapping repertoire.
- **Risks/edge cases:** Large generated tables are correctness-critical and hard to review manually; byte-range/index arithmetic is fragile; `0x327E` is explicitly rejected; commented-out WON-sign special-casing (`0x5C ↔ U+20A9`) means behavior may differ from implementations expecting that legacy remap.
- **Study notes:** If validating behavior, focus on boundary bytes (`0x80`, `0xC9`, `0xFE`, `0xC6:0x53+`) and round-trip tests for Hangul syllables vs Hanja/symbol paths.

### `sources/base-system/glibc/iconvdata/unicode.c`
- **Purpose:** Implements `UNICODE//` conversion, effectively UCS-2 with BOM-aware endianness handling, to/from internal UCS-4-like format.
- **Important symbols/configuration:** `BOM=0xFEFF`, `BOM_OE=0xFFFE`; `struct unicode_data { dir; }`; `PREPARE_LOOP` handles BOM detect/swap on input and BOM emission on output (unless internal use).
- **Key conversion behavior:** Internal→UNICODE writes 16-bit units, rejects `>=0x10000`; explicitly rejects surrogate-range UCS-4 input (`0xD800..0xDFFF`) for security/interoperability; UNICODE→internal rejects surrogate code units as illegal.
- **Dependencies:** `byteswap.h`, `gconv.h`, loop/skeleton templates, gconv state flags (`__GCONV_SWAP`, invocation counter).
- **Integration role:** Legacy UCS-2 codec module distinct from UTF-16; used where strict 16-bit non-surrogate encoding is required.
- **Risks/edge cases:** Not suitable for non-BMP characters; BOM auto-detection/emission can affect stream interoperability; surrogate rejection is strict by design and can break permissive inputs.
- **Study notes:** Compare behavior with `utf-16.c` for non-BMP and surrogate handling; verify first-call BOM logic with short/incomplete input.

### `sources/base-system/glibc/iconvdata/utf-16.c`
- **Purpose:** Implements UTF-16 family conversions: `UTF-16//`, `UTF-16LE//`, `UTF-16BE//` ↔ internal UCS-4-like format.
- **Important symbols/configuration:** `struct utf16_data { dir; var; }`; `enum variant` selects BOM-using generic UTF-16 vs fixed-endian LE/BE; min/max input 2/4 bytes due surrogate pairs.
- **Key conversion behavior:** Internal→UTF-16 rejects surrogate-range UCS-4 input, rejects `>=0x110000`, encodes non-BMP with surrogate pairs; UTF-16→internal validates surrogate structure (high then low) and handles incomplete/truncated pairs.
- **Dependencies:** `byteswap.h`, `gconv.h`, loop/skeleton templates, `__GCONV_SWAP` plus host `BYTE_ORDER`.
- **Integration role:** Main UTF-16 codec with automatic BOM-based endianness for `UTF-16//` and deterministic endian behavior for LE/BE aliases.
- **Risks/edge cases:** Surrogate validation is strict (good for safety, may reject malformed but common data); duplicated swap/non-swap branches increase maintenance risk; BOM emission on first non-internal call may surprise callers expecting raw UTF-16 without BOM.
- **Study notes:** Good candidate for targeted fuzzing around surrogate boundaries and buffer-limit transitions (`inptr+4>inend`, `outptr+4>outend`).

### `sources/base-system/glibc/iconvdata/utf-32.c`
- **Purpose:** Implements UTF-32 family conversions: `UTF-32//`, `UTF-32LE//`, `UTF-32BE//` ↔ internal UCS-4-like format.
- **Important symbols/configuration:** `struct utf32_data { dir; var; }`; BOM constants `0x0000FEFF`/`0xFFFE0000`; fixed 4-byte input/output widths.
- **Key conversion behavior:** UTF-32→internal and internal→UTF-32 both reject scalar values `>=0x110000` and surrogate-range values; swap control comes from BOM (generic UTF-32) or fixed-endian variant vs host endianness.
- **Dependencies:** `byteswap.h`, `gconv.h`, loop/skeleton templates, gconv flags and invocation counter.
- **Integration role:** Straightforward Unicode scalar transport codec with endian negotiation for generic UTF-32 and explicit-endian variants.
- **Risks/edge cases:** BOM handling only for generic UTF-32 variant; strict illegal-scalar rejection may differ from tolerant decoders; endian-flag initialization happens on first invocation and is state-sensitive.
- **Study notes:** Validate BOM/no-BOM behavior across `UTF-32`, `UTF-32LE`, `UTF-32BE`; verify illegal-scalar rejection symmetry in both directions.

