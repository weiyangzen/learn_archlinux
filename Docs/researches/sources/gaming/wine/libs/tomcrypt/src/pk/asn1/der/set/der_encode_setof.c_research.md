# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/set/der_encode_setof.c

Source group: `group-020237-547d419b8f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/set/der_encode_set.c`

- **Purpose**
  - Implements DER encoding for ASN.1 `SET` by sorting elements into a deterministic order before delegating to sequence-style encoder logic.

- **Important symbols / configuration**
  - `_ltc_to_asn1(ltc_asn1_type)`: maps internal `ltc_asn1_type` enums to ASN.1 tag numbers used for sort keys.
  - `_qsort_helper(...)`: comparator for `XQSORT`; sorts by mapped tag, then by original index (`used`) to force deterministic ordering for equal tags.
  - `der_encode_set(...)`: copies input list, stamps `used` with original position, sorts, then calls `der_encode_sequence_ex(..., LTC_ASN1_SET)`.
  - Guarded by `#ifdef LTC_DER` (compiled only when DER support is enabled).

- **Dependencies**
  - `tomcrypt.h` types/macros (`ltc_asn1_list`, `ltc_asn1_type`, `XCALLOC`, `XFREE`, `XQSORT`).
  - `der_encode_sequence_ex` for actual TLV emission.
  - Error codes: `CRYPT_OK`, `CRYPT_MEM`.

- **Integration role**
  - Acts as a thin normalization + dispatch layer: canonicalizes order for `SET`, then reuses shared sequence encoder path.

- **Risks / edge cases**
  - Unsupported/constructed types map to `-1`; if present, ordering behavior may be non-obvious and relies on downstream encoder validity checks.
  - Sorting key is tag-class-only, not full DER octetwise canonical comparison, so correctness depends on project’s chosen `SET` ordering policy.
  - Memory allocation proportional to `inlen` (copy buffer).

- **Study notes**
  - `used` is repurposed as stable tie-break metadata during sort.
  - Determinism comment highlights portability concern: `qsort` equal-element ordering is unspecified.


### `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/set/der_encode_setof.c`

- **Purpose**
  - Encodes ASN.1 `SET OF` with canonical ordering by **encoded element bytes** (after initial encoding), then rewrites output in sorted order.

- **Important symbols / configuration**
  - `struct edge { start, size }`: references each encoded child element in a temporary encoded buffer.
  - `_qsort_helper(...)`: lexicographic compare via `XMEMCMP` over shared prefix; if equal prefix and differing lengths, checks trailing non-zero bytes to decide order.
  - `der_encode_setof(...)` flow:
    1. Verifies all list elements have identical `type` (required for `SET OF`), else `CRYPT_INVALID_ARG`.
    2. Encodes whole structure once using `der_encode_sequence_ex(..., LTC_ASN1_SETOF)` into temp buffer.
    3. Parses outer DER header length (`hdrlen`), scans child TLVs into `edges`.
    4. Sorts edges by comparator.
    5. Copies header + sorted child encodings to final output.
  - `#ifdef LTC_CLEAN_STACK`: optional zeroization of temp buffer.

- **Dependencies**
  - `tomcrypt.h` macros/utilities: `XCALLOC`, `XFREE`, `XMEMCMP`, `XMEMCPY`, `MIN`, `zeromem`.
  - `der_encode_sequence_ex` as initial encoder.
  - Uses `ptrdiff_t` for header-length arithmetic.

- **Integration role**
  - Provides canonical `SET OF` emission compatible with DER ordering requirements by sorting on serialized form rather than type metadata.

- **Risks / edge cases**
  - Relies on correct parsing of DER lengths from temporary buffer; malformed internal state could desync scan loop.
  - Comparator’s trailing-nonzero rule is unusual; verify against strict DER canonical ordering expectations in consuming code/tests.
  - Uses caller-provided `*outlen` to size temp buffer; if too small, initial encode fails (expected), but behavior depends on caller’s size negotiation pattern.
  - Potential mismatch risk if scanned element count (`x`) diverges from `inlen` (code assumes consistency).

- **Study notes**
  - Design intentionally does “encode-then-sort” to compare exact TLV bytes, which is stronger than type-based ordering.
  - Header is preserved byte-for-byte; only child element order is rewritten.

