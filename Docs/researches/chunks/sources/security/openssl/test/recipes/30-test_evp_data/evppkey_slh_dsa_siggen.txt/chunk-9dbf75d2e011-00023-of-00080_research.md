## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00023-of-00080)

**Purpose**
- This chunk is vector data for EVP PKEY signature-generation tests, specifically SLH-DSA with SHAKE parameter sets.
- It defines deterministic sign cases with fixed private keys, inputs, and expected signature outputs.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`: requests deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:0`: controls how input message bytes are interpreted during signing (raw/encoded mode control in test harness context).
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`: raw private key material for each case.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS builds/version support.
- `Sign-Message = <alg-name>:<case-id>`: links algorithm + key fixture for the operation.
- `Extended-Test = 1`: marks these as extended/long test vectors.
- `Input = <hex>` and `Output = <hex>`: message and expected signature bytes.
- Cases visible here include `SLH_DSA_SHAKE_192f_148`, `_149`, and `SLH_DSA_SHAKE_256f_150`.

**Dependencies / execution path**
- Consumed by OpenSSL’s EVP test framework in the `30-test_evp_data` recipe path.
- Depends on SLH-DSA support in providers and test harness parsing of `evppkey_*` vector files.
- FIPS gating implies dependence on provider/version capability negotiation at runtime.

**Integration role**
- Acts as regression and conformance coverage for SLH-DSA signature generation in EVP, including FIPS-conditioned behavior.
- Validates byte-for-byte determinism and algorithm-specific output stability for large-message inputs.

**Risks / maintenance concerns**
- Very large inline hex vectors are fragile: easy to corrupt, hard to review diffs.
- Tight deterministic-output assertions can break with implementation/encoding changes, even when cryptographically valid.
- `FIPSversion` gating can hide regressions on non-matching environments.
- This is a partial chunk; boundaries cut through data, so full case completeness must be confirmed in the full file.

**Study notes**
- Treat each case as a record: controls → key fixture → operation declaration → input/output.
- Cross-check algorithm labels (`SLH-DSA-SHAKE-192f`, `...256f`) against provider name mapping to avoid false negatives from naming drift.
- Because chunk starts mid-stream, verify preceding/trailing records for case count and any file-level defaults not visible here.
