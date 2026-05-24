# Research: sources/security/openssl/fuzz/test-corpus.c

Source group: `group-027017-17a46b6d8d67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/fuzz/provider.c`
- **Purpose:** Provider-level EVP fuzz target; enumerates all provided algorithms (digest/cipher/KDF/MAC/RAND/etc.), fuzzes their settable `OSSL_PARAM`s, and runs one operation per input.
- **Important symbols/config:** `DEFINE_ALGORITHMS` macro (builds per-type stacks/init/cleanup), `fuzz_params`, `EVP_FUZZ` dispatch macro, default KDF safety values (`ITERS`, `BLOCKSIZE`), global `OSSL_LIB_CTX *libctx`.
- **Dependencies:** OpenSSL provider/EVP APIs (`EVP_MD`, `EVP_KDF`, `EVP_CIPHER`, `EVP_RAND`, etc.), `OSSL_PARAM` machinery, fuzzer harness API.
- **Integration role:** Broad “meta-fuzzer” for provider parameter handling across many algorithm classes, not protocol-specific.
- **Risks/oddities:** `read_uint/read_int/read_double` only consume first byte but advance by full type size; weak input interpretation. Several handlers are stubbed (`do_evp_sig`, `do_evp_kem`, etc.) so coverage gaps remain. Parameter ownership is delicate (mixed heap/static pointers).
- **Study notes:** Good map of provider-facing param surfaces; compare against provider-settable param definitions to identify uncovered fields.

### `sources/security/openssl/fuzz/punycode.c`
- **Purpose:** Fuzzes IDN/punycode decode and A-label conversion paths.
- **Important symbols/config:** `ossl_punycode_decode`, `ossl_a2ulabel`, fixed small outputs (`out[16]`, `outc[16]`).
- **Dependencies:** `crypto/punycode.h`, OpenSSL allocators, fuzzer harness.
- **Integration role:** Focused parser/normalizer target for domain-label processing.
- **Risks:** Minimal validity checking; truncation behavior dominates due to tiny buffers.
- **Study notes:** Useful for parser robustness, less for full IDNA correctness due to constrained output sizes.

### `sources/security/openssl/fuzz/quic-client.c`
- **Purpose:** Fuzzes QUIC client state machine, timing, packet ingestion, and stream operations.
- **Important symbols/config:** State enum (`HANDSHAKING/READING/...`), fake clock via `ossl_quic_set_override_now_cb`, datagram-memory BIOs, custom control bytes `0xFF 0xFF` for stream actions.
- **Dependencies:** QUIC SSL internals (`internal/quic_ssl.h`, `internal/time.h`, socket helpers), OpenSSL SSL/BIO.
- **Integration role:** Exercises client-side QUIC handshake + stream lifecycle under synthetic packet/timer schedule.
- **Risks:** Fixed stream cap (`allstreams[4]`) limits depth; only “initial client flow” covered; many error paths just exit.
- **Study notes:** Input protocol mixes timing and payload framing; good candidate for grammar-aware corpus generation.

### `sources/security/openssl/fuzz/quic-lcidm.c`
- **Purpose:** Fuzzes local connection ID manager (`QUIC_LCIDM`) command semantics.
- **Important symbols/config:** Command protocol (`ENROL_ODCID`, `GENERATE`, `RETIRE`, `LOOKUP`, etc.), `MAX_CMDS=5000`, `get_cid`.
- **Dependencies:** `internal/quic_lcidm.h`, `internal/packet.h`.
- **Integration role:** Stateful unit-fuzzer for QUIC CID lifecycle rules.
- **Risks:** Uses opaque integers cast to pointers (`(void *)(uintptr_t)arg_opaque`); semantic realism limited.
- **Study notes:** Strong for invariant/sequence testing; review alongside LCIDM internal assertions.

### `sources/security/openssl/fuzz/quic-rcidm.c`
- **Purpose:** Fuzzes remote CID manager (`QUIC_RCIDM`) operations and reset/reallocation behavior.
- **Important symbols/config:** Commands for reset/add/roll/retire-queue checks; `get_cid`; repeated `ossl_quic_rcidm_new/free`.
- **Dependencies:** `internal/quic_rcidm.h`, `internal/packet.h`.
- **Integration role:** Complements LCIDM target by stressing peer-provided CID handling.
- **Risks:** No command-count cap; malformed streams mostly terminate early.
- **Study notes:** Good target to detect state corruption across resets and NCID sequencing.

### `sources/security/openssl/fuzz/quic-server.c`
- **Purpose:** Server-side analogue of QUIC client fuzzer.
- **Important symbols/config:** `OSSL_QUIC_server_method`, `SSL_new_listener`, ALPN select callback accepting all ALPNs, same state/timer/input control scheme as client.
- **Dependencies:** QUIC SSL internals, SSL/BIO/time helpers.
- **Integration role:** Exercises server handshake path, stream acceptance/creation/switching.
- **Risks:** ALPN callback does no real validation; stream count capped at 4; no certificate/auth configuration coverage here.
- **Study notes:** Compare behavior deltas vs `quic-client.c` for asymmetric bugs.

