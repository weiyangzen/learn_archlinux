## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00048/00080`)

**Purpose**
- This chunk is a large block of **SLH-DSA signature-generation test vectors** for OpenSSL’s EVP test framework.
- It validates that signing outputs match fixed expected signatures under controlled entropy/context inputs.

**Important symbols / configuration seen**
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-<param-set>:<hex>`
- `Sign-Message = SLH-DSA-SHAKE-<param-set>:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = deterministic:0`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>` (sometimes empty)
- `FIPSversion = >=3.5.0`
- `Extended-Test = 1`
- Param sets in this chunk include `SLH-DSA-SHAKE-128f` and later `SLH-DSA-SHAKE-192f`.

**Dependencies / integration role**
- Consumed by OpenSSL EVP data-driven tests (the `30-test_evp_data` recipe path indicates EVP parser/executor integration).
- Depends on provider-side SLH-DSA implementation and control handling (`entropy`, context string, encoding).
- `FIPSversion` gating ties vectors to FIPS-capable behavior/version constraints.

**Risks / maintenance concerns**
- Very large hex vectors are fragile: minor formatting or parser-rule mistakes can break many tests.
- `deterministic:0` would normally imply variability, so reproducibility relies on fixed `hextest-entropy`; any entropy-control behavior drift can cause false regressions.
- Version gating (`>=3.5.0`) can cause silent skips in older environments if not tracked.

**Study notes**
- Treat each block as an independent known-answer test case keyed by `case-id`.
- Focus on how `Ctrl` fields alter signing behavior, especially entropy and context.
- The chunk appears to be from a high-volume conformance dataset rather than handcrafted unit tests, so parser correctness and provider interoperability are central.
