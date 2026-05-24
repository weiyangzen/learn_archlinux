### Chunk Research Notes: `evppkey_slh_dsa_siggen.txt` (partial view)

**Purpose**
- This chunk is a data-driven test vector segment for SLH-DSA signature generation in OpenSSL EVP tests.
- It defines expected signing outputs for specific SLH-DSA parameter sets, including deterministic/context-aware signing behavior.

**Important symbols / configuration fields**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex-key>`: inline private key material for each test case.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version scope.
- `Sign-Message = <alg-name>:<key-id>`: binds algorithm + key alias for the sign operation.
- `Input = <hex>`: message bytes to sign (both short and very large inputs appear).
- `Output = <hex>`: expected signature bytes.
- `Ctrl = deterministic:1`: requires deterministic signing mode.
- `Ctrl = message-encoding:1`: enforces message-encoding behavior in signing path.
- `Ctrl = hexcontext-string:<hex or empty>`: explicit signing context (non-empty and empty cases both appear).
- `Extended-Test = 1`: marks longer/expanded vector cases.

**Observed algorithm coverage in this chunk**
- `SLH-DSA-SHA2-192f` case(s), e.g. `SLH_DSA_SHA2_192f_26`.
- `SLH-DSA-SHA2-256f` case(s), e.g. `SLH_DSA_SHA2_256f_39`, `_40`.

**Dependencies**
- OpenSSL EVP test harness/parser for `evppkey_*` recipe files.
- SLH-DSA implementation/provider support (including deterministic + context controls).
- FIPS-capable configuration matching the `>=3.5.0` gate.

**Integration role**
- Acts as oracle data for recipe-based regression tests (`30-test_evp_data` flow).
- Verifies exact byte-level reproducibility of SLH-DSA signatures under specific controls and contexts.
- Confirms algorithm-name routing and parameter-set handling in EVP PKEY operations.

**Risks / maintenance concerns**
- Very large hex blobs are brittle and hard to review; easy to introduce truncation/copy errors.
- Deterministic expected outputs can break if implementation semantics change (context handling, encoding rules, provider behavior).
- Format sensitivity: minor field/name/order mistakes can cause parser/test failures.
- High merge-conflict likelihood in monolithic vector files.

**Study notes**
- Treat this as structured test DSL, not prose: parse by case boundaries around `PrivateKeyRaw`/`Sign-Message`/`Input`/`Output`.
- Track control combinations (`deterministic`, `message-encoding`, `hexcontext-string`) as the key behavioral axis.
- Distinguish normal vs `Extended-Test` vectors when debugging failures/perf differences.

