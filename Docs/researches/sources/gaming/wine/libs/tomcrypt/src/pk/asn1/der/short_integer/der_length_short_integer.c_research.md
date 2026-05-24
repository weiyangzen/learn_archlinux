# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/short_integer/der_length_short_integer.c

Source group: `group-020238-2228da4c4ba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/short_integer/der_decode_short_integer.c`

- **Purpose:** Decodes a DER `INTEGER` TLV into an `unsigned long` “short integer”.
- **Important symbols/config:**
  - `der_decode_short_integer(const unsigned char *in, unsigned long inlen, unsigned long *num)`
  - Compiled only under `#ifdef LTC_DER`.
  - Uses `LTC_ARGCHK` for null checks and returns `CRYPT_INVALID_PACKET` / `CRYPT_OK`.
- **Behavior notes:**
  - Expects tag low 5 bits to equal `0x02` (`INTEGER`).
  - Treats `in[1]` as a single-byte length (short-form length only).
  - Parses value as big-endian into `unsigned long`.
- **Dependencies:** `tomcrypt.h` for macros, error codes, and public API contracts.
- **Integration role:** Low-level ASN.1 DER primitive used by higher PK/ASN.1 decode paths where small integer fields are expected.
- **Risks/limitations:**
  - No DER long-form length parsing (`0x81`, `0x82`, etc.).
  - No signed-integer semantics; negative DER integers are interpreted as large unsigned values.
  - No canonical DER validation (e.g., redundant leading `0x00` checks).
  - Potential width mismatch on platforms where `unsigned long` >32-bit vs paired encoder behavior.
- **Study notes:** Compare with generic integer/bignum decode paths to understand when this helper is safe vs when full DER integer handling is required.

## `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/short_integer/der_encode_short_integer.c`

- **Purpose:** Encodes an `unsigned long` (forced to 32-bit range) into DER `INTEGER` TLV.
- **Important symbols/config:**
  - `der_encode_short_integer(unsigned long num, unsigned char *out, unsigned long *outlen)`
  - Calls `der_length_short_integer()` for size preflight.
  - Returns `CRYPT_BUFFER_OVERFLOW` if caller buffer is too small.
  - Guarded by `#ifdef LTC_DER`.
- **Behavior notes:**
  - Masks input with `0xFFFFFFFFUL` (explicitly 32-bit encoding contract).
  - Computes value-byte count, handles zero as one-byte value.
  - Adds leading `0x00` when top bit would imply negative in DER signed encoding.
  - Writes tag `0x02`, one-byte length, then big-endian value bytes.
- **Dependencies:** `tomcrypt.h`; `der_length_short_integer()` from companion file.
- **Integration role:** Serialization helper for protocols/structures that carry small non-negative ASN.1 integers.
- **Risks/limitations:**
  - Hard truncation to 32 bits may silently lose high bits on wider `unsigned long`.
  - Emits only short-form DER length; not suitable for large integer payloads.
  - API assumes caller accepts unsigned-only semantic subset of DER INTEGER.
- **Study notes:** Verify all call sites treat this as “small positive integer” utility, not a general ASN.1 INTEGER encoder.

## `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/short_integer/der_length_short_integer.c`

- **Purpose:** Computes encoded DER size for `der_encode_short_integer`.
- **Important symbols/config:**
  - `der_length_short_integer(unsigned long num, unsigned long *outlen)`
  - Guarded by `#ifdef LTC_DER`; uses `LTC_ARGCHK`.
- **Behavior notes:**
  - Masks to 32-bit.
  - Length formula: `1` (tag) + `1` (length byte) + value bytes (+ optional leading `0x00` if MSB set).
  - Zero encodes as one value byte.
- **Dependencies:** `tomcrypt.h` for API/macros/status codes.
- **Integration role:** Buffer sizing primitive to avoid overflow and support two-pass encode pattern.
- **Risks/limitations:**
  - Mirrors 32-bit truncation policy; must stay in lockstep with encoder.
  - Assumes one-byte DER length field only.
- **Study notes:** Consistency between this file and encoder is critical; any change in canonical integer rules must update both together.

