# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utctime/der_decode_utctime.c

Source group: `group-020240-981812156d35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utctime/der_decode_utctime.c`
- **Purpose:** Parses ASN.1 DER `UTCTIME` content into `ltc_utctime`, supporting all 6 listed forms (with/without seconds, `Z` or signed offset).
- **Important symbols/configuration:**
  - `#ifdef LTC_DER`: file is compiled only when DER support is enabled.
  - `_char_to_int()`: digit decoder (`'0'..'9'`), returns sentinel `100` on non-digit.
  - `DECODE_V(y, max)`: two-digit parse + upper-bound check, else `CRYPT_INVALID_PACKET`.
  - `ltc_utctime` fields used: `YY, MM, DD, hh, mm, ss, off_dir, off_hh, off_mm`.
  - `off_dir` encoding in this file: `0 => '+'`, `1 => '-'`.
- **Dependencies:** `tomcrypt.h`, `der_ia5_value_decode()`, LibTomCrypt error codes (`CRYPT_OK`, `CRYPT_INVALID_PACKET`), `LTC_ARGCHK`.
- **Integration role:** Decoder side of LibTomCrypt DER UTCTIME handling, likely used by ASN.1/X.509 parsing paths that need UTC validity timestamps.
- **Risks/edge cases:**
  - Does not explicitly verify ASN.1 tag byte (`in[0] == 0x17`); relies on caller/context.
  - Accepts valid prefix then may ignore trailing bytes inside UTCTIME payload (returns on first recognized terminal form).
  - Range checks are coarse (`MM < 13`, `DD < 32`, etc.); no calendar-validity checks (month/day combinations, leap handling).
- **Study notes:** Compare with other time decoders (e.g., generalized time) for strictness and canonical enforcement expectations.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utctime/der_encode_utctime.c`
- **Purpose:** Serializes `ltc_utctime` to DER `UTCTIME` (`0x17` tag + length + IA5 digits/sign chars).
- **Important symbols/configuration:**
  - `#ifdef LTC_DER`.
  - `STORE_V(y)`: writes two decimal digits via `der_ia5_char_encode()`.
  - Always emits seconds (`YYMMDDhhmmss`), then either `Z` or `{+|-}hhmm`.
  - Uses `der_length_utctime()` for output size precheck.
- **Dependencies:** `tomcrypt.h`, `der_length_utctime()`, `der_ia5_char_encode()`, `LTC_ARGCHK`, `CRYPT_BUFFER_OVERFLOW`.
- **Integration role:** Encoder counterpart for creating DER UTCTIME objects in certificate/ASN.1 generation flows.
- **Risks/edge cases:**
  - No explicit field-range validation here; assumes caller provides normalized `ltc_utctime`.
  - If `off_dir` is set but both offsets are zero, output is forced to `Z` (offset sign ignored).
  - Canonical choice is fixed (always includes seconds), which is valid but not minimal.
- **Study notes:** Check where `ltc_utctime` is populated to confirm range validation happens upstream.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utctime/der_length_utctime.c`
- **Purpose:** Computes encoded size for DER UTCTIME output.
- **Important symbols/configuration:**
  - `#ifdef LTC_DER`.
  - Returns `2 + 13` for `YYMMDDhhmmssZ` when offset is zero.
  - Returns `2 + 17` for `YYMMDDhhmmss{+|-}hhmm` when offset present.
- **Dependencies:** `tomcrypt.h`, `LTC_ARGCHK`, `CRYPT_OK`.
- **Integration role:** Shared helper used by encoder for buffer sizing and overflow signaling.
- **Risks/edge cases:**
  - Length logic is binary (zero offset vs non-zero); does not validate whether offset/time fields are semantically valid.
- **Study notes:** Straightforward helper; key behavior to remember is that encode path always budgets for seconds.

