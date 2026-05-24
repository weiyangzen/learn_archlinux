# Research: sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/choice/der_decode_choice.c

Source group: `group-020229-bc6f532db054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/pk/asn1/der/choice/der_decode_choice.c`

**Purpose**
- Implements `der_decode_choice(...)` for ASN.1 DER `CHOICE` decoding in LibTomCrypt (`#ifdef LTC_DER`).
- Tries each candidate entry in an `ltc_asn1_list` until one decoder succeeds, marks that entry as `used`, and reports consumed length via `*inlen`.

**Important symbols / behavior**
- `der_decode_choice(const unsigned char *in, unsigned long *inlen, ltc_asn1_list *list, unsigned long outlen)`.
- Input validation via `LTC_ARGCHK` and minimum packet check (`*inlen < 2` => `CRYPT_INVALID_PACKET`).
- Initializes all `list[x].used = 0` before matching.
- Per-type dispatch on `list[x].type`:
  - Primitive/string/OID/integer types call `der_decode_*` then `der_length_*` to recompute encoded size `z`.
  - `BIT_STRING`, `RAW_BIT_STRING`, `OCTET_STRING`, text types, OID update `list[x].size` with decoded element length.
  - `UTCTIME` and `GENERALIZEDTIME` use in/out `z` directly from dedicated decoders.
  - `SET/SETOF/SEQUENCE` routed through `der_decode_sequence` + `der_length_sequence`.
- On first success: set `used`, update `*inlen = z`, return `CRYPT_OK`.
- If no candidates match: `CRYPT_INVALID_PACKET`.
- Unsupported/invalid CHOICE entries (`CHOICE`, `CONSTRUCTED`, `CONTEXT_SPECIFIC`, `EOL`) return `CRYPT_INVALID_ARG` immediately.

**Dependencies**
- Heavy reliance on LibTomCrypt ASN.1 helpers from `tomcrypt.h`: all `der_decode_*`, `der_length_*`, `ltc_asn1_list`, error codes.
- Assumes each `list[x].data` points to appropriately typed/allocated output storage and `list[x].size` is initialized for bounded decodes.

**Integration role**
- Core polymorphic decoder used where ASN.1 schema allows alternative types.
- Serves as a selector layer above concrete type decoders, normalizing success state (`used` flag + consumed byte count).

**Risks / edge cases**
- `LTC_ASN1_NULL` branch checks `in[x]`/`in[x+1]` instead of `in[0]`/`in[1]`; since `x` is list index, this is suspicious and can mis-parse or read wrong bytes as `x` grows.
- Matching is first-success wins; ambiguous candidate sets depend on list ordering.
- Immediate `CRYPT_INVALID_ARG` on disallowed type entries aborts scan even if later entries could match.
- Length is recomputed post-decode (`der_length_*`), so any mismatch between decoder acceptance and length routine behavior can affect consumed-size reporting.

**Study notes**
- Compare with sibling `der_encode_choice`/other DER dispatchers to verify consistency of `used` and `size` semantics.
- Audit callers for CHOICE list ordering and preallocated buffer sizing (`list[x].size` contract).
- Validate whether the `NULL` case indexing is a known upstream bug or local divergence.

