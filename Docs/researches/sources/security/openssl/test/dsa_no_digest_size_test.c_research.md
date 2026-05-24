# Research: sources/security/openssl/test/dsa_no_digest_size_test.c

Source group: `group-027087-b5af1ba312e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/destest.c`
- **Purpose:** Legacy DES/3DES regression suite with known-answer tests plus API behavior checks.
- **Important symbols/config:** Large static vectors (`key_data`, `plain_data`, `cipher_data`, mode-specific expected outputs), mode tests (`test_des_ecb`, `test_des_cbc`, `test_des_cfb*`, `test_des_ofb*`), weak/parity tests, `DES3-WRAP` EVP key-wrap E2E test.
- **Dependencies:** Deprecated low-level DES APIs (`<openssl/des.h>`), EVP cipher APIs, OpenSSL test framework macros.
- **Integration role:** `setup_tests()` registers broad DES coverage when `OPENSSL_NO_DES` is not set.
- **Risks:** Heavy reliance on deprecated internals; tests are brittle to low-level behavior changes; `test_des_ede_cbc()` appears to end with a self-compare (`cbc_data` vs `cbc_data`), which weakens decryption validation.
- **Study notes:** Good map of historical DES mode semantics, alignment edge cases, and parity/weak-key handling.

### `sources/security/openssl/test/dhkem_test.inc`
- **Purpose:** Shared include containing HPKE DHKEM vectors (RFC 9180-style) and helper routines for key construction, encapsulation, and decapsulation.
- **Important symbols/config:** `TEST_DERIVEKEY_DATA`, `TEST_ENCAPDATA`, curve list (`P-256/P-384/P-521/X25519/X448`), base and authenticated vector tables, helpers `new_raw_private_key`, `new_raw_public_key`, `do_encap`, `do_decap`.
- **Dependencies:** EVP_PKEY fromdata APIs, OSSL_PARAM/OSSL_PARAM_BLD, BN conversion, globals like `libctx`/`opparam` supplied by including test file.
- **Integration role:** Feeds DHKEM KAT-style tests from a parent `.c` test driver.
- **Risks:** Curve-type dispatch via `curvename[0] == 'X'` is heuristic; fixed local `secret/enc` buffers assume current key sizes; include-file coupling to external globals can hide dependencies.
- **Study notes:** Strong reference for provider-era raw EC/ECX key material import and DHKEM auth vs base flows.

### `sources/security/openssl/test/dhtest.c`
- **Purpose:** Comprehensive DH regression tests for low-level APIs, named groups, parameter validation, and RFC test vectors.
- **Important symbols/config:** `dh_test`, `dh_computekey_range_test`, `rfc5114_test`, `rfc7919_test`, group NID table, NID mapping tests, DER load test for DH privlen preservation.
- **Dependencies:** Deprecated DH APIs, internal `bn_dh` constants (`ossl_bignum_ffdhe*`), EVP_PKEY context controls, test macros.
- **Integration role:** `setup_tests()` wires protocol correctness, boundary checks, and API stability checks under `!OPENSSL_NO_DH`.
- **Risks:** Uses weak/small groups for functional checks; low-level API behavior may diverge from provider-only paths; error-queue-dependent assertions need careful maintenance.
- **Study notes:** Useful for understanding DH flag semantics (`DH_check` bits), compute-key range hardening, and named-group detection from explicit parameters.

### `sources/security/openssl/test/drbgtest.c`
- **Purpose:** Validates RNG/DRBG reseeding behavior, fork safety, threading behavior, and prediction-resistance propagation.
- **Important symbols/config:** `test_drbg_reseed`, fork harness (`test_rand_reseed_on_fork`), thread harness (`test_multi_thread`), chained DRBG test (`test_rand_prediction_resistance`), internal reseed counter access via `PROV_DRBG`.
- **Dependencies:** EVP_RAND APIs plus internal headers (`rand_local.h`, provider `drbg.h`, EVP internals), platform fork/thread primitives.
- **Integration role:** Exercises global RAND DRBG hierarchy (`primary/public/private`) and custom chained DRBG instances.
- **Risks:** Internal struct poking (`drbg->algctx`) is brittle; some checks are probabilistic (fork duplicate heuristics); CRNGT disable path is a stub and FIPS path is skipped.
- **Study notes:** Clear model of when reseed should stay local vs propagate upward (prediction resistance) and how OpenSSL coordinates shared DRBGs.

### `sources/security/openssl/test/dsa_no_digest_size_test.c`
- **Purpose:** Confirms DSA sign/verify correctness when input digest length differs from `q` length.
- **Important symbols/config:** `sign_and_verify(len)` pads/truncates data per FIPS-style rules and verifies through both EVP and raw DSA paths.
- **Dependencies:** Deprecated DSA key APIs, EVP_PKEY sign/verify, predefined DSA params helper.
- **Integration role:** Adds exact-size, smaller-than-q, and larger-than-q digest-length tests.
- **Risks:** Legacy DSA API coverage only; limited negative/fault injection.
- **Study notes:** Practical demonstration of OpenSSL’s digest normalization behavior for DSA without digest-type coupling.

### `sources/security/openssl/test/dsatest.c`
- **Purpose:** DSA legacy + provider-era regression: parameter generation KAT, keygen metadata checks, and signature robustness tests.
- **Important symbols/config:** Historical FIPS vectors (`out_p/q/g`), `dsa_test`, deterministic paramgen check `dsa_keygen_test`, infinite-loop guard tests (`test_dsa_sig_infinite_loop`), negative parameter tests.
- **Dependencies:** Deprecated DSA/BIGNUM APIs and EVP_PKEY parameter APIs (`OSSL_PKEY_PARAM_FFC_*`).
- **Integration role:** Verifies both classic DSA operations and modern exported FFC metadata consistency.
- **Risks:** Deterministic expectations tied to algorithm/provider specifics; direct low-level tests may not mirror provider-only runtime usage.
- **Study notes:** Valuable for mapping DSA FFC fields (`seed`, `pcounter`, `h`, `gindex`) and historical bug-regression intent.

