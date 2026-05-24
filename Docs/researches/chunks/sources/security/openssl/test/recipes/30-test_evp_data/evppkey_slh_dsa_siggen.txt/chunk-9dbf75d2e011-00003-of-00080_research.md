## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00003-of-00080`)

**Purpose**
- This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`).
- It contains long known-answer style cases mapping `Input` message bytes to expected `Output` signatures for `SLH-DSA-SHA2-192f`.

**Important symbols/configuration seen**
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-192f:<hex>` defines per-case raw private keys.
- `Sign-Message = SLH-DSA-SHA2-192f:<case-id>` binds operation + key case.
- `Ctrl = deterministic:1` requests deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:1` and `Ctrl = hexcontext-string:<hex>` add algorithm/context controls for these sign operations.
- `FIPSversion = >=3.5.0` gates execution to newer FIPS-capable versions.
- `Extended-Test = 1` marks these as extended/large tests.
- Repeated `Input = <hex>` / `Output = <hex>` pairs are the core KAT payloads.

**Dependencies and integration role**
- Consumed by the EVP test harness in recipe `30-test_evp_data`; parsed as structured test records.
- Depends on SLH-DSA support in providers and the EVP_PKEY control path.
- Version gate indicates reliance on behavior/config introduced by FIPS 3.5.0+.

**Risks**
- Chunk begins/ends mid-stream, so boundary integrity matters; any truncation/newline corruption breaks parsing.
- Extremely large hex blobs increase risk of copy/edit mistakes and difficult diff review.
- Deterministic/context controls are provider-sensitive; mismatches can cause false negatives.
- `FIPSversion` gating can hide regressions when run on older environments (tests skipped).

**Study notes**
- Treat this file as data-driven KAT definitions rather than logic code.
- For debugging failures, first verify: selected case-id, parsed `Ctrl` options, and exact hex length of `Input`/`Output`.
- Compare failures against version/provider selection before suspecting algorithm implementation bugs.
