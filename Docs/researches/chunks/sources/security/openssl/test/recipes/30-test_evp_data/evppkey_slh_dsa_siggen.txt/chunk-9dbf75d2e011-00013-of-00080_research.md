## Chunk Notes: `evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00013-of-00080)

**Scope**
- This chunk is a partial view of one large EVP test-vector file and starts mid-hex payload (previous test case tail).
- It contains full SLH-DSA test records for key IDs `SLH_DSA_SHAKE_256f_100` and `..._101`, and a record for `..._102` appears present in this chunk.

**Purpose**
- Data-only regression vectors for EVP signature generation (`siggen`) using `SLH-DSA-SHAKE-256f`.
- Verifies exact deterministic signature bytes for fixed key material, context, and message input.

**Important Symbols / Configuration**
- `PrivateKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>`: injects raw private key bytes for a named test key.
- `Sign-Message = SLH-DSA-SHAKE-256f:<key-id>`: runs sign operation with that key.
- `Input = <hex>` and `Output = <hex>`: message and expected signature.
- `Ctrl = deterministic:1`: forces deterministic signing path.
- `Ctrl = message-encoding:1`: enables encoded-message mode for this algorithm path.
- `Ctrl = hexcontext-string:<hex>`: sets signing context/domain-separation input.
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Extended-Test = 1`: marks larger/extended coverage vectors.

**Dependencies**
- OpenSSL EVP test harness parser (the `evp_test` recipe machinery).
- Provider/implementation support for `SLH-DSA-SHAKE-256f` and raw key import.
- FIPS provider/version behavior due explicit `FIPSversion` gating.

**Integration Role**
- Part of recipe `30-test_evp_data`; used during test runs to catch algorithm/provider regressions at byte-for-byte output level.
- Complements shorter vectors by including very large messages and context-heavy cases.

**Risks / Maintenance Concerns**
- Extremely long hex blobs are fragile to whitespace/newline corruption.
- Deterministic expected signatures make tests strict; any provider behavior drift or encoding mismatch causes hard failures.
- FIPS version gate can hide failures on older setups (tests skipped rather than failed).
- Chunk boundaries in research tooling can obscure record starts/ends; parsing must rely on directive markers, not chunk edges.

**Study Notes**
- Compare this file’s directive grammar with other `30-test_evp_data` files to confirm shared semantics of `Ctrl` fields.
- Validate the exact meaning of `message-encoding` and `hexcontext-string` in EVP test docs/source before modifying vectors.
- Use these cases (`_100/_101/_102`) as anchors when tracing SLH-DSA sign path behavior across providers.
