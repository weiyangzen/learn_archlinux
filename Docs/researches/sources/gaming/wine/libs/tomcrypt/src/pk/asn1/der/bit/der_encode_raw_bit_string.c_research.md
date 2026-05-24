# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/bit/der_encode_raw_bit_string.c

Source group: `group-020227-4f6260d1fd9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/bit/der_decode_bit_string.c`

- **Purpose**: Decodes ASN.1 DER `BIT STRING` (tag `0x03`) into a **bit-per-byte** output format (`out[i]` is `0`/`1`).
- **Important symbols/config**:
  - `der_decode_bit_string(...)`
  - Guarded by `#ifdef LTC_DER` (compiled only when DER support is enabled).
  - Uses `LTC_ARGCHK` for null checks and returns LibTomCrypt error codes (`CRYPT_OK`, `CRYPT_INVALID_ARG`, `CRYPT_INVALID_PACKET`, `CRYPT_BUFFER_OVERFLOW`).
- **Dependencies**:
  - `tomcrypt.h` (types/macros/error codes).
  - DER length parsing logic is local (supports short form + up to 2-byte long-form length).
- **Integration role**: Consumer-facing decode helper for APIs/components that want logical bits expanded for easier per-bit inspection/manipulation.
- **Risks/edge cases**:
  - Accepts any low-5-bit tag value `0x03` via `(in[0] & 0x1F)`, not strict class/constructed validation.
  - `inlen < 4` treated as invalid arg; semantically could also be seen as malformed packet.
  - Caller must size `out` in **bits** (`*outlen` counts bits, not bytes).
- **Study notes**:
  - `blen = ((dlen - 1) << 3) - unused_bits`.
  - Bit order is MSB-first within each payload byte.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/bit/der_decode_raw_bit_string.c`

- **Purpose**: Decodes DER `BIT STRING` into a **packed bitset** output (`8 bits per output byte`).
- **Important symbols/config**:
  - `der_decode_raw_bit_string(...)`
  - Macros: `SETBIT`, `CLRBIT`.
  - `#ifdef LTC_DER`, `LTC_ARGCHK`, same LibTomCrypt return codes as above.
- **Dependencies**:
  - `tomcrypt.h`.
  - Internal DER length decode logic mirrors `der_decode_bit_string`.
- **Integration role**: More storage-efficient decode path for callers expecting packed bit vectors.
- **Risks/edge cases**:
  - `*outlen` is still measured in **bits**, which can be misread by callers as bytes.
  - Writes individual bits but does not zero entire output buffer first; correctness depends on `CLRBIT` running for all touched bits.
  - Same relaxed tag check `(in[0] & 0x1F) == 0x03`.
- **Study notes**:
  - Maps source bit `y` to destination `out[y/8]` at position `7-(y%8)`.
  - Behavior intentionally parallels non-raw decoder except output representation.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/bit/der_encode_bit_string.c`

- **Purpose**: Encodes bit-per-byte input (`0/1` values) into DER `BIT STRING`.
- **Important symbols/config**:
  - `der_encode_bit_string(...)`
  - Calls `der_length_bit_string(inlen, &len)` for size preflight.
  - `#ifdef LTC_DER`, `LTC_ARGCHK`.
- **Dependencies**:
  - `tomcrypt.h`
  - `der_length_bit_string` for output sizing and overflow guard.
- **Integration role**: Standard encoder when upstream logic stores bits as scalar flags.
- **Risks/edge cases**:
  - Assumes `in[y]` truthiness (nonzero treated as `1`).
  - Length encoding supports payload lengths up to `< 65536` bytes through helper; larger inputs fail with `CRYPT_INVALID_ARG`.
- **Study notes**:
  - DER header: tag `0x03`, length, then one byte for unused-bit count.
  - Padding byte count computed as `((8 - inlen) & 7)`.
  - Packs bits MSB-first per byte.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/bit/der_encode_raw_bit_string.c`

- **Purpose**: Encodes a packed bitset input (`8 bits/byte`) into DER `BIT STRING`.
- **Important symbols/config**:
  - `der_encode_raw_bit_string(...)`
  - Macro: `getbit(n, k)`.
  - Uses `der_length_bit_string`, `LTC_ARGCHK`, `#ifdef LTC_DER`.
- **Dependencies**:
  - `tomcrypt.h`
  - `der_length_bit_string`.
- **Integration role**: Companion to raw decoder; efficient for callers already using packed bit arrays.
- **Risks/edge cases**:
  - Same max-size ceiling inherited from length helper.
  - Bit extraction math (`in[y/8]`, `7-y%8`) requires caller consistency with expected bit ordering.
- **Study notes**:
  - Functional twin of `der_encode_bit_string` with different input representation only.
  - Output layout (tag/length/padding/payload) is identical.

---

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/bit/der_length_bit_string.c`

- **Purpose**: Computes DER encoded length for a bit string of `nbits`.
- **Important symbols/config**:
  - `der_length_bit_string(unsigned long nbits, unsigned long *outlen)`
  - `#ifdef LTC_DER`, `LTC_ARGCHK(outlen != NULL)`.
- **Dependencies**:
  - `tomcrypt.h` only.
- **Integration role**: Shared sizing primitive used by both bit-string encoders for buffer preflight and DER length field selection.
- **Risks/edge cases**:
  - Explicitly limits to lengths encodable with at most 2 length bytes (`nbytes < 65536`), else `CRYPT_INVALID_ARG`.
  - Caller must remember returned length includes tag + DER length bytes + padding-count byte + payload.
- **Study notes**:
  - `nbytes = ceil(nbits/8) + 1` (extra `+1` is the DER unused-bit-count byte).
  - Encoded size tiers:
  - `<128`: `2 + nbytes`
  - `<256`: `3 + nbytes`
  - `<65536`: `4 + nbytes`

