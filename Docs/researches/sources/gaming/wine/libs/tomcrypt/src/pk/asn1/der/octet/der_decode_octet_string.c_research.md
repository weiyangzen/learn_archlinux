# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/octet/der_decode_octet_string.c

Source group: `group-020234-306f6008b22e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/octet/der_decode_octet_string.c`

- **Purpose**: Decodes a DER-encoded ASN.1 `OCTET STRING` (tag `0x04`) into raw bytes.
- **Important symbols/configuration**:  
  - `der_decode_octet_string(...)` is compiled only under `#ifdef LTC_DER`.  
  - Uses `LTC_ARGCHK` for null-argument checks.  
  - Returns LibTomCrypt status codes: `CRYPT_OK`, `CRYPT_INVALID_PACKET`, `CRYPT_BUFFER_OVERFLOW`.
- **Core behavior**:  
  - Validates minimum header size (`inlen >= 2`).  
  - Accepts tag via `(in[0] & 0x1F) == 0x04` (class/constructed bits ignored).  
  - Parses short/long-form lengths; long form limited to 1–3 length bytes.  
  - Performs output-capacity check and writes required size to `*outlen` on overflow.  
  - Copies payload bytes and sets `*outlen` to decoded payload length.
- **Dependencies**: `tomcrypt.h` for macros/types/error codes; interoperates with ASN.1 DER helpers in same module.
- **Integration role**: Runtime parser used by higher-level PK/ASN.1 consumers (cert/key/parsing paths) when OCTET STRING fields are read.
- **Risks/edge cases**:  
  - Tag check permits any class with low-tag-number `0x04`, not strictly universal primitive OCTET STRING.  
  - No DER minimal-length canonicality enforcement (e.g., long-form for small lengths may pass).  
  - Uses `unsigned long`; behavior depends on platform width.
- **Study notes**: Compare with encoder/length helper for symmetry; if strict DER compliance is needed, inspect whether higher layers enforce canonical tag/class/form.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/octet/der_encode_octet_string.c`

- **Purpose**: Encodes raw bytes into DER ASN.1 `OCTET STRING`.
- **Important symbols/configuration**:  
  - `der_encode_octet_string(...)` behind `#ifdef LTC_DER`.  
  - Calls `der_length_octet_string(inlen, &len)` to precompute required buffer size.  
  - Error signaling via `CRYPT_OK`, `CRYPT_BUFFER_OVERFLOW`, `CRYPT_INVALID_ARG`.
- **Core behavior**:  
  - Writes tag `0x04`.  
  - Emits short-form length for `<128`, otherwise long-form with 1/2/3 length octets (`0x81/0x82/0x83`).  
  - Rejects payload lengths `>= 2^24` (`16777216UL`).  
  - Copies payload and returns final encoded size in `*outlen`.
- **Dependencies**: `tomcrypt.h`; direct dependency on `der_length_octet_string`.
- **Integration role**: Serialization primitive used when building DER objects containing OCTET STRING fields (e.g., PK structures, wrapped key blobs).
- **Risks/edge cases**:  
  - Hard upper bound at 24-bit length; larger values fail even if caller buffer is large.  
  - Canonical DER for supported ranges is respected, but only within implemented size tiers.
- **Study notes**: Check call sites for expected maximum blob sizes; ensure caller handles `CRYPT_BUFFER_OVERFLOW` two-pass pattern correctly.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/octet/der_length_octet_string.c`

- **Purpose**: Computes encoded DER size for an OCTET STRING payload length.
- **Important symbols/configuration**:  
  - `der_length_octet_string(unsigned long noctets, unsigned long *outlen)` under `#ifdef LTC_DER`.  
  - Uses `LTC_ARGCHK(outlen != NULL)`.
- **Core behavior**:  
  - Returns `2 + noctets` for short-form (`<128`).  
  - Returns `3/4/5 + noctets` for 1/2/3-byte long-form lengths.  
  - Rejects `noctets >= 16777216UL` with `CRYPT_INVALID_ARG`.
- **Dependencies**: `tomcrypt.h`; used by `der_encode_octet_string` and potentially size-planning logic upstream.
- **Integration role**: Shared sizing utility enabling safe preallocation and overflow signaling before encode.
- **Risks/edge cases**:  
  - Same 24-bit payload limit as encoder; mismatch with external DER implementations supporting larger lengths.  
  - `unsigned long` arithmetic/platform-size assumptions remain implicit.
- **Study notes**: This function defines module size policy; any extension to larger DER lengths must update this and encoder/decoder consistently.

