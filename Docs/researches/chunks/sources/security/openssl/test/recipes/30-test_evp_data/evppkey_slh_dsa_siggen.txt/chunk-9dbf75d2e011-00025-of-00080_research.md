### Chunk Notes: `evppkey_slh_dsa_siggen.txt` (partial view)

**Purpose**
- This chunk is test-vector data for EVP_PKEY **SLH-DSA SHAKE-256f** signature generation in OpenSSL’s EVP data-driven test suite.
- It captures large known-answer cases where a fixed private key + input must produce an exact signature output.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`: signature generation is expected to be deterministic for these vectors.
- `Ctrl = message-encoding:0`: toggles message encoding behavior in the signer path.
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-256f:<hex>`: raw private key material per case (`..._153`, `..._154`, `..._155` appear here).
- `FIPSversion = >=3.5.0`: case is gated to FIPS provider/version support.
- `Sign-Message = SLH-DSA-SHAKE-256f:<case-id>`: binds the operation to algorithm + key label.
- `Extended-Test = 1`: marks these as extended/heavier vectors.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes (very large).

**Dependencies**
- OpenSSL EVP test recipe/parser framework (`30-test_evp_data` format).
- SLH-DSA implementation and provider wiring (including FIPS-capable path).
- Deterministic signing controls and message-encoding control handling.

**Integration role**
- Acts as regression/KAT coverage for SLH-DSA sign path correctness.
- Verifies provider control handling (`deterministic`, `message-encoding`) and exact byte-for-byte output stability across builds/providers (when version-gated conditions are met).

**Risks / maintenance concerns**
- Extremely large hex fixtures are hard to review and easy to corrupt (single-byte edit breaks case).
- Parser/line-format fragility: malformed separators or accidental wrapping can invalidate many downstream checks.
- Deterministic-output assumptions can fail if implementation/control semantics change.
- Runtime/memory cost is higher due to large `Input`/`Output` blobs and multiple extended cases.

**Study notes**
- The file follows a repeated stanza pattern: controls → key definition → gating → operation → input/output.
- Case labels (`SLH_DSA_SHAKE_256f_153..155`) suggest this is part of a long sequential vector corpus.
- This chunk starts/ends mid-stream, so it should be read as a partial slice of one continuous vector file rather than standalone cases.
