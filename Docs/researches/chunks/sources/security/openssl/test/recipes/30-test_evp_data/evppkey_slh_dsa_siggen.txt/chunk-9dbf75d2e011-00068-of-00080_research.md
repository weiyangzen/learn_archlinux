## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00068-of-00080)

### Purpose
This chunk is part of OpenSSL EVP data-driven **SLH-DSA signature generation** vectors (algorithm `SLH-DSA-SHA2-256s`). It feeds known inputs + key material + controls into the EVP test harness and checks produced signatures against expected hex outputs.

### Important symbols / configuration seen
- `Ctrl = hextest-entropy:<hex>`: injects deterministic test entropy so randomized signing can be replayed.
- `Ctrl = deterministic:0`: marks these vectors as non-deterministic mode (but stabilized by supplied entropy).
- `Ctrl = message-encoding:1`: input message is hex-encoded binary data.
- `Ctrl = hexcontext-string:<hex>`: provides a context string for signing (SLH-DSA context-aware mode).
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>`: raw private key fixture.
- `FIPSversion = >=3.5.0`: vector is gated to FIPS provider versions supporting this feature.
- `Sign-Message = SLH-DSA-SHA2-256s:<key-id>`: operation to execute with referenced key.
- `Extended-Test = 1`: marks heavier/extended vector coverage.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes.

### What this chunk specifically contains
- It starts/ends inside large hex blocks (partial boundary), then clearly includes complete vector records for:
  - `SLH_DSA_SHA2_256s_508`
  - `SLH_DSA_SHA2_256s_509`
  - `SLH_DSA_SHA2_256s_510`
  - `SLH_DSA_SHA2_256s_511`

### Dependencies and integration role
- Consumed by OpenSSL EVP test framework in recipe `30-test_evp_data`.
- Requires SLH-DSA keymgmt/signature implementations and parser support for `Ctrl` directives.
- FIPS-gated execution means coverage depends on provider/version at test runtime.
- Acts as regression/KAT-like coverage for provider behavior under explicit entropy/context controls.

### Risks / maintenance concerns
- Extremely long hex payloads are fragile; one-byte corruption can invalidate vectors.
- `deterministic:0` plus entropy control is easy to misconfigure, causing flaky/non-reproducible failures.
- FIPS version gating can silently skip these tests in some environments.
- Context/message-encoding fields are critical; parser mismatches can cause misleading failures.

### Study notes
- Treat each stanza as a structured test case (`Ctrl*`, key, gate, op, input, expected output).
- For debugging, first verify parser interpretation of `message-encoding` and `hexcontext-string`.
- If failures appear only in FIPS runs, check version gate satisfaction and provider selection before vector contents.
