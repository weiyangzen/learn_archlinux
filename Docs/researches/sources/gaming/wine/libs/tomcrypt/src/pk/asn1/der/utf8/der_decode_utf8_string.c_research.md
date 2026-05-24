# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utf8/der_decode_utf8_string.c

Source group: `group-020241-3f9f5eedf24d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utf8/der_decode_utf8_string.c`
- **Purpose**: Decodes an ASN.1 DER `UTF8String` (tag `0x0C`) from bytes into `wchar_t` code points.
- **Important symbols/configuration**: `der_decode_utf8_string`, `LTC_DER` feature gate, `LTC_ARGCHK`, return codes `CRYPT_OK`/`CRYPT_INVALID_PACKET`/`CRYPT_BUFFER_OVERFLOW`.
- **Dependencies**: `tomcrypt.h` macros/types; expects caller-managed `out` buffer via `outlen` in/out convention.
- **Integration role**: Read-side counterpart for DER UTF-8 handling in LibTomCrypt ASN.1 layer; likely used by higher-level key/cert parsers.
- **Risks / edge behavior**:
  - Parses content until `x < inlen`, not until `x == header_end + declared_len`; if caller passes a larger enclosing buffer, trailing bytes may be consumed as extra characters.
  - UTF-8 validation is structural only (continuation-byte pattern). No explicit rejection of overlong forms, surrogate range, or code points above Unicode max.
  - Stores into `wchar_t`; behavior depends on platform `wchar_t` width/sign.
  - Accepts long-form lengths up to 3 bytes only (intentional local limit, not full BER flexibility).
- **Study notes**:
  - Compare decoded-char count semantics with other DER decoders in tree (strict object-boundary checks).
  - Add malformed UTF-8 tests: overlong encodings, isolated continuation bytes, out-of-range code points, appended trailing bytes after valid object.
  - Verify expectations when `outlen` is too small (count still returned, partial write behavior).

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utf8/der_encode_utf8_string.c`
- **Purpose**: Encodes `wchar_t` code points as DER `UTF8String` with proper DER tag/length/value.
- **Important symbols/configuration**: `der_encode_utf8_string`, tag `0x0C`, length forms (`short`, `0x81`, `0x82`, `0x83`), `LTC_DER`, conditional 4-byte UTF-8 branch guarded by `LTC_WCHAR_MAX`.
- **Dependencies**: `der_utf8_valid_char` and `der_utf8_charsize` helpers; `tomcrypt.h` for error/macro definitions.
- **Integration role**: Write-side primitive used when serializing ASN.1 structures containing UTF-8 strings.
- **Risks / edge behavior**:
  - Unicode validity is delegated to `der_utf8_valid_char`; current helper is permissive (no surrogate filtering), so non-scalar values may encode.
  - Length limit capped at `< 2^24` encoded payload bytes; larger inputs return `CRYPT_INVALID_ARG`.
  - Portability depends on `wchar_t` model and `LTC_WCHAR_MAX` configuration.
- **Study notes**:
  - Confirm interoperability expectations for surrogate code points and strict UTF-8 conformance.
  - Check callers correctly handle `CRYPT_BUFFER_OVERFLOW` resize pattern.
  - Add round-trip tests with 1/2/3/4-byte sequences and boundary sizes (127, 128, 255, 256, etc.).

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/utf8/der_length_utf8_string.c`
- **Purpose**: Provides UTF-8 code-point sizing, validity check, and DER total-length calculation for `UTF8String`.
- **Important symbols/configuration**: `der_utf8_charsize`, `der_utf8_valid_char`, `der_length_utf8_string`, `LTC_WCHAR_MAX` compile-time branches, `LTC_DER`.
- **Dependencies**: `tomcrypt.h`; shared helper functions consumed by encoder and length preflight logic.
- **Integration role**: Central sizing/validation utility to keep length computation consistent with encoding behavior.
- **Risks / edge behavior**:
  - `der_utf8_valid_char` only enforces broad range constraints (`<=0x10FFFF`, non-negative depending on `wchar_t`); does not reject UTF-16 surrogate interval.
  - `der_utf8_charsize` assumes Unicode-style scalar ranges and compile-time `wchar_t` limits; unusual toolchains may behave unexpectedly.
  - Same 24-bit payload-size ceiling as encoder.
- **Study notes**:
  - Treat this file as the policy point for Unicode acceptance; tightening rules here affects all UTF-8 DER encode paths.
  - Keep encoder/length logic synchronized if DER length limits or character validity policy changes.
  - Add focused unit tests for boundary code points and platform-dependent `wchar_t` behavior.

