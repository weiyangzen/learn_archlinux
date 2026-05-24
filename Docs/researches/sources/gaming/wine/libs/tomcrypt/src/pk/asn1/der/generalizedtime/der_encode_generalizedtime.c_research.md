# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/generalizedtime/der_encode_generalizedtime.c

Source group: `group-020230-f78aa92c7c5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/generalizedtime/der_decode_generalizedtime.c`

- **Purpose**: Parses ASN.1 DER `GeneralizedTime` into `ltc_generalizedtime`, supporting 6 accepted textual forms (`Z`, offset, with/without fractional seconds).
- **Important symbols/config**:
  - `_char_to_int()` maps ASCII digits to `0..9`, else sentinel `100`.
  - `DECODE_V` / `DECODE_V4` parse 2/4-digit fields and enforce upper bounds.
  - `der_decode_generalizedtime(...)` does IA5 filtering, field decode, fractional-second parse, timezone parse.
  - Compiled only under `#ifdef LTC_DER`.
- **Dependencies**:
  - `tomcrypt.h` types/macros (`ltc_generalizedtime`, `LTC_ARGCHK`, error codes).
  - IA5 helpers: `der_ia5_value_decode`.
- **Integration role**: Inbound counterpart to generalized-time encoder; used when DER objects contain time fields and must be materialized into structured fields.
- **Risks/edge cases**:
  - Does not verify tag byte `in[0] == 0x18` (only length/header-size checks).
  - Range checks are coarse (`MM<13`, `DD<32`) and not calendar-validating (month-day combinations/leap rules not checked).
  - Potential out-of-bounds/uninitialized reads around `buf[x]` after consuming digits (no strict `x < in[1]` guard before some `buf[x]` inspections).
  - On `Z` paths, timezone fields are not explicitly zeroed; caller may see stale `off_*` values unless struct is pre-cleared.
- **Study notes**:
  - Compare with `der_decode_utctime.c` for consistency of bounds/tag validation.
  - Confirm whether upstream callers always zero-init `ltc_generalizedtime` before decode.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/generalizedtime/der_encode_generalizedtime.c`

- **Purpose**: Serializes `ltc_generalizedtime` into DER `GeneralizedTime` (tag `0x18`), with optional fractional seconds and optional `+/-hhmm` offset.
- **Important symbols/config**:
  - `baseten` digit table plus `STORE_V` / `STORE_V4` emit fixed-width decimal fields.
  - `der_encode_generalizedtime(...)`:
    - Precomputes required length via `der_length_generalizedtime`.
    - Writes `YYYYMMDDhhmmss`.
    - Emits `.<fs>` if `fs != 0`.
    - Emits offset if `off_hh || off_mm`, else `Z`.
  - `#ifdef LTC_DER` gated.
- **Dependencies**:
  - `der_length_generalizedtime` for sizing.
  - `der_ia5_char_encode` for ASCII-to-IA5 conversion.
  - `tomcrypt.h` types/errors/macros.
- **Integration role**: Outbound encoder paired with decode/length helpers; used when building DER structures containing time values.
- **Risks/edge cases**:
  - Correctness and safety depend on `der_length_generalizedtime` accuracy; underestimated length can cause overwrite despite initial buffer check.
  - No semantic validation of input fields here (assumes caller supplies valid `gtime`).
  - Fractional formatting preserves integer digits of `fs` as-is (no trimming policy beyond natural integer representation).
- **Study notes**:
  - Treat `der_length_generalizedtime` as critical-path dependency for memory safety.
  - Check call sites for pre-validation of `gtime` ranges.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/generalizedtime/der_length_generalizedtime.c`

- **Purpose**: Computes encoded DER length for a `GeneralizedTime` value before writing.
- **Important symbols/config**:
  - `der_length_generalizedtime(...)` returns total bytes including tag+length bytes.
  - Branches on `gtime->fs == 0` vs nonzero; counts fractional digit length by repeated divide-by-10.
  - `#ifdef LTC_DER` gated.
- **Dependencies**:
  - `tomcrypt.h` for `ltc_generalizedtime`, `LTC_ARGCHK`, `CRYPT_OK`.
- **Integration role**: Size oracle used by encoder for buffer capacity checks; directly impacts memory safety.
- **Risks/edge cases**:
  - **High-risk mismatch**: when `fs == 0`, function always returns length for `...ssZ` (`17` bytes total), but encoder can emit `...ss+hhmm`/`-hhmm` if `off_hh || off_mm` (should be `21`). This can under-allocate and permit overflow in encode path.
  - No validation that offsets are in valid ranges.
- **Study notes**:
  - First fix candidate: include offset-aware sizing even when `fs == 0`.
  - Add cross-check tests that `der_length_generalizedtime` equals actual bytes emitted by `der_encode_generalizedtime` for all format variants.