### `sources/security/openssl/fuzz/quic-srtm.c`
- **Purpose:** Fuzzes stateless reset token manager (`QUIC_SRTM`) operations.
- **Important symbols/config:** Commands `ADD/REMOVE/CULL/LOOKUP`, `MAX_CMDS=10000`, invariant checks via `ossl_quic_srtm_check` after ops.
- **Dependencies:** `internal/quic_srtm.h`, packet parser utilities.
- **Integration role:** Data-structure/invariant stress test for token mapping and lifecycle.
- **Risks:** On parse failures inside switch, code `continue`s (silent drop), potentially reducing bug signal quality.
- **Study notes:** High command cap plus invariant checks makes this good for long stateful mutation sequences.

### `sources/security/openssl/fuzz/server.c`
- **Purpose:** Classic TLS server-handshake fuzzer with embedded RSA/ECDSA/DSA cert/key material; targets early handshake and optional early data read.
- **Important symbols/config:** Huge embedded DER/PEM constants, fixed-time override (`FUZZTIME` + custom `time()` on non-Windows), cipher list `"ALL:eNULL:@SECLEVEL=0"`, `SSL_read_early_data` branch controlled by last input byte.
- **Dependencies:** Broad SSL/X509/legacy key APIs (including deprecated APIs), fuzzer RNG hooks.
- **Integration role:** High-coverage server handshake parser/state target across legacy + modern key types.
- **Risks:** Heavy reliance on `OPENSSL_assert` (abort-oriented); deprecated APIs gated by compile flags; reproducibility caveat on Windows/time linkage.
- **Study notes:** Key historical target; useful for regression comparison across SSL handshake changes.

### `sources/security/openssl/fuzz/slh-dsa.c`
- **Purpose:** Fuzzes SLH-DSA keygen, key import/export, and sign/verify parameter handling.
- **Important symbols/config:** `ops[]` table-driven workflow, `select_keytype` maps selector to NIDs `1460..`, `slh_dsa_gen_key_with_params` intentionally builds broken params, sign params include context/message encoding/deterministic flags.
- **Dependencies:** EVP keymgmt/signature APIs, SLH-DSA internals, object/NID lookup.
- **Integration role:** Post-quantum signature API behavior/invariant target, including fromdata/todata round-trips.
- **Risks:** `FuzzerInitialize` returns `0` (unusual); several `OPENSSL_assert` expectations can turn input into hard aborts; potential unsafe byte access in param-generation path if remaining `len` is too small.
- **Study notes:** Good specimen for table-driven fuzz operations and negative testing of param contracts.

### `sources/security/openssl/fuzz/smime.c`
- **Purpose:** Fuzzes S/MIME PKCS7 parsing and signer-info capability extraction.
- **Important symbols/config:** `SMIME_read_PKCS7`, `PKCS7_get_signer_info`, `PKCS7_get_smimecap`.
- **Dependencies:** PKCS7/X509/ERR/BIO APIs.
- **Integration role:** Narrow parser+metadata extraction fuzzer for S/MIME envelope handling.
- **Risks:** Light-weight target; no signature verification paths, mostly parser robustness.
- **Study notes:** Good low-complexity corpus entry point for PKCS7 structural mutations.

### `sources/security/openssl/fuzz/test-corpus.c`
- **Purpose:** Standalone corpus runner: feeds files/directories into the active `FuzzerTestOneInput`.
- **Important symbols/config:** `testfile()`, directory traversal via `OPENSSL_DIR_read`, `PATH_MAX` handling.
- **Dependencies:** libc file/stat APIs, OpenSSL dir abstraction, linked fuzz target symbols.
- **Integration role:** Utility harness for replaying corpora outside libFuzzer execution.
- **Risks:** Reads full files into memory (`malloc(st.st_size)`), no size cap; path concatenation uses fixed buffer.
- **Study notes:** Useful for deterministic triage/repro pipelines and sanitizer runs.

### `sources/security/openssl/fuzz/v3name.c`
- **Purpose:** Fuzzes `GENERAL_NAME` DER decode and comparison.
- **Important symbols/config:** dual decode (`namesa/namesb`) from same bytes, `GENERAL_NAME_cmp`.
- **Dependencies:** X509v3 parsing APIs.
- **Integration role:** Focused target for X.509 GeneralName parser/comparator code paths.
- **Risks:** Very narrow scope; no broader cert context interactions.
- **Study notes:** Good for catching comparator assumptions about pointer identity vs content equality.

### `sources/security/openssl/fuzz/x509.c`
- **Purpose:** Stateful X.509/CRL/OCSP fuzz target: parse multiple chained objects from one buffer, print/serialize, then run verification and OCSP status lookups.
- **Important symbols/config:** `X509_print`, `X509_verify_cert` with strict flags (`NO_CHECK_TIME`, `X509_STRICT`, `PARTIAL_CHAIN`, `CRL_CHECK`), permissive verify callback `cb` always returning 1.
- **Dependencies:** X509 store/context APIs, CRL stack APIs, OCSP response/basic response APIs.
- **Integration role:** High-value certificate-path and revocation-related fuzz coverage.
- **Risks:** Always-accept callback can mask policy failures (though still exercises code); sequential parse from one buffer means many executions stop at first parse failure.
- **Study notes:** Strong integration-style crypto object target; valuable for parser+verification interplay regressions.

