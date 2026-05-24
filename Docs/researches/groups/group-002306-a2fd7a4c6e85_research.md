## `sources/base-system/glibc/iconvdata/ibm922.h`

**Purpose**
- Defines static lookup tables for IBM922 ↔ UCS4 conversion data used by a separate converter implementation.
- Pure data header: no conversion loop logic here.

**Important symbols / configuration**
- `to_ucs4[256]`: byte-to-Unicode map for all 0x00–0xFF IBM922 codes.
- `from_idx[]` (`struct gap` ranges): range-compression index metadata for Unicode-to-IBM922 reverse lookup.
- `from_ucs4[]`: dense reverse-map payload aligned to `from_idx` offsets.
- Sentinel pattern: unmappable entries are `'\x00'` and require caller-side `ch != 0` checks to distinguish real NUL from “missing mapping.”

**Dependencies**
- `<stdint.h>` for `uint32_t`.
- `struct gap` is expected from surrounding iconv/gconv framework headers (not declared in this file).

**Integration role**
- Included by IBM922 gconv module(s) to provide constant tables for fast direct indexing and compressed reverse lookup.

**Risks**
- Reverse mapping depends on exact `from_idx`/`from_ucs4` alignment; any off-by-one corrupts conversions.
- `0x00` as both valid NUL and unmapped sentinel is error-prone if caller checks are inconsistent.
- Character-set-specific substitutions (e.g., accented/box-drawing/symbol ranges) can cause round-trip surprises.

**Study notes**
- Most of 0x00–0xCF and many other regions are identity-like; notable IBM922-specific overrides include `0x0160/0x0161/0x017D/0x017E`.
- `from_idx` covers additional Unicode symbol blocks (box drawing, arrows, geometric shapes, etc.), showing IBM922’s terminal/line-art footprint.

---

## `sources/base-system/glibc/iconvdata/ibm930.c`

**Purpose**
- Implements bidirectional gconv loops for IBM930 (stateful EBCDIC Japanese encoding, SBCS/DBCS with shift states) and UCS4.

**Important symbols / configuration**
- Shift controls: `SI` (`0x0F`) and `SO` (`0x0E`).
- Charset wiring macros: `CHARSET_NAME`, `FROM_LOOP`, `TO_LOOP`, buffer size bounds (`*_MIN/MAX_NEEDED_*`), and `ONE_DIRECTION`.
- Stateful mode enum: `sb=0`, `db=64`; stored in `data->__statep->__count` (masked with `~7`).
- `EMIT_SHIFT_TO_INIT`: on flush, emits `SI` when encoder must return to SBCS initial state.
- Conversion tables referenced from `ibm930.h`:
  - `__ibm930sb_to_ucs4`, `__ibm930db_to_ucs4_idx`, `__ibm930db_to_ucs4`
  - `__ucs4_to_ibm930sb_idx`, `__ucs4_to_ibm930sb`, `__ucs4_to_ibm930db_idx`, `__ucs4_to_ibm930db`

**Dependencies**
- `<dlfcn.h>`, `<stdint.h>`, `<wchar.h>`, `<byteswap.h>`, local `"ibm930.h"`.
- gconv framework internals via `<iconv/loop.c>` and `<iconv/skeleton.c>` plus error-handler macros.

**Integration role**
- Registered as the IBM930 converter in glibc iconv module infrastructure; macro-generated loops plug into generic gconv skeleton lifecycle (init/fini/state/save-reset/flush).

**Risks**
- Stateful encodings are fragile: missing/extra `SI`/`SO` around chunk boundaries can desynchronize decode/encode state.
- Incomplete trailing DBCS byte must be preserved correctly (`__GCONV_INCOMPLETE_INPUT` path).
- Unicode mapping edge behavior includes explicit remaps in TO path (`U+007E -> 0xA1`, `U+005C -> 0x5B`), which may surprise callers expecting naïve round-trip.

**Study notes**
- Decoder treats redundant `SI`/`SO` as acceptable.
- Encoder prefers SBCS when possible, switching to DBCS only when needed.
- This file is mostly control/state logic; actual mapping authority lives in `ibm930.h` tables.

---

## `sources/base-system/glibc/iconvdata/ibm932.c`

**Purpose**
- Implements IBM932 (mixed 1-byte/2-byte Japanese code page) ↔ UCS4 conversion loops for gconv.

**Important symbols / configuration**
- Direction tags: `FROM`, `TO` (used in DB table indexing).
- Macro wiring: `CHARSET_NAME`, `FROM_LOOP`, `TO_LOOP`, `DEFINE_INIT/FINI`, byte-size bounds.
- FROM path:
  - Rejects illegal single-byte values `0x80`, `0xA0`, `0xFD`, `0xFE`, `0xFF`.
  - Uses `__ibm932sb_to_ucs4` first, then DB fallback via `__ibm932db_to_ucs4_idx` + `__ibm932db_to_ucs4`.
  - Normalizes `U+00A5 -> U+005C` and `U+203E -> U+007E`.
- `ONEBYTE_BODY`: fast single-byte decode helper with same validity/remap rules.
- TO path:
  - Tries single-byte map (`__ucs4_to_ibm932sb_idx` / `__ucs4_to_ibm932sb`).
  - Falls back to double-byte map via binary search over `__ucs4_to_ibm932db[][FROM/TO]`.

**Dependencies**
- `<dlfcn.h>`, `<stdint.h>`, `<stdbool.h>`, local `"ibm932.h"`.
- Shared gconv loop/skeleton framework and error macros (`STANDARD_*_ERR_HANDLER`, `UNICODE_TAG_HANDLER`).

**Integration role**
- Provides IBM932 converter module behavior inside glibc iconv, including streaming-safe incomplete-input and output-buffer handling.

**Risks**
- Ambiguity/compatibility around Yen/backslash and overline/tilde remaps can affect interoperability with software expecting different CP932 conventions.
- DB lookup correctness depends on sorted `__ucs4_to_ibm932db` data for binary search.
- Illegal-byte handling is strict; malformed legacy data may fail conversion rather than substitute.

**Study notes**
- Unlike IBM930, this converter is not shift-stateful; complexity is in mixed-width dispatch and mapping-policy quirks.
- `MIN/MAX_NEEDED_*` settings show expected byte widths (1–2 bytes encoded, 4-byte UCS4 internal).
