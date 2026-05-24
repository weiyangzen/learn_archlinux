### File: [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt)

**Purpose (in this chunk)**
- Data-only ACVP-derived SLH-DSA signature-generation vectors for OpenSSL `evp_test`.
- This slice is a dense run of large test vectors, including `SLH-DSA-SHAKE-256s`, `SLH-DSA-SHA2-128s`, and start of `SLH-DSA-SHA2-192s` cases (IDs around `570`–`590`).

**Important symbols / configuration**
- `PrivateKeyRaw = <key-id>:<algorithm>:<hex>`: defines named private key material.
- `FIPSversion = >=3.5.0`: gates vectors to FIPS-capable builds/version.
- `Sign-Message = <algorithm>:<key-id>`: invokes sign operation using a named key.
- `Extended-Test = 1`: marks extended/large vector cases.
- `Input` / `Output`: message bytes and expected signature bytes.
- `Ctrl` options seen here:
  - `deterministic:0` (randomized signing mode vectors),
  - `message-encoding:0|1`,
  - `hexcontext-string:<hex>`,
  - `hextest-entropy:<hex>` (fixed entropy injection for reproducible nondeterministic outputs).

**Dependencies**
- Consumed by OpenSSL’s data-driven EVP test harness (`evp_test` path in `test/recipes/30-test_evp_data` flow).
- Depends on SLH-DSA algorithm support and FIPS gating behavior in OpenSSL 3.5+.

**Integration role**
- Verifies sign-generation correctness across parameter sets and control combinations (encoding mode/context/entropy).
- Acts as regression corpus for provider + EVP_PKEY sign path behavior, especially for long signatures and randomized signing.

**Risks / fragility**
- Chunk starts/ends mid-stream (partial view), so first giant hex line appears to be continuation data; easy to misread as malformed if viewed alone.
- Extremely long single-line hex vectors are prone to accidental truncation/whitespace corruption.
- `message-encoding` and `hexcontext-string` coupling is subtle; parser or control-handling regressions can silently alter expected signatures.
- `deterministic:0` relies on test entropy controls; missing entropy plumbing would cause flaky mismatches.

**Study notes**
- Treat each case as: key declaration -> optional `Ctrl` lines -> `Sign-Message` block -> `Input`/`Output`.
- For debugging failures, first compare control lines (`deterministic`, `message-encoding`, `hexcontext-string`, entropy) before key/message bytes.
- Given the size, line-oriented tooling (`rg`, strict hex-length checks) is essential for safe maintenance.
