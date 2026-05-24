# Research: sources/security/openssl/test/ech_corrupt_test.c

Source group: `group-027088-8f89f3685319`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/ech_corrupt_test.c`

**Purpose**
- Negative/integrity test suite for OpenSSL ECH handshake handling.
- Injects controlled corruption into `ClientHello`, `ServerHello/HRR`, and outer ECH extension bytes, then asserts expected connection result and OpenSSL reason code.

**Important symbols/config**
- Global mode switches: `testcase` (`TESTCASE_CH/SH/ECH`), `testiter`, `verbose`, `short_test`.
- Core vector structs:
  - `TEST_ECHINNER` (mutated encoded inner CH + expected error).
  - `TEST_SH` (SH/HRR corruption flags via `OSSL_ECH_BORK_*`).
  - `TEST_ECHOUTER` (outer ECH extension mutation cases).
- Hardcoded test fixtures: `pem_kp1`, `echconfig`, `bin_echconfig`, plus many byte-level malformed vectors.
- Corruption pipeline:
  - `corrupt_or_copy()` decides per-flight mutation.
  - `seal_encoded_inner()` re-HPKE-seals synthetic encoded inner CH to preserve wire format.
  - `tls_corrupt_write()` BIO filter applies transform to live records.
- Parsing helper: `ech_get_sh_offsets()` uses `PACKET_*` to locate SH/HRR ECH fields safely.

**Dependencies**
- OpenSSL ECH/HPKE internals: `<openssl/ech.h>`, `<internal/ech_helpers.h>`, `<internal/packet.h>`.
- Test harness helpers: `helpers/ssltestlib.h`, `testutil.h`.
- TLS record/handshake constants and SSL error reason codes.

**Integration role**
- Registered by `setup_tests()` with `ADD_ALL_TESTS` for:
  - inner CH corruption matrix,
  - SH/HRR confirmation corruption,
  - outer ECH extension decoding failures,
  - retry-config withholding behavior when transcript is broken.
- Complements positive ECH tests by pinning parser/decoder failure semantics.

**Risks / fragility**
- Heavy dependence on exact byte layouts, fixed offsets (`+9` framing assumptions), and hardcoded lengths; protocol encoding changes can cause broad churn.
- Some expectations are feature-conditional (`OPENSSL_NO_TLS1_2`, `OPENSSL_NO_ML_KEM`, fuzz build) and can vary by build config.
- `method_tls_corrupt` initialization is explicitly “not thread safe”.

**Study notes**
- Good file for understanding where ECH validation fails: HPKE decrypt/auth errors vs extension-structure errors vs protocol-version pathing.
- Trace `test_inners` cases 19/22–25 for nuanced behavior changes (PQ KEM size interactions, TLS1.2 smuggling defenses, supported_versions edge cases).

---

## `sources/security/openssl/test/ech_test.c`

**Purpose**
- Broad functional/API test suite for ECH: config ingestion, validation, roundtrip success paths, GREASE/retry flow, callback behavior, compatibility wrappers, and input/output SNI/ALPN policy behavior.

**Important symbols/config**
- Massive ingestion corpus (`ingest_tvs`) spanning PEM/base64/binary valid and malformed ECHConfigList encodings.
- Key test helpers:
  - `ech_ingest_test()` exercises `OSSL_ECHSTORE_*` lifecycle (read, count, downselect, write, flush).
  - `test_ech_roundtrip_helper()` drives combinatorial HPKE suite handshake tests across modes (`BASIC`, `HRR`, `EARLY`, `CUSTOM`, `NO_ECH`, `CBS`, `V12`, `NO_INNER`).
  - `ech_in_out_test()` checks precedence rules between classic SNI APIs and ECH name APIs.
  - `ech_grease_test()` validates GREASE->retry-config->real ECH upgrade flow.
- Extension callback hooks: `new_add_cb/new_parse_cb` and `ch_test_cb` for custom extension and ClientHello inspection.
- Suite dimensions: `kem_str_list × kdf_str_list × aead_str_list` drive matrix size.

**Dependencies**
- Public SSL/HPKE APIs (`<openssl/ssl.h>`, `<openssl/hpke.h>`), packet parser (`internal/packet.h`), and OpenSSL test infra.
- Test cert/key assets under `test/certs` (e.g., `echserver.pem`, `echserver.key`, retry-related PEM fixtures).

**Integration role**
- Main ECH conformance/behavior regression suite under `#ifndef OPENSSL_NO_ECH`.
- Validates both strict parser rejection behavior and end-to-end negotiation status reporting (`SSL_ech_get1_status`), including GREASE and boringssl-compat entry points (`SSL_set1_ech_config_list`).

**Risks / fragility**
- Very high sensitivity to exact encoded fixtures and expected retry-config lengths (e.g., `73`, `141`), which may shift with format/selection changes.
- Some checks depend on timing granularity (`flush_keys` behavior around second boundaries).
- Large matrix size can increase runtime and may hide failures behind setup complexity.

**Study notes**
- Start with `ech_api_basic_calls()` and `ech_boring_compat()` to map API surface quickly.
- Then read `test_ech_roundtrip_helper()` to understand mode toggles and status expectations.
- `ech_in_out_test()` is key for policy precedence (inner/outer SNI source-of-truth rules).

---

## `sources/security/openssl/test/ecstresstest.c`

**Purpose**
- Deterministic stress/regression test for EC scalar multiplication behavior on P-256 by repeatedly “walking” a point using prior X-coordinate as next scalar.

**Important symbols/config**
- Default repeats: `NUM_REPEATS = "1000000"`.
- Core routine: `walk_curve()` performs iterative `EC_POINT_mul` + affine X extraction.
- Expected default terminal X-coordinate: `kP256DefaultResult`.
- Mode switch:
  - Default: verify against fixed expected result.
  - `-num <N>`: run custom iterations and print resulting X (diagnostic/benchmark-ish mode).

**Dependencies**
- EC/BIGNUM APIs: `EC_GROUP`, `EC_POINT`, `BN_*`, curve nid `NID_X9_62_prime256v1`.
- OpenSSL test option parsing and assertions.
- Compiled only when EC enabled (`#ifndef OPENSSL_NO_EC`).

**Integration role**
- Single stress test added in `setup_tests()`; acts as long-loop correctness guard for EC math path determinism/regression.

**Risks / fragility**
- Runtime cost can be high with large `-num`.
- Hardcoded expected result ties to algorithmic behavior; valid internal changes could require deliberate expected-value update.
- Limited curve coverage (only P-256).

**Study notes**
- Useful as a deterministic “known-answer after many ops” test rather than broad EC feature coverage.
- If extending: parameterize curve NID and add per-curve expected outputs.

