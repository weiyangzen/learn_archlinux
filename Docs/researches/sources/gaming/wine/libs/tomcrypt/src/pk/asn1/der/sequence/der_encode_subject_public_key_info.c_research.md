# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_encode_subject_public_key_info.c

Source group: `group-020236-841dd0a1e251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_decode_sequence_ex.c`
- **Purpose:** Strict decoder for DER `SEQUENCE`/`SET` into a caller-provided `ltc_asn1_list[]` schema, with optional ordered vs unordered matching.
- **Important symbols/config:** `der_decode_sequence_ex(..., ordered)`; accepts tag `0x30` or `0x31`; length parsing supports short form and long form up to 3 length bytes (`0x81..0x83`); marks `list[i].used`.
- **Dependencies:** Per-type decoders/length calculators (`der_decode_*`, `der_length_*`), ASN.1 enums (`LTC_ASN1_*`), `LTC_ARGCHK`, `CRYPT_*` errors.
- **Integration role:** Core typed decode path used by wrappers (`der_decode_sequence`, multi-arg helpers, key-structure decoders) to validate exact expected ASN.1 layouts.
- **Risks:** Unordered mode retries fields (`i = -1`) and can be subtle to reason about; rejects leftover bytes with `CRYPT_INPUT_TOO_LONG`; does not support decoding `CONSTRUCTED`/`CONTEXT_SPECIFIC` here (invalid arg).
- **Study notes:** Good reference for how LibTomCrypt enforces schema-driven decoding and differentiates packet invalidity vs extra trailing input.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_decode_sequence_flexi.c`
- **Purpose:** Flexible DER parser that builds a linked tree (`prev/next/child/parent`) of decoded ASN.1 elements from arbitrary input.
- **Important symbols/config:** `_fetch_length()` computes TLV span; `_new_element()` allocates list nodes; `der_decode_sequence_flexi()` maps tags to `LTC_ASN1_*`; stores original identifier in `used` for constructed/context-specific tags.
- **Dependencies:** Memory allocators (`XCALLOC/XREALLOC/XFREE`), bigint init (`mp_init`), all `der_decode_*` + `der_length_*`, recursion guard `LTC_DER_MAX_RECURSION`, cleanup `der_sequence_free`.
- **Integration role:** Introspection/debug-style decode path for unknown or mixed ASN.1, unlike fixed-schema decode APIs.
- **Risks:** Recursive descent can still be expensive on deep/malicious inputs; partial parse on unknown tag exits via `outside` as soft stop; constructed/context-specific data handling is intentionally generic and may need caller post-processing.
- **Study notes:** Key file for understanding LibTomCrypt’s dynamic ASN.1 model and ownership model (must free with `der_sequence_free`, optionally shrink raw constructed blobs).

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_decode_sequence_multi.c`
- **Purpose:** Varargs convenience wrapper that converts `<type,size,data>` tuples into an `ltc_asn1_list` then calls `der_decode_sequence`.
- **Important symbols/config:** Two-pass varargs scan (count/validate, then fill); terminator is `LTC_ASN1_EOL`; rejects `CONSTRUCTED`/`CONTEXT_SPECIFIC` in this interface.
- **Dependencies:** `stdarg.h`, `LTC_SET_ASN1`, allocator `XCALLOC`, core `der_decode_sequence`.
- **Integration role:** Simplifies call sites that decode short fixed structures without manually building arrays.
- **Risks:** Varargs are type-unsafe; caller mistakes in tuple ordering/types can cause undefined behavior not fully catchable at compile time.
- **Study notes:** Useful pattern to compare against `der_encode_sequence_multi` for symmetric API behavior.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_decode_subject_public_key_info.c`
- **Purpose:** Decodes X.509 `SubjectPublicKeyInfo` and extracts raw subject public key bits after validating algorithm OID.
- **Important symbols/config:** `pk_get_oid(algorithm, &oid)` lookup; `alg_id[2]` (`OBJECT_IDENTIFIER` + algorithm parameters); `subject_pubkey[2]` (`SEQUENCE` + `RAW_BIT_STRING`).
- **Dependencies:** `der_decode_sequence`, `LTC_SET_ASN1`, `XMEMCMP/XMEMCPY`, allocator `XCALLOC/XFREE`, public-key OID registry (`pk_get_oid`).
- **Integration role:** Bridge between generic DER layer and public-key import paths; enforces expected algorithm type.
- **Risks:** Temporary buffer allocation sized to full input (`inlen`) may be large; assumes extracted bit string is byte-aligned (`size/8`) for copy-out.
- **Study notes:** Good example of composing nested ASN.1 schema arrays and validating semantic content (OID) beyond syntactic decode.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_encode_sequence_ex.c`
- **Purpose:** Encodes an `ltc_asn1_list` into DER `SEQUENCE` or `SET/SETOF` (tag chosen by `type_of`).
- **Important symbols/config:** Precomputes total/header via `der_length_sequence_ex`; emits length in short form or up to 3-byte long form (`0x81..0x83`); dispatches per `LTC_ASN1_*`.
- **Dependencies:** Per-type encoders (`der_encode_*`), length calculator, `LTC_ARGCHK`, `CRYPT_BUFFER_OVERFLOW`.
- **Integration role:** Primary structured encoder under wrappers (`der_encode_sequence`, multi helpers, SPKI encode).
- **Risks:** Explicitly rejects some types (`CHOICE`, `CONSTRUCTED`, `CONTEXT_SPECIFIC`, `TELETEX_STRING`) in this path; callers must match supported type set.
- **Study notes:** Mirrors decode logic closely; length preflight is central for safe bounded writes.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_encode_sequence_multi.c`
- **Purpose:** Varargs convenience encoder for `<type,size,data>` tuples ending with `LTC_ASN1_EOL`.
- **Important symbols/config:** Two-pass varargs (validate/count, then populate `ltc_asn1_list`); forwards to `der_encode_sequence`.
- **Dependencies:** `stdarg.h`, `LTC_SET_ASN1`, `XCALLOC/XFREE`, core sequence encoder.
- **Integration role:** Reduces boilerplate for small one-off DER structures.
- **Risks:** Same varargs type-safety hazards as decode-side wrapper; unsupported types return `CRYPT_INVALID_ARG`.
- **Study notes:** Compare accepted types with decode-multi: this encoder excludes `CHOICE`, `CONSTRUCTED`, `CONTEXT_SPECIFIC`, and also rejects `TELETEX_STRING`.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_encode_subject_public_key_info.c`
- **Purpose:** Encodes X.509 `SubjectPublicKeyInfo` from algorithm id + key bytes + algorithm parameters.
- **Important symbols/config:** OID lookup via `pk_get_oid`; `alg_id` sequence (`OBJECT_IDENTIFIER`, parameter field of caller-selected ASN.1 type); public key emitted as `RAW_BIT_STRING` with `public_key_len * 8`.
- **Dependencies:** `pk_get_oid`, `LTC_SET_ASN1`, `der_encode_sequence_multi`.
- **Integration role:** Standardized SPKI builder for public-key export.
- **Risks:** Correctness depends on caller-provided `parameters_type/parameters` matching algorithm requirements; function does not enforce algorithm-specific parameter semantics itself.
- **Study notes:** Paired with decode counterpart; useful to trace end-to-end key import/export format consistency.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_length_sequence.c`
- **Purpose:** Computes DER encoded size for a sequence/set payload and full TLV wrapper.
- **Important symbols/config:** `der_length_sequence()` thin wrapper over `der_length_sequence_ex(..., payloadlen)`; iterates schema and sums per-type lengths; adds header bytes based on payload size thresholds.
- **Dependencies:** All relevant `der_length_*` helpers, ASN.1 type enums.
- **Integration role:** Shared preflight for encoders to avoid overflow and to emit correct DER length forms.
- **Risks:** Unsupported types (`CHOICE`, `CONSTRUCTED`, `CONTEXT_SPECIFIC`) fail with `CRYPT_INVALID_ARG`; max handled payload length aligned with up-to-3-byte long-form logic.
- **Study notes:** Central for understanding why encoding paths can prevalidate output buffer requirements accurately.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_sequence_free.c`
- **Purpose:** Deep-free routine for structures allocated by `der_decode_sequence_flexi`.
- **Important symbols/config:** Rewinds to root via `prev/parent`, recursively frees children, special-case `LTC_ASN1_INTEGER` using `mp_clear`, then frees nodes.
- **Dependencies:** Bigint cleanup (`mp_clear`), allocator free (`XFREE`).
- **Integration role:** Required ownership endpoint for flexi decoder outputs.
- **Risks:** Caller must not mix with other ownership models; misuse (double free or freeing non-flexi nodes) would be unsafe.
- **Study notes:** Distinguishes bigint payload cleanup from plain buffer cleanup; `SETOF` intentionally skips data free here.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/sequence/der_sequence_shrink.c`
- **Purpose:** Memory reduction helper that frees raw copied buffers for `CONSTRUCTED`/`SET`/`SEQUENCE` nodes while keeping parsed tree metadata.
- **Important symbols/config:** Recursive traversal; clears `in->data` only for structural container types.
- **Dependencies:** `XFREE`; expects flexi-decoded tree layout.
- **Integration role:** Optional post-processing after flexi decode to reduce memory once raw container bytes are no longer needed.
- **Risks:** After shrink, code that expects original raw container bytes in `data` will break; must be called only when consumers rely on parsed children instead.
- **Study notes:** Complements `der_sequence_free`: shrink preserves tree, free destroys tree.

