# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/integer/der_decode_integer.c

Source group: `group-020232-aac674f65bda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/integer/der_decode_integer.c`
- **Purpose:** Parses ASN.1 DER `INTEGER` (`0x02`) into LibTomMath `mp_int` (`void *num`), including two’s-complement negative handling.
- **Important symbols/config:**
  - `der_decode_integer(const unsigned char *in, unsigned long inlen, void *num)`
  - Compile guard: `#ifdef LTC_DER`
  - Validation/error codes: `LTC_ARGCHK`, `CRYPT_INVALID_PACKET`, `CRYPT_MEM`
  - Big-int ops: `mp_read_unsigned_bin`, `mp_init`, `mp_2expt`, `mp_sub`, `mp_clear`
- **Dependencies:** `tomcrypt.h` + multiprecision backend API (`mp_*` functions). Assumes DER TLV layout and short/long-form length parsing.
- **Integration role:** Core decode primitive for DER integer fields used by higher ASN.1/public-key parsers in LibTomCrypt (and therefore Wine’s vendored crypto stack).
- **Risks/edge cases:**
  - Accepts broader BER-like inputs (no explicit DER minimal-encoding checks such as leading `0x00`/`0xFF` constraints).
  - Long-form length limited to 4 bytes (`z > 4` rejected), capping encoded value length.
  - Negative conversion path maps big-int failures to `CRYPT_MEM`, which may blur true cause.
- **Study notes:** Negative decode is implemented as `num - 2^bitlen(num)` after reading payload as unsigned; this is the key two’s-complement interpretation step.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/integer/der_encode_integer.c`
- **Purpose:** Encodes `mp_int` to ASN.1 DER `INTEGER`, handling positive/zero and negative values, with proper DER length octets.
- **Important symbols/config:**
  - `der_encode_integer(void *num, unsigned char *out, unsigned long *outlen)`
  - Uses `der_length_integer()` for preflight size
  - Positive path: optional `leading_zero` when high bit would imply negative
  - Negative path: builds two’s-complement by `2^k + num`
  - Length encoding supports up to 3 length bytes in output branch (`0x81/0x82/0x83`)
- **Dependencies:** `tomcrypt.h`, multiprecision API (`mp_cmp_d`, `mp_count_bits`, `mp_unsigned_bin_size`, `mp_to_unsigned_bin`, `mp_cnt_lsb`, `mp_add`, etc.), and `der_length_integer`.
- **Integration role:** Canonical serializer for integer nodes emitted by higher DER structure encoders (keys, signatures, algorithm params).
- **Risks/edge cases:**
  - Returns `CRYPT_INVALID_ARG` for very large content lengths (`>= 2^24` bytes) despite comment mentioning up to `2^32` bytes.
  - Correctness depends on tricky bit-count/LSB logic for exact negative-boundary cases.
  - Uses `CRYPT_MEM` for some arithmetic failures in negative path (coarse error mapping).
- **Study notes:** Positive canonicality is enforced via optional leading `0x00`; negative canonicality is approximated by choosing `k` as rounded bit width with a special decrement condition.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/integer/der_length_integer.c`
- **Purpose:** Computes encoded DER size for an `INTEGER` without writing bytes.
- **Important symbols/config:**
  - `der_length_integer(void *num, unsigned long *outlen)`
  - Compile guard: `#ifdef LTC_DER`
  - Positive sizing includes possible sign-protecting leading zero
  - Negative sizing mirrors encode logic (`mp_count_bits`, round to byte boundary, conditional decrement)
  - Adds TLV overhead: tag byte + short/long length field bytes
- **Dependencies:** `tomcrypt.h` and multiprecision primitives (`mp_cmp_d`, `mp_count_bits`, `mp_unsigned_bin_size`, `mp_cnt_lsb`, `mp_iszero`).
- **Integration role:** Shared sizing helper for safe buffer negotiation (`outlen` preflight) before `der_encode_integer`.
- **Risks/edge cases:**
  - Implicit assumptions: `z != 0` in long-form comment and length-byte count `< 128`.
  - Any mismatch versus encode-side negative-width logic would cause overflow/underfill bugs; here the formulas are intentionally mirrored.
- **Study notes:** This file is the contract boundary for buffer sizing; reviewing it together with `der_encode_integer` is essential to verify no length/data divergence.

