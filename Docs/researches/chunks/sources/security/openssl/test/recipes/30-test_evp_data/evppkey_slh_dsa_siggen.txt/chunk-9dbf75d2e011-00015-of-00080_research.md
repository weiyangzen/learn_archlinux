### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00015-of-00080)

**Purpose**
- This chunk is a dense set of **EVP test vectors** for **SLH-DSA signature generation** (post-quantum signature scheme variants).
- It validates that signing outputs match fixed known-answer vectors under deterministic settings.

**What appears in this chunk**
- Repeating test-case records with fields like:
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:0`
  - `PrivateKeyRaw = <test-id>:<alg-name>:<hex-key>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = <alg-name>:<key-id>`
  - `Extended-Test = 1` (present on some cases)
  - `Input = <message-hex>`
  - `Output = <signature-hex>`
- Algorithms seen here:
  - `SLH-DSA-SHA2-128f` (`SLH_DSA_SHA2_128f_120`, `_121`)
  - `SLH-DSA-SHA2-192f` (`SLH_DSA_SHA2_192f_122`, `_123`)

**Important symbols/configuration**
- `deterministic:1`: signatures are expected to be reproducible byte-for-byte for KAT validation.
- `message-encoding:0`: test input is treated as raw/binary hex message data.
- `FIPSversion >=3.5.0`: these vectors are gated to newer FIPS-capable builds.
- `Extended-Test = 1`: marks heavier/extended cases (likely larger vectors or extra coverage).

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP data-driven test harness in the `30-test_evp_data` recipe path.
- Depends on:
  - SLH-DSA provider implementation being available.
  - EVP sign path for these algorithm identifiers.
  - FIPS/provider version logic honoring `FIPSversion` constraints.
- Role in suite: regression and conformance checks for PQ signature generation outputs.

**Risks / maintenance concerns**
- Extremely long hex blobs are fragile; a single character error invalidates vectors.
- Chunk begins/ends mid-stream (partial file view), so some records may be incomplete at boundaries.
- Deterministic KATs can fail if internal domain-separation/encoding behavior changes, even if algorithm code is otherwise functional.
- Version gating can hide coverage on older CI/FIPS configurations.

**Study notes**
- This file is structured as sequential blocks; parsing by field names is straightforward despite size.
- For auditing, validate each block by:
  1. matching `PrivateKeyRaw` ID to `Sign-Message`,
  2. confirming algorithm family consistency (`128f` vs `192f`),
  3. checking `Input`/`Output` lengths against expected SLH-DSA parameter-set sizes.
- Because this is a chunk view, verify upstream/downstream continuity in the full file before editing vectors.
