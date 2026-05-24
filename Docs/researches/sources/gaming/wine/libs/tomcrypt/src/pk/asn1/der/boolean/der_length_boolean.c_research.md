# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/boolean/der_length_boolean.c

Source group: `group-020228-13f008c8ac53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/boolean/der_decode_boolean.c`
**Purpose**
- Decodes an ASN.1 DER `BOOLEAN` from raw bytes into `int` (`0`/`1`).

**Important symbols/config**
- Compiled only under `#ifdef LTC_DER`.
- `der_decode_boolean(const unsigned char *in, unsigned long inlen, int *out)`.
- Input validation via `LTC_ARGCHK`.
- Expects exact DER boolean structure prefix: tag `0x01`, length `0x01`, value in `{0x00, 0xFF}`.
- Returns `CRYPT_OK` or `CRYPT_INVALID_ARG`.

**Dependencies**
- `tomcrypt.h` for `LTC_ARGCHK` and `CRYPT_*` status codes.

**Integration role**
- Low-level DER primitive used by higher ASN.1 decoding flows in LibTomCrypt/Wine’s bundled tomcrypt.

**Risks / edge behavior**
- Accepts `inlen >= 3`; does not reject trailing bytes itself. Caller must enforce full-consumption semantics if required.
- Strict DER true-value check (`0xFF` only) is canonical DER behavior, but less permissive than BER-style “any nonzero true”.

**Study notes**
- Output normalization is explicit: `*out = 1` only when byte is `0xFF`, else `0`.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/boolean/der_encode_boolean.c`
**Purpose**
- Encodes a C `int` into DER `BOOLEAN` bytes.

**Important symbols/config**
- Guarded by `#ifdef LTC_DER`.
- `der_encode_boolean(int in, unsigned char *out, unsigned long *outlen)`.
- Fixed encoded size is 3 bytes; reports `CRYPT_BUFFER_OVERFLOW` if `*outlen < 3` and updates `*outlen` to required size.
- Encoded form:
  - `out[0] = 0x01` (BOOLEAN tag)
  - `out[1] = 0x01` (content length)
  - `out[2] = 0xFF` if `in != 0`, else `0x00`
- Returns `CRYPT_OK` on success.

**Dependencies**
- `tomcrypt.h` macros/types/status codes.

**Integration role**
- Canonical DER boolean emitter for key/cert/ASN.1 object serialization paths.

**Risks / edge behavior**
- Any nonzero `int` maps to DER TRUE (`0xFF`), which is expected and canonical.
- No partial-write safeguards beyond caller-provided buffer sizing contract.

**Study notes**
- Function doubles as a size-query pattern through overflow return and required length writeback.

---

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/boolean/der_length_boolean.c`
**Purpose**
- Reports DER-encoded size of a `BOOLEAN`.

**Important symbols/config**
- Guarded by `#ifdef LTC_DER`.
- `der_length_boolean(unsigned long *outlen)`.
- Always sets `*outlen = 3`; returns `CRYPT_OK`.

**Dependencies**
- `tomcrypt.h` for `LTC_ARGCHK` and return codes.

**Integration role**
- Utility for pre-sizing output buffers before encoding composite ASN.1 structures.

**Risks / edge behavior**
- Minimal risk; fixed-size constant function with null-pointer guard only.

**Study notes**
- Mirrors encode/decode fixed-width expectation (`tag + len + value = 3`).