### `sources/security/openssl/test/dtls_ccs_reorder_test.c`
- **Purpose:** Tests DTLS tolerance to early/reordered CCS across full handshake and resumption, including failure on malformed post-CCS data.
- **Important symbols/config:** `reorder_ccs()` packet surgery, test matrices (`full_hs_tests`, `resume_tests`), ticket callback `tick_key_renew_cb`, mTLS and DTLS version permutations.
- **Dependencies:** DTLS APIs, ssltestlib mempacket manipulation helpers, cert/key command-line arguments.
- **Integration role:** Security-regression coverage for handshake flight reordering behavior.
- **Risks:** Fragile to handshake packing/fragmentation changes; version/security-level branches (`DTLS1_VERSION` security level lowering) can mask failures if environment differs.
- **Study notes:** Good reference for record-level manipulation in DTLS tests and expected acceptance/rejection boundaries.

### `sources/security/openssl/test/dtls_mtu_test.c`
- **Purpose:** Verifies `DTLS_get_data_mtu()` accuracy against actual record sizes across cipher variants.
- **Important symbols/config:** `mtu_test()` sweeps record MTU 500–539 and checks strict boundary correctness; separate test for server link MTU vs negotiated max fragment length.
- **Dependencies:** DTLS + PSK cipher setup, ssltestlib, internal `SSL_READ_ETM()` access.
- **Integration role:** Transport sizing regression for datagram payload limits.
- **Risks:** Assumes stable per-cipher record overhead and cipher naming conventions; overhead changes can invalidate strict assertions.
- **Study notes:** Useful for understanding payload-vs-record MTU translation and EtM impact.

### `sources/security/openssl/test/dtlstest.c`
- **Purpose:** Broad DTLS behavior suite: unprocessed records, packet drops/dups, cookie exchange, bad first message handling, reordered flights, duplicate app-data filtering, `DTLSv1_listen`.
- **Important symbols/config:** mempacket controls (`SET_DROP_*`, `SET_DUPLICATE_REC`, packet moves/swaps), fixed record-count constants for flight expectations, timer callback.
- **Dependencies:** ssltestlib helpers, mempacket BIO, cert/key args.
- **Integration role:** End-to-end handshake resilience and anti-replay/reorder regression coverage.
- **Risks:** Hard-coded expected record counts can break with handshake layout changes; many tests are sensitive to compile-time feature matrix (DH/EC, DTLS1.2 availability).
- **Study notes:** Strong source for deterministic testing of lossy/unordered DTLS channels.

### `sources/security/openssl/test/dtlsv1listentest.c`
- **Purpose:** Unit-tests `DTLSv1_listen()` packet parsing and cookie gate behavior using handcrafted datagrams.
- **Important symbols/config:** Static packet corpus (`clienthello_*`, `record_short`, expected `verify` reply), outcome enum (`GOOD/VERIFY/DROP`), `testpackets[]`.
- **Dependencies:** `BIO_s_mem`, `DTLSv1_listen`, cookie callbacks; compiled only when sockets are enabled.
- **Integration role:** Stateless listener pre-handshake validation regression.
- **Risks:** Byte-exact fixtures are tightly coupled to parser assumptions and protocol formatting.
- **Study notes:** Clean, table-driven pattern for protocol parser acceptance/rejection tests.

### `sources/security/openssl/test/ec_internal_test.c`
- **Purpose:** Internal EC math and encoding sanity checks across methods/curves.
- **Important symbols/config:** `group_field_tests` (invert/mul/error behavior), method-specific tests (`EC_GFp_simple`, `EC_GFp_mont`, optional `EC_GF2m_simple`), malformed GF2m polynomial rejection, historic P-521 underflow regression, explicit-params decode flag tests, Montgomery context consistency checks.
- **Dependencies:** Internal EC/BIGNUM headers (`ec_local.h`, `crypto/bn.h`) and direct struct access.
- **Integration role:** Guards low-level invariants and historical bug fixes not visible via high-level EVP alone.
- **Risks:** Heavy use of internal fields/APIs is maintenance-sensitive; file-based DER roundtrip test uses fixed filename (`params.der`).
- **Study notes:** Excellent for understanding EC internal invariants, explicit-vs-named param handling, and method callback contracts.

### `sources/security/openssl/test/ecdsatest.c`
- **Purpose:** ECDSA coverage over all builtin curves (and SM2 mode), including deterministic KAT replay and EVP sign/verify robustness checks.
- **Important symbols/config:** fake RAND callback (`fbytes`) injects known `d` and `k`; `x9_62_tests` validates pubkey/signature against KAT tables; `test_builtin` runs positive/negative EVP tests (wrong key, wrong len, mutated message/signature); `test_ecdsa_sig_NULL` checks sizing calls.
- **Dependencies:** Deprecated low-level EC/ECDSA APIs, EVP, fake-rand provider test helper, curve enumeration.
- **Integration role:** Bridges legacy low-level ECDSA behavior and provider-era EVP behavior; includes SM2-ID handling path.
- **Risks:** Uses internal testing hooks and deprecated APIs; KAT behavior depends on deterministic nonce injection path remaining stable.
- **Study notes:** Strong template for deterministic signature testing and for distinguishing EC vs SM2 EVP signing requirements.

