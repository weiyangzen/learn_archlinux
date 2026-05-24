# Research: sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/d754cd5e537e3cebfb64f135f0f5e7deae3d158b

Source group: `group-026557-ad41307c78d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/236266860e67b3305b8d5d06b62e72073671c338`
- **Purpose/role:** Mutated OCSP request seed for `gnutls_ocsp_req_import()` negative-path coverage.
- **Symbols/config:** 105-byte DER-like blob; starts from the common `30 67 30 65...` OCSP shape, but extension/nonce region is length-inconsistent.
- **Dependencies/integration:** Consumed by `gnutls_ocsp_req_parser_fuzzer.c` (import + full print on success).
- **Risks/study notes:** OpenSSL ASN.1 parse fails (`header too long`), so this is primarily a malformed-length parser stress case.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/24341f44324e377ed3503234a678a9cbbe172fe7`
- **Purpose/role:** Near-canonical corpus anchor for this fuzzer.
- **Symbols/config:** Valid 105-byte OCSP request structure; CertID uses SHA-1 OID, issuer name/key hashes, serial `0x1d`, and OCSP Nonce extension OID (`1.3.6.1.5.5.7.48.1.2`).
- **Dependencies/integration:** Drives the success path (`import` then `GNUTLS_OCSP_PRINT_FULL`).
- **Risks/study notes:** Useful baseline for byte-diffing other entries to understand targeted mutations.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/2a6cf95b242dc7077fa9aa8d897ffb04c035e115`
- **Purpose/role:** Valid-encoding variant of the baseline with algorithm/extension content tweaks.
- **Symbols/config:** Parses as DER; algorithm appears as numeric OID form (`1.3.14.2.3.26`), altered nonce payload.
- **Dependencies/integration:** Exercises tolerant OID handling and value decoding in OCSP request parsing.
- **Risks/study notes:** Good case for semantic-validation gaps (syntactically valid but atypical values).

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/3daba351bd2b37869b89be23174ed7879e43fc5e`
- **Purpose/role:** Deeply nested empty-sequence stress seed.
- **Symbols/config:** DER parses, but request body is mostly `SEQUENCE` nodes with zero lengths; extension OID is mutated/abnormal.
- **Dependencies/integration:** Targets recursion/iteration robustness in ASN.1 traversal before OCSP-specific semantic checks.
- **Risks/study notes:** High value for stack/loop boundary behavior and malformed-but-parseable trees.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/3eee1fde0ce1321a27dc340528594913ecb2dd3d`
- **Purpose/role:** Early-structure tag/length corruption seed.
- **Symbols/config:** 105-byte input with context-specific tag bytes near the top; ASN.1 parse fails (`header too long`).
- **Dependencies/integration:** Forces early rejection path in import logic.
- **Risks/study notes:** Useful for validating bounds checks around initial TBSCertList/Request parsing steps.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/446412fbe5b7c1fc09f143b244f3cce2a50f97e3`
- **Purpose/role:** Valid DER with semantically odd extension metadata.
- **Symbols/config:** CertID parses; responder hash mutated; extension OID decodes to unusual `0.5.5.48.1.7.6.43.1.2`, nonce payload starts `0d...`.
- **Dependencies/integration:** Exercises extension OID/value parsing beyond expected OCSP nonce profile.
- **Risks/study notes:** Good semantic-fuzz case for OID dispatch and extension-specific decoding paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/47c39b7cb8316d1fd3ecb00bb3809aa5863618a1`
- **Purpose/role:** Short malformed seed (45 bytes) for aggressive rejection-path coverage.
- **Symbols/config:** Contains unusual tags (`bf 00` etc.) and repeated literal bytes; ASN.1 parse fails (`too long`).
- **Dependencies/integration:** Tests minimal-input and malformed-tag handling in import routine.
- **Risks/study notes:** Good for guarding against over-read on short buffers with deceptive length fields.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/59e9de770d4394c3047c76ab0550077a34b0a6bc`
- **Purpose/role:** Tail-region mutation seed around extension sequences.
- **Symbols/config:** 105-byte baseline-like prefix; ASN.1 fails late with `header too long`; repeated short OID-like fragments in suffix.
- **Dependencies/integration:** Exercises parser behavior when extension block becomes internally inconsistent.
- **Risks/study notes:** Targets extension loop bounds and nested object length trust.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/60c5245a53e450c1d230fe53c5bb5cb302d0ca3b`
- **Purpose/role:** Parseable nested-empty-sequence variant of `3daba...`.
- **Symbols/config:** DER parses; many zero-length sequences; mutated extension OID and short OCTET STRING payload (`05 1a cc`).
- **Dependencies/integration:** Drives deeper tree walking plus edge handling for very short extension values.
- **Risks/study notes:** Useful for checking semantic parser resilience after structurally valid but meaningless nodes.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/75e512b8ad34d563614c7d6ca9bbd1ae697a0afa`
- **Purpose/role:** Another malformed extension-length variant from the canonical seed.
- **Symbols/config:** 105 bytes; prefix matches baseline; nonce/extension bytes altered; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Negative-path stress for post-CertID parsing.
- **Risks/study notes:** Likely redundant with `236...` but still useful if it reaches slightly different failure offsets.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/7e04ba2f1106fd02a3be5f8cee8c50fb21e8f087`
- **Purpose/role:** Valid DER with unusual extension semantics.
- **Symbols/config:** Parses; extension OID mutates to `0.0.0.9.0.0.43`, includes BOOLEAN critical flag and changed payload bytes.
- **Dependencies/integration:** Exercises optional critical-flag handling and non-standard extension OID processing.
- **Risks/study notes:** High semantic edge-case value despite syntactic validity.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/97673f67a515a406fb7b82a382be24e02b01b7d7`
- **Purpose/role:** Valid-encoding, high-semantic-noise test case.
- **Symbols/config:** `AlgorithmIdentifier` NULL replaced by `appl[2]`; extension OID mutated to very large numeric arc; OCTET payload contains printable text-like bytes.
- **Dependencies/integration:** Tests robustness of OID/object decoding and unexpected primitive tag acceptance.
- **Risks/study notes:** Good for finding logic that assumes strict RFC-conformant tag choices after DER validity.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/b01c5f6f40a9cc6f818a5b9e96bcc5b079c9e8bb`
- **Purpose/role:** Tag-substitution corruption case.
- **Symbols/config:** OCTET STRING tags/lengths replaced (`24`, `28`, etc.); parse fails (`header too long`).
- **Dependencies/integration:** Exercises parser recovery from wrong primitive/constructed class transitions.
- **Risks/study notes:** Valuable for detecting state-machine desynchronization on tag-class confusion.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/b370016f4d24b419caa769e0cf702a3dedbb3dde`
- **Purpose/role:** Valid DER variant preserving general OCSP layout.
- **Symbols/config:** Extension OID still OCSP Nonce; nonce value bytes replaced with hash-like material.
- **Dependencies/integration:** Drives success path with altered but plausible nonce body.
- **Risks/study notes:** Good for print/format routines after successful import.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/b5afe5ebb506276b154ff573fe14d77d1536d3a9`
- **Purpose/role:** DER-parseable but object-encoding-corrupt extension test.
- **Symbols/config:** OpenSSL shows `BAD OBJECT` for extension OID region; trailing OCTET STRING length/value also mutated.
- **Dependencies/integration:** Targets OID decoder hardening and error propagation when ASN.1 tree exists but object IDs are invalid.
- **Risks/study notes:** Strong candidate for subtle parser bugs (accepted outer structure, invalid inner object).

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/b8f8e441f10d3d76846bdda33bba6cada4c24722`
- **Purpose/role:** Aggressive OID/tag mutation seed.
- **Symbols/config:** Algorithm OID bytes altered (`2b 24 ...`), OCTET tags switched; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Negative-path coverage for algorithm/CertID decoding.
- **Risks/study notes:** Useful for OID parser bounds and malformed identifier rejection.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/b9accd6be3ebbf0f0af20e9e84da4bb3906a2b3d`
- **Purpose/role:** Extension-tail corruption variant (very similar class to `59e9...`).
- **Symbols/config:** Baseline-like prefix with repeated short OID-like fragments in suffix; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Exercises malformed extension list traversal.
- **Risks/study notes:** Potential corpus redundancy; keep if coverage differs at runtime.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/c802c281f75529ad86cf75063c0a4518f0695f63`
- **Purpose/role:** OID-focused malformed-tail seed.
- **Symbols/config:** Multiple algorithm OID fragments injected in extension area; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Stresses OID parsing in nested extension contexts.
- **Risks/study notes:** Good for catching loops over malformed extension entries.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/cb896a405fae5aeb71641128f2bff9071e3e13a5`
- **Purpose/role:** Nested-empty-sequence plus malformed-tail hybrid.
- **Symbols/config:** Shares zero-length-sequence-heavy prefix with `3daba.../60c...`; suffix breaks ASN.1 (`header too long`).
- **Dependencies/integration:** Combines deep-tree traversal stress with terminal corruption.
- **Risks/study notes:** Useful for ensuring parser exits cleanly after substantial partial traversal.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/d754cd5e537e3cebfb64f135f0f5e7deae3d158b`
- **Purpose/role:** Length/content mismatch case in extension payload.
- **Symbols/config:** Baseline-like body; extension OCTET content heavily zeroed/shifted; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Targets buffer-length accounting in extension value handling.
- **Risks/study notes:** Good candidate for off-by-one and short-read guard validation.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/da01bf15b37198f6ca50c2ce3eb82e29393eec73`
- **Purpose/role:** Invalid object encoding seed with mixed zeroing.
- **Symbols/config:** Algorithm bytes mutated (`... 2b 0e 23 02 1b ...`); OpenSSL reports `invalid object encoding` then `too long`.
- **Dependencies/integration:** Exercises OID decode failure handling very early in CertID parsing.
- **Risks/study notes:** High-value for hardening object identifier decoder paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/e04a7d330c51bc92accc86b2542d38c4049b79e4`
- **Purpose/role:** Minimal malformed input seed (8 bytes).
- **Symbols/config:** Tiny nested-sequence stub (`30 01 30 01 a1 01 9f 08`), invalid declared lengths.
- **Dependencies/integration:** Fast rejection path and short-buffer handling.
- **Risks/study notes:** Important for guarding parser against tiny crafted inputs with misleading lengths.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/e2d81fd9d85cd5e46fa75530116d31b9d12c5123`
- **Purpose/role:** Extension block corruption with mixed tag and value mutations.
- **Symbols/config:** 105-byte baseline-derived sample; mutated issuer hash bytes and tail with zero-heavy segment; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Stresses transition from CertID to requestExtensions parsing.
- **Risks/study notes:** Useful for parser state cleanup after partial successful decodes.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/e2f2e7bcedfb47b31101c9fb07da03f9f1abcecd`
- **Purpose/role:** Repeated malformed OID-fragment tail variant (same mutation family as `c802...`).
- **Symbols/config:** Prefix resembles canonical seed; suffix contains repeated OID-like chunks; ASN.1 fails (`header too long`).
- **Dependencies/integration:** Negative-path coverage for extension iterator/object reader.
- **Risks/study notes:** Possible duplicate behavior; compare coverage before pruning.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/ee21b9fd3134d15a6403d245355d7e5c8546de16`
- **Purpose/role:** AlgorithmIdentifier byte-order/tag scramble case.
- **Symbols/config:** Algorithm OID region reordered (`06 05 02 03 05 2b 0e 1a ...` style); multiple malformed OIDs in tail; ASN.1 fails.
- **Dependencies/integration:** Hits algorithm parsing and downstream extension handling with bad object IDs.
- **Risks/study notes:** Useful for robustness against non-canonical/invalid OID encodings.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/f1fbfd11bd1080934a4a40a381423c83d98296a9`
- **Purpose/role:** Smallest malformed seed here (2 bytes).
- **Symbols/config:** Just `30 f9` (SEQUENCE with impossible long length for available bytes).
- **Dependencies/integration:** Immediate length-check rejection path.
- **Risks/study notes:** Essential sanity-check case for top-level DER length validation.

### FILE: `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in/f933b39ab440a42cdc17dbc0187a321c4962a101`
- **Purpose/role:** Multi-field corruption seed with high-entropy/tail garbage.
- **Symbols/config:** Algorithm OID/tag bytes mutated (`26 0e 10 00...`), OCTET/length mutations and mixed printable/binary suffix; ASN.1 fails.
- **Dependencies/integration:** Broad malformed-field coverage across CertID and extension sections.
- **Risks/study notes:** Good fuzz diversity input; likely explores parser error paths not reached by simpler length-only corruptions.

