## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is EVP test-data for **SLH-DSA signature generation** KAT-style checks.
- It validates that signing outputs exact expected hex signatures for specific private keys, messages, and controls.

**Observed structure in this chunk**
- Large hex blocks (likely prior/ongoing `Output` or context data), then repeated per-test records:
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:<hex>`
  - `PrivateKeyRaw = <label>:<algorithm>:<hex>`
  - `FIPSversion = >=3.5.0` (on many cases)
  - `Sign-Message = <algorithm>:<key-label>`
  - `Extended-Test = 1` (present on some)
  - `Input = <hex message>`
  - `Output = <hex signature>`

**Important symbols/configuration**
- Algorithms seen:
  - `SLH-DSA-SHAKE-192f` (`SLH_DSA_SHAKE_192f_81`, `_82`, `_83`)
  - `SLH-DSA-SHAKE-256f` (`SLH_DSA_SHAKE_256f_96`)
- Deterministic mode is explicitly enabled, making signature output byte-stable for vector comparison.
- `message-encoding:1` and `hexcontext-string` indicate domain/context binding is part of the signed input processing path.
- `FIPSversion >=3.5.0` gates execution to compatible FIPS-capable builds.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP data-driven test framework (recipe under `30-test_evp_data`).
- Depends on SLH-DSA key/sign implementation and EVP_PKEY sign plumbing, including context-string handling.
- Serves as regression coverage for provider/FIPS behavior and exact output compatibility.

**Risks / maintenance concerns**
- Very large inline vectors are hard to review and easy to corrupt via formatting or truncation.
- Deterministic output checks are brittle to intentional encoding/domain-separation changes.
- FIPS-version gating can hide failures on non-matching environments (tests skipped, not failed).
- Partial chunk begins/ends mid-stream; accidental line-wrap or truncation would break parser expectations.

**Study notes**
- Treat this file as declarative test grammar, not code.
- When debugging failures, first verify:
  1. parser field boundaries (`Ctrl`, `PrivateKeyRaw`, `Input`, `Output`);
  2. algorithm/key label pairing in `Sign-Message`;
  3. deterministic/context controls are applied identically in implementation.
