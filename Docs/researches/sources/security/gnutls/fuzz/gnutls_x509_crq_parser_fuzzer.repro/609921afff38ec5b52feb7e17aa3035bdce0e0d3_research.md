# Research: sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.repro/609921afff38ec5b52feb7e17aa3035bdce0e0d3

Source group: `group-026613-86eadaca844f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.repro/3e94dcdff862ef5d6db8b5cc8e59310b5f0cdfe2`

- **Purpose**: Malformed DER CSR repro input for `gnutls_x509_crq_parser_fuzzer`; intended to keep parser/pretty-printer crash fixes covered.
- **Important symbols/config**: Exercised by `LLVMFuzzerTestOneInput()` in `gnutls_x509_crq_parser_fuzzer.c`, mainly `gnutls_x509_crq_import(..., GNUTLS_X509_FMT_DER)` and, on success, `gnutls_x509_crq_print(..., GNUTLS_CRT_PRINT_FULL)`.
- **Observed structure**: Same outer length/frame as the valid sibling sample (830 bytes), but heavily corrupted internals:
  - version INTEGER encoded as long-form zero-length (`02 81 00`) -> `BAD INTEGER`.
  - subject OIDs/strings replaced by space bytes (`0x20`), first OID decodes as nonsensical `0.32.32.32`.
  - parse fails early with ASN.1 header errors.
- **Dependencies touched**: GnuTLS X.509 CSR parser path, underlying ASN.1 decoder behavior (libtasn1/OpenSSL shows equivalent structural failures).
- **Integration role**: Negative regression seed in `.repro` corpus for the CSR parser fuzzer target configured in `fuzz/Makefile.am`.
- **Risks**:
  - malformed length/header handling (`header too long`, `bad object header`) is a classic memory-safety/DoS surface.
  - early-fail samples may under-exercise deeper extension decoding unless paired with near-valid seeds.
- **Study notes**:
  - This file is a mutation of the second sample (724 differing byte positions).
  - Useful for boundary checks around ASN.1 tag/length decoding and graceful error propagation.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.repro/609921afff38ec5b52feb7e17aa3035bdce0e0d3`

- **Purpose**: Near-valid DER PKCS#10 CSR repro that reaches deeper parsing (especially requested extensions) before failing.
- **Important symbols/config**: Same harness path as above; relevant because it can pass initial `gnutls_x509_crq_import` stages farther than purely random input, stressing `crq_print`-reachable fields.
- **Observed structure**:
  - recognizable subject DN (`CN=Cindy Lauper`, `OU=sleeping dept.`, `O=Koko inc.`, `ST=Attiki`, `C=GR`, `UID=clauper`).
  - RSA public key algorithm block present.
  - includes `Extension Request` attribute with malformed extension encodings; OpenSSL reports `BAD BOOLEAN` in extension sequence.
- **Dependencies touched**: X.509 CSR attribute/extension parsing, extension request handling, and downstream print/format logic.
- **Integration role**: High-value repro seed for “parse deep then fail” behavior, complementary to the hard-corrupt sample above.
- **Risks**:
  - malformed extension payloads can expose parser inconsistencies between import and print paths.
  - extension OID/value decoding is a frequent bug hotspot (length/type confusion).
- **Study notes**:
  - Good candidate for minimization by extension block while preserving failure mode.
  - Keep paired with structurally similar valid CSR seeds to improve mutation quality and coverage depth.

