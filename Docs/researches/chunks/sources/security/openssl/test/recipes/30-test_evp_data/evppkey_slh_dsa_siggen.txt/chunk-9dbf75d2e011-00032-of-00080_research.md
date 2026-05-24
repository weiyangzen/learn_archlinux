## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (bytes 8126464–8388608)

### Purpose
- This chunk is a large set of EVP test vectors for **SLH-DSA signature generation** (SHAKE parameter sets), used to verify deterministic signing behavior and exact expected signature bytes.

### Important Symbols / Configuration
- `PrivateKeyRaw = <case-id>:<algorithm>:<hexkey>` defines per-case private key material.
- `Sign-Message = <algorithm>:<case-id>` triggers a sign operation using the named key.
- `Input = <hex>` is the message to sign.
- `Output = <hex>` is the expected signature output (KAT-style exact match).
- `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds/providers at or above that version.
- `Ctrl = deterministic:1` enforces deterministic signing mode for reproducible vectors.
- `Ctrl = message-encoding:1` indicates encoded/hex message handling mode in the EVP test harness.
- `Ctrl = hexcontext-string:<hex-or-empty>` sets optional context data; this chunk includes both populated and empty context cases.
- `Extended-Test = 1` appears on some entries, marking expanded/long-form cases.

### Dependencies
- Parsed by OpenSSL’s EVP test framework (`evp_test`) through the `30-test_evp_data` recipe.
- Depends on provider support for SLH-DSA variants shown here (`SLH-DSA-SHAKE-192s`, `SLH-DSA-SHAKE-256s`).
- Depends on FIPS/provider version logic due to explicit `FIPSversion` constraints.

### Integration Role
- Acts as conformance regression data: if SLH-DSA signing logic, encoding, context handling, or provider behavior changes, these vectors detect drift immediately.
- Bridges algorithm implementation and test harness parser semantics (key loading, control flags, sign operation wiring).

### Risks
- Very large inline hex payloads are hard to review and easy to corrupt via whitespace/truncation/edit mistakes.
- Chunk begins/ends mid-stream, so accidental record boundary damage is a practical maintenance risk.
- `hexcontext-string` variability (present vs empty) can expose parser edge cases.
- Deterministic vectors may fail if provider defaults or RNG/signing mode behavior changes unexpectedly.

### Study Notes
- This slice includes multiple sequential case IDs (`..._237` to `..._239`, `..._252` to `..._253`), suggesting systematic coverage across parameter sets.
- Compare signature lengths and key lengths between `192s` and `256s` entries to validate parameter-set-specific sizing expectations.
- Use these records as canonical examples when adding new SLH-DSA EVP test vectors: keep field order and control flags consistent.
