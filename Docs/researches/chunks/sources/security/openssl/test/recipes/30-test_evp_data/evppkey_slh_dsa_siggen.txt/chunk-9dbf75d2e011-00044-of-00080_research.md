## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00044/00080`)

**Purpose**
- This chunk is part of EVP test-vector data for **SLH-DSA signature generation**.
- It encodes reproducible sign tests for parameter sets like `SLH-DSA-SHA2-192f` and `SLH-DSA-SHA2-256f`.

**Important symbols/configuration seen**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>` defines raw private key material per case.
- `Sign-Message = <alg-name>:<case-id>` binds the operation to a named key case.
- `Input = <hex>` is the message payload (already hex-encoded in file).
- `Output = <hex>` is the expected signature.
- `Ctrl = hextest-entropy:<hex>` injects deterministic entropy for reproducible non-deterministic signing paths.
- `Ctrl = deterministic:0` explicitly exercises randomized signing behavior.
- `Ctrl = message-encoding:1` enables a non-default message handling mode in the EVP test harness.
- `Ctrl = hexcontext-string:<hex or empty>` tests context-string handling, including empty context.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Extended-Test = 1` appears on some cases, indicating additional checks for those vectors.

**Dependencies**
- OpenSSL EVP test harness/parser (the `30-test_evp_data` pipeline).
- SLH-DSA provider implementation and keymgmt/signature plumbing.
- FIPS provider/version gating logic.

**Integration role**
- Supplies high-volume golden vectors used by automated recipe tests to verify SLH-DSA sign output stability and control-path behavior under fixed entropy/context settings.

**Risks**
- Chunk starts/ends mid-record, so direct manual parsing from this slice alone is unsafe.
- Very large hex blobs increase CI I/O and can make failures hard to triage.
- Tight coupling to entropy/control semantics may cause brittle failures if provider/test-control behavior changes.

**Study notes**
- Case IDs (`..._337`, `..._338`, `..._351`) suggest sequential vector expansion.
- The mix of `192f` and `256f` cases in one area helps compare parameter-set behavior under identical harness controls.
