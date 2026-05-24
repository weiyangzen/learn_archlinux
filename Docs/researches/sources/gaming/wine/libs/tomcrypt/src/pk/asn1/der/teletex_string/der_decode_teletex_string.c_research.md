# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/teletex_string/der_decode_teletex_string.c

Source group: `group-020239-3209eb1e5604`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/teletex_string/der_decode_teletex_string.c`

- **Purpose:** Decodes an ASN.1 DER TeletexString (tag number `0x14`) into output octets/chars, with buffer-size negotiation via `outlen`.
- **Important symbols/config:**
  - `der_decode_teletex_string(...)`: main decoder.
  - `LTC_DER`: whole file is compiled only when DER support is enabled.
  - `LTC_ARGCHK`: runtime argument validation macro.
  - Return codes: `CRYPT_OK`, `CRYPT_INVALID_PACKET`, `CRYPT_BUFFER_OVERFLOW`, `CRYPT_INVALID_ARG`.
  - Uses `der_teletex_value_decode(...)` to map ASN.1 Teletex byte values to local char codes.
- **Dependencies:** `tomcrypt.h` for macros/types/error codes; cross-file dependency on `der_teletex_value_decode` (implemented in the Teletex length file).
- **Integration role:** Core DER parsing path for TeletexString values in LibTomCrypt ASN.1 handling, likely used by higher-level certificate/key parsers when encountering this string type.
- **Risks / edge behavior:**
  - Tag check uses `(in[0] & 0x1F) == 0x14`, so it validates tag number only, not class/constructed bits; stricter DER checking would typically require exact primitive universal tag byte `0x14`.
  - Length decoding allows only 1–3 long-form length bytes; larger encodings are rejected.
  - Invalid Teletex value mapping returns `CRYPT_INVALID_ARG` (semantic mismatch possible: malformed input vs bad caller arg).
- **Study notes:**
  - Implements classic two-phase buffer pattern: if output too small, sets required `*outlen` and returns `CRYPT_BUFFER_OVERFLOW`.
  - Rejects indefinite length (`0x80` length byte with zero subsequent length bytes).

## FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/teletex_string/der_length_teletex_string.c`

- **Purpose:** Provides Teletex character mapping helpers and computes DER-encoded length for a TeletexString.
- **Important symbols/config:**
  - `teletex_table[]`: mapping between local character codes (`code`) and Teletex values (`value`).
  - `der_teletex_char_encode(int c)`: char -> Teletex value lookup.
  - `der_teletex_value_decode(int v)`: Teletex value -> char lookup.
  - `der_length_teletex_string(...)`: validates encodability of all octets, then computes total DER size including tag+length bytes.
  - `LTC_DER` and `LTC_ARGCHK` as compile/runtime guards.
- **Dependencies:** `tomcrypt.h`; these helpers are used by other Teletex encode/decode units.
- **Integration role:** Central validation/mapping utility for Teletex DER support; length calculation is typically called before actual encoding to size buffers.
- **Risks / edge behavior:**
  - Lookup is linear scan over table per character (`O(n * table_size)`), acceptable for short ASN.1 strings but not optimized.
  - Mapping is not one-to-one: e.g., `' '` appears with both values `32` and `160`; encode picks first match, decode maps both values to space. This can lose canonical distinction.
  - Accepts only lengths up to 3-byte long form (`< 16777216`), returning `CRYPT_INVALID_ARG` above that.
- **Study notes:**
  - Length formula matches DER rules:
    - `<128`: `2 + data`
    - `<256`: `3 + data`
    - `<65536`: `4 + data`
    - `<16777216`: `5 + data`
  - This file is both utility (mapping) and size-calculation logic, so it is a key dependency point for Teletex handling consistency.

