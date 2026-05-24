## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00056-of-00080)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`).  
It encodes known-answer style cases used by the EVP data-driven test harness to verify signing behavior and exact outputs.

### Key Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`  
  - Injects deterministic entropy input into the test harness so randomized signing can still produce reproducible outputs.
- `Ctrl = deterministic:0`  
  - Explicitly exercises non-deterministic signing mode (with controlled entropy).
- `Ctrl = message-encoding:0`  
  - Message is treated as raw bytes (hex-decoded `Input`).
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-192f:<hex>`  
  - Defines raw private key material for a named key id.
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to FIPS-capable builds/providers at or above this version.
- `Sign-Message = SLH-DSA-SHA2-192f:<key-id>`  
  - Declares the sign operation and key binding.
- `Extended-Test = 1`  
  - Marks this as a heavier/extended vector set.
- `Input = <hex>`, `Output = <hex>`  
  - Input message and expected signature bytes.

### Dependencies / Parsing Context
- Consumed by OpenSSL’s EVP recipe/test framework (data-driven parser used by `30-test_evp_data`).
- Depends on SLH-DSA implementation availability in provider(s), including FIPS path when version condition matches.
- Relies on strict field grammar/order; malformed hex or labels will break parsing.

### Integration Role
- Provides high-volume regression coverage for SLH-DSA-SHA2-192f signing with different key ids (`..._438`, `..._439`, `..._440`).
- Confirms that entropy-controlled randomized signing yields exact expected signatures.
- Acts as interoperability/stability guard for provider changes and algorithm wiring inside EVP.

### Risks / Fragility
- Extremely large hex blobs are error-prone (copy/edit corruption is hard to spot).
- Small formatting mistakes (missing separators, bad hex length) can invalidate entire cases.
- Tight output pinning can cause churn if internal signing behavior/encoding rules change.
- Chunk is partial: starts/ends mid-stream, so full-case boundaries outside this window must be checked in the full file.

### Study Notes
- The file format is essentially declarative test scripts; learning the EVP test grammar is key to maintaining these vectors.
- Signature outputs are very large, consistent with SLH-DSA’s large signature sizes.
- A tiny `Input` (e.g., `D3`) still has a huge `Output`, reinforcing fixed/large signature-size behavior independent of short message length.
- `FIPSversion` and entropy controls are central to reproducing vectors across provider configurations.
