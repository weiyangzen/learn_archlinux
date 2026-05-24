### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes `3670016-3932160`)

**Purpose**
- This chunk is part of OpenSSL’s data-driven EVP signature verification tests for SLH-DSA (SHAKE variants), mainly exercising verify behavior with malformed and valid signatures.

**Important symbols / configuration**
- `PublicKeyRaw = <alias>:<algorithm>:<hex>` defines inline public keys used by later verify cases.
- `Verify-Message-Public = <alg>:<key-alias>` binds the verify operation to a named key.
- `Input = <hex>` is the message bytes; `Output = <hex>` is the signature bytes under test.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>` provide algorithm/test controls.
- `Result = VERIFY_ERROR` marks expected negative outcomes.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.

**What this chunk specifically covers**
- Multiple **negative** SLH-DSA SHAKE-128f cases (`..._95` to `..._97`) with comments like:
  - `# modified signature - R`
  - `# invalid signature - too large`
- One explicit **positive** SHAKE-128f case (`..._98`): “valid signature and message - signature should verify successfully” (no `VERIFY_ERROR` line shown for that case).
- Transition into SHAKE-192f (`..._113`) with another negative case (`# modified signature - SIGHT`) expecting verify failure.
- The chunk starts/ends mid-record boundaries, so neighboring case context is incomplete.

**Dependencies / integration role**
- Consumed by OpenSSL’s EVP test recipe runner (`30-test_evp_data`) via its key/value vector parser.
- Validates provider-level SLH-DSA verify paths (including FIPS-gated behavior) without handwritten test code per case.

**Risks / maintenance concerns**
- Extremely long hex blobs are fragile: a single byte edit can silently invalidate intent.
- Partial-record chunking makes manual review error-prone.
- Mixed positive/negative vectors in one dense block increase risk of misreading expected outcomes.
- Version gating (`>=3.5.0`) can hide regressions on older CI environments by skipping cases.

**Study notes**
- Treat each block as: key material + operation selector + message/signature + controls + expected result.
- For debugging, isolate one case by alias (`SLH_DSA_SHAKE_*_<id>`) and replay with `pkeyutl`/EVP test harness settings matching `Ctrl` values.

