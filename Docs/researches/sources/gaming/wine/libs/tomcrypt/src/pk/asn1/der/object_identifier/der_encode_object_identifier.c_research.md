# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/object_identifier/der_encode_object_identifier.c

Source group: `group-020233-0e656ab8416b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/object_identifier/der_decode_object_identifier.c`

**Purpose**
- Decodes an ASN.1 DER OBJECT IDENTIFIER (`tag 0x06`) byte stream into `unsigned long` arcs (`words[]`).

**Important symbols / behavior**
- `der_decode_object_identifier(...)`: main decoder.
- `LTC_ARGCHK(...)`: runtime argument validation.
- Expects DER TLV structure; accepts short length and limited long-form length (`0x81`/`0x82` only).
- First subidentifier is split into first two OID arcs via `words[0] = t / 40`, `words[1] = t % 40`.
- Uses `*outlen` as capacity-in / count-out; returns `CRYPT_BUFFER_OVERFLOW` when needed size exceeds provided buffer.

**Dependencies**
- `tomcrypt.h` for macros, types, and error codes (`CRYPT_OK`, `CRYPT_INVALID_PACKET`, `CRYPT_BUFFER_OVERFLOW`).
- Compiled only when `LTC_DER` is enabled.

**Integration role**
- Read path for DER OIDs used by higher-level ASN.1/X.509/PK parsing in LibTomCrypt (and Wine’s bundled copy).

**Risks / edge cases**
- No explicit check that first arc stays in canonical ASN.1 range (`0..2`); malformed first subidentifier may decode to out-of-spec first arc.
- No explicit rejection of non-minimal base-128 encodings (potential DER-canonicality gap).
- Accumulator `t` can overflow on very large subidentifiers.
- If final byte sequence ends mid-base128 continuation, function does not explicitly fail on leftover partial `t`; relies on structure and loop completion.

**Study notes**
- Buffer-sizing contract is important: caller should retry using returned `*outlen` after overflow.
- Compare with encoder/length routines to see intended canonical constraints.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/object_identifier/der_encode_object_identifier.c`

**Purpose**
- Encodes OID arcs (`words[]`) into DER OBJECT IDENTIFIER TLV bytes.

**Important symbols / behavior**
- `der_encode_object_identifier(...)`: main encoder.
- Calls `der_length_object_identifier(...)` first for validation and exact size calculation.
- Combines first two arcs as `words[0] * 40 + words[1]`.
- Encodes each subidentifier in base-128 with continuation bit; builds little-endian chunks then reverses byte order.
- Writes DER tag `0x06` and length (short, `0x81`, or `0x82` forms).

**Dependencies**
- `tomcrypt.h` for macros and error codes.
- Relies on `der_length_object_identifier(...)` and `der_object_identifier_bits(...)` from sibling file.
- Guarded by `#ifdef LTC_DER`.

**Integration role**
- Write path for ASN.1 structures that embed OIDs (algorithm identifiers, certificate fields, etc.).

**Risks / edge cases**
- Uses `unsigned long` arc representation but masks operationally to 32 bits in helper path; very large values are effectively constrained.
- Returns `CRYPT_INVALID_ARG` when payload length exceeds 16-bit long-form support (`>= 65536` content bytes).
- Canonical DER minimality depends on current encoding logic; worth verifying against strict DER test vectors.

**Study notes**
- First two arc validation is delegated to `der_length_object_identifier`; encoding assumes that precheck passed.
- Memory safety depends on the prior exact length check (`x > *outlen` early exit).

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/object_identifier/der_length_object_identifier.c`

**Purpose**
- Computes required DER-encoded byte length for an OID and validates basic arc constraints.

**Important symbols / behavior**
- `der_object_identifier_bits(unsigned long x)`: bit-width helper (masked to 32-bit).
- `der_length_object_identifier(...)`: validates inputs and computes full TLV size.
- Enforces minimum arcs (`nwords >= 2`).
- Validates leading arcs with `words[0] <= 3` and `(words[0] < 2 => words[1] <= 39)`.
- Computes payload bytes as base-128 length per subidentifier, then adds tag+length-octets overhead.

**Dependencies**
- `tomcrypt.h` for checks and status codes.
- Shared by encoder; indirectly influences output allocation and validation behavior.
- Guarded by `LTC_DER`.

**Integration role**
- Central size/validity gate before encoding; helps callers allocate exact buffers and avoid partial writes.

**Risks / edge cases**
- Allows first arc value `3`, which is non-standard for OIDs (ASN.1 permits only `0..2`), so validation may be too permissive.
- 32-bit masking in bit helper may truncate semantics on platforms where `unsigned long` is wider.
- Rejects extremely large encodings (`>= 65536` payload bytes) via `CRYPT_INVALID_ARG`.

**Study notes**
- This file effectively defines encoder acceptance policy; any standards-hardening should likely start here.
- Cross-check with decoder behavior for symmetry and canonical DER compliance tests.

