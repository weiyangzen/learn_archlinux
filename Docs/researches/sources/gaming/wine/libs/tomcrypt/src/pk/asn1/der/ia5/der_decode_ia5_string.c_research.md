# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/ia5/der_decode_ia5_string.c

Source group: `group-020231-838bb455e631`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/ia5/der_decode_ia5_string.c`

- **Purpose**
  - Decodes an ASN.1 DER IA5String (`tag 0x16`) into raw output bytes/chars.
  - Validates DER tag, length encoding, input bounds, and IA5 character validity.

- **Important symbols / behavior**
  - `der_decode_ia5_string(const unsigned char *in, unsigned long inlen, unsigned char *out, unsigned long *outlen)`
  - `LTC_ARGCHK(...)` for null-argument checks.
  - Accepts short-form and long-form DER lengths up to 3 length bytes (`0x81/0x82/0x83`).
  - Uses `der_ia5_value_decode()` per byte; rejects invalid IA5 values with `CRYPT_INVALID_ARG`.
  - Returns `CRYPT_BUFFER_OVERFLOW` and writes required size to `*outlen` if caller buffer is too small.

- **Dependencies**
  - `tomcrypt.h` for API/types/macros/error codes.
  - `der_ia5_value_decode()` from IA5 helper implementation.
  - Compiled only under `#ifdef LTC_DER`.

- **Integration role**
  - Consumer-side counterpart to IA5 encoder; used by higher ASN.1 parsing paths when reading DER string fields that are IA5-constrained.

- **Risks / edge cases**
  - Length parser allows non-minimal DER long-form lengths (BER-compatible behavior), which may be looser than strict DER canonicality.
  - Tag check masks class/constructed bits via `(in[0] & 0x1F) == 0x16`; accepts any class with tag number 22, not strictly universal primitive IA5String.
  - On invalid payload byte, function fails mid-parse; caller must handle partial-output irrelevance (it only sets `*outlen` on success or overflow).

- **Study notes**
  - Good reference for LibTomCrypt buffer contract style: preflight via `*outlen`, then parse/store.
  - Compare with other DER decoders in tree to assess consistency on strictness and canonical length enforcement.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/ia5/der_encode_ia5_string.c`

- **Purpose**
  - Encodes raw IA5 chars into DER IA5String (`0x16 + length + payload`).

- **Important symbols / behavior**
  - `der_encode_ia5_string(const unsigned char *in, unsigned long inlen, unsigned char *out, unsigned long *outlen)`
  - Calls `der_length_ia5_string()` first for both validation and required-size calculation.
  - Emits DER length in 1, 2, 3, or 4 total length-octet forms (`<128`, `<256`, `<65536`, `<16777216`).
  - Encodes each char via `der_ia5_char_encode()` into payload octets.
  - Overflow contract: returns `CRYPT_BUFFER_OVERFLOW` and required size via `*outlen`.

- **Dependencies**
  - `tomcrypt.h`.
  - `der_length_ia5_string()` and `der_ia5_char_encode()`.
  - Gated by `LTC_DER`.

- **Integration role**
  - Producer-side pair to decoder for ASN.1 serialization paths (e.g., cert/message fields that require IA5String encoding).

- **Risks / edge cases**
  - Assumes prior validation from `der_length_ia5_string`; does not re-check `der_ia5_char_encode()` result in loop.
  - Upper bound hard-stop at `< 16777216` bytes (3 length bytes).
  - Emits canonical short-form for `<128`, but long-form selection is deterministic and bounded by inlen tiers.

- **Study notes**
  - Central pattern: compute length helper first, then encode header/payload.
  - Minor typo in comment (`retun`) suggests low-impact documentation drift.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/ia5/der_length_ia5_string.c`

- **Purpose**
  - Provides IA5 character mapping helpers and computes encoded DER size for IA5String.

- **Important symbols / configuration**
  - Static lookup table `ia5_table[]` mapping allowed IA5 chars to numeric values.
  - `der_ia5_char_encode(int c)`: char -> IA5 value; `-1` if unsupported.
  - `der_ia5_value_decode(int v)`: IA5 value -> char; `-1` if unsupported.
  - `der_length_ia5_string(const unsigned char *octets, unsigned long noctets, unsigned long *outlen)`:
    - Validates every input byte is IA5-representable.
    - Computes DER total size with same length tiers as encoder.
  - `#ifdef LTC_DER` feature gate.

- **Dependencies**
  - `tomcrypt.h` macros/types/error codes.
  - Called by encoder and indirectly relied upon by decoder via decode helper.

- **Integration role**
  - Validation and sizing primitive for IA5 DER encoding flow; also supplies conversion routines used in both encode/decode paths.

- **Risks / edge cases**
  - Table-driven functions are linear scans over table size for every char (small but O(n*table)).
  - IA5 acceptance is constrained to listed ASCII/control subset (explicitly excludes bytes not in table); this is intentional but may surprise callers expecting arbitrary 7-bit acceptance.
  - Max supported payload length mirrors encoder limit (`< 16777216`), returning `CRYPT_INVALID_ARG` above that.

- **Study notes**
  - This file is the semantic source of “what LibTomCrypt considers valid IA5”.
  - If behavior bugs appear in encode/decode validity, audit this table first.

