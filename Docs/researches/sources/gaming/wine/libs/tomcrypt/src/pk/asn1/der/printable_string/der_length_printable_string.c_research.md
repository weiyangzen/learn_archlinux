# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/printable_string/der_length_printable_string.c

Source group: `group-020235-8bcd15197fd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/printable_string/der_decode_printable_string.c`
- **Purpose**: Parses DER-encoded ASN.1 `PrintableString` into raw character bytes.
- **Important symbols/config**:
  - `#ifdef LTC_DER`: compiled only when DER support is enabled.
  - `der_decode_printable_string(...)`
  - Tag check uses `0x13` (`PrintableString`) via `(in[0] & 0x1F)`.
  - Length parser supports short form and long form with up to 3 length bytes.
  - Uses `der_printable_value_decode()` for per-byte charset validation/mapping.
  - Error paths: `CRYPT_INVALID_PACKET`, `CRYPT_BUFFER_OVERFLOW`, `CRYPT_INVALID_ARG`.
- **Dependencies**:
  - `tomcrypt.h` types/macros (`LTC_ARGCHK`, status codes).
  - Printable charset decoder from `der_length_printable_string.c`.
- **Integration role**:
  - Decode half of the PrintableString DER pair, used by higher ASN.1/PK parsing flows.
- **Risks/edge cases**:
  - Tag check masks only low 5 bits; does not reject constructed/class bits explicitly.
  - Invalid character values return `CRYPT_INVALID_ARG` (semantic mismatch vs packet-format errors, but consistent internal signaling).
  - Length arithmetic relies on `unsigned long` bounds checks; current checks are reasonable.
- **Study notes**:
  - Boundary-test lengths: `<2`, `127/128`, long-form `0x81/0x82/0x83`.
  - Fuzz invalid charset bytes to confirm `CRYPT_INVALID_ARG` path.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/printable_string/der_encode_printable_string.c`
- **Purpose**: Builds DER encoding for ASN.1 `PrintableString`.
- **Important symbols/config**:
  - `#ifdef LTC_DER`
  - `der_encode_printable_string(...)`
  - Pre-validates and sizes via `der_length_printable_string(...)`.
  - Emits tag `0x13`, then DER length in 1/2/3-byte long forms.
  - Encodes each char through `der_printable_char_encode(...)`.
- **Dependencies**:
  - `tomcrypt.h`
  - Length/charset helpers from `der_length_printable_string.c`.
- **Integration role**:
  - Encode half of PrintableString handling, likely used by certificate/ASN.1 object emitters.
- **Risks/edge cases**:
  - Safety depends on pre-validation call; if future refactor removes it, `-1` from encoder would truncate to `0xFF`.
  - Max payload limited to `< 16777216` bytes (3-byte length form), else `CRYPT_INVALID_ARG`.
- **Study notes**:
  - Confirm output size at `127/128`, `255/256`, `65535/65536`.
  - Verify round-trip with decode for full allowed charset.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/printable_string/der_length_printable_string.c`
- **Purpose**: Defines PrintableString charset mapping and computes DER encoded size.
- **Important symbols/config**:
  - `printable_table[]`: allowed ASN.1 PrintableString characters and byte values.
  - `der_printable_char_encode(int c)`: char -> DER value (linear lookup).
  - `der_printable_value_decode(int v)`: DER value -> char (linear lookup).
  - `der_length_printable_string(...)`: validates all chars, returns encoded total length.
- **Dependencies**:
  - `tomcrypt.h` (`LTC_ARGCHK`, status constants).
- **Integration role**:
  - Shared validation/mapping utility for both encode and decode source files.
- **Risks/edge cases**:
  - Linear scans per character (`O(n * table_size)`); small table so acceptable, but not constant-time.
  - Table correctness is critical; any omission/addition changes interoperability.
  - Rejects unsupported chars strictly with `CRYPT_INVALID_ARG`.
- **Study notes**:
  - This file is the canonical charset policy for module behavior.
  - Useful target for unit tests: allowed punctuation set, letters/digits, and disallowed symbols (e.g. `@`, `_`).

