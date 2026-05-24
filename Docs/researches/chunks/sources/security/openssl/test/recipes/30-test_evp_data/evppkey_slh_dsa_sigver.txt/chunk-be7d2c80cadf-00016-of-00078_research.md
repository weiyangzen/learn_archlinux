### CHUNK Research Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00016-of-00078`)

**Purpose**
- This chunk is part of EVP data-driven signature verification tests for `SLH-DSA-SHAKE-192f`.
- It mixes negative and positive verification vectors, with explicit comments like `# invalid signature - too large` and `# valid signature and message - signature should verify successfully`.

**Important symbols / configuration**
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>` selects verify op + algorithm + key reference.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-192f:<hex>` defines raw public keys (seen: `_114`, `_115`, `_116`).
- `Input = <hex>` and `Output = <hex>` carry large hex payloads for message/signature test material (verify-direction semantics inferred from recipe naming and key).
- `Result = VERIFY_ERROR` is present for invalid cases, indicating expected failure.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...` configure deterministic/encoding/context behavior per case.

**Dependencies**
- OpenSSL EVP test harness/parser for recipe files (`30-test_evp_data` flow).
- Provider implementation supporting `SLH-DSA-SHAKE-192f` verify path.
- FIPS/provider version handling for `>=3.5.0` conditional execution.

**Integration role**
- Validates provider-level SLH-DSA verification behavior in regression/KAT-style coverage.
- Ensures oversized/invalid signatures are rejected (`VERIFY_ERROR`) and valid vectors are accepted.
- Uses per-case key IDs and control metadata to keep vectors reproducible and isolated.

**Risks / fragility**
- Extremely long hex blobs increase parser/line-handling brittleness and make manual review error-prone.
- Chunk starts/ends mid-stream, so case boundaries can be ambiguous without surrounding lines.
- `FIPSversion` gating can hide failures on older or differently configured environments.
- If `Ctrl` field semantics change, reproducibility and expected results may drift.

**Study notes**
- Verify in adjacent chunks whether successful cases omit `Result` (implicit success) or set explicit success status.
- Confirm exact meaning of `message-encoding:1` and `hexcontext-string` in SLH-DSA verify tests.
- Cross-check key ID lifecycle (`_114` onward) to ensure each `Verify-Message-Public` references a defined `PublicKeyRaw` in-scope.
