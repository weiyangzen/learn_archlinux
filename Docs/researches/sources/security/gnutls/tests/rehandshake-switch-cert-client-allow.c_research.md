# Research: sources/security/gnutls/tests/rehandshake-switch-cert-client-allow.c

Source group: `group-026702-9ef3eb1c649a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/priority-set2.c`
- **Purpose:** Verifies that a `gnutls_priority_t` object remains effective in already-configured sessions even if deinitialized later.
- **Important symbols/config:** `gnutls_priority_init("NORMAL")`, `gnutls_priority_set(...)`, fixed time hook `mytime()`, `HANDSHAKE(client, server)` macro.
- **Dependencies/integration:** Uses in-memory test transport from `eagain-common.h` and cert fixtures from `cert-common.h`; part of regression coverage for priority object lifecycle.
- **Risks/study notes:** No explicit return checks on some API calls; focuses on successful handshake path and may miss cleanup/edge failures.

## `sources/security/gnutls/tests/privkey-derive.c`
- **Purpose:** Tests `gnutls_privkey_derive_secret` for X448 using RFC7748 vectors.
- **Important symbols/config:** `alice_priv/alice_pub`, `bob_pub`, `secret_expected`, `gnutls_privkey_import_ecc_raw`, `gnutls_pubkey_import_ecc_raw`.
- **Dependencies/integration:** Pure lib API test (`abstract.h`, `x509.h`); validates deterministic key agreement correctness.
- **Risks/study notes:** Only one curve/vector path (X448); no negative tests for malformed inputs.

## `sources/security/gnutls/tests/privkey-keygen.c`
- **Purpose:** Broad keygen + sign/verify test across supported public-key algorithms, with FIPS approval-state assertions.
- **Important symbols/config:** `sec_param[]` varies with `ENABLE_FIPS140`; `is_approved_pk_algo`; `FIPS_PUSH_CONTEXT/FIPS_POP_CONTEXT`; skips specific algos (DH, X25519/X448 KX forms, ML-KEM, optional GOST logic).
- **Dependencies/integration:** Uses `gnutls_pk_list()`, x509 privkey generation/copy/param verification, abstract sign/verify APIs.
- **Risks/study notes:** Coverage depends on build-time options and runtime algorithm availability; RSA-OAEP is intentionally excluded from signing path.

## `sources/security/gnutls/tests/privkey-verify-broken.c`
- **Purpose:** Confirms policy behavior for weak signature algorithms (MD5/SHA1) and override flags.
- **Important symbols/config:** `sign_verify_data(...)`, `GNUTLS_VERIFY_ALLOW_SIGN_RSA_MD5`, `GNUTLS_VERIFY_ALLOW_BROKEN`, RSA-PSS signing flag handling.
- **Dependencies/integration:** Imports static RSA key from `cert-common.h`; tests both strict and relaxed verify paths.
- **Risks/study notes:** MD5 override checks are skipped in FIPS mode; expected failures encoded as return-value polarity (`<0` vs `>=0`).

## `sources/security/gnutls/tests/profile-tests.sh`
- **Purpose:** End-to-end CLI/server checks for `%PROFILE_*` priority keywords against different ECDSA key sizes.
- **Important symbols/config:** Uses `GNUTLS_SYSTEM_PRIORITY_FAIL_ON_INVALID=1`, `launch_server`, `gnutls-cli --priority NORMAL:%PROFILE_*`; embedded 256/384/521-bit cert chains.
- **Dependencies/integration:** Relies on `common.sh`, `gnutls-serv`, `gnutls-cli`; validates profile gating behavior in negotiated handshakes.
- **Risks/study notes:** Test expectations are tightly coupled to embedded cert/key properties and profile policy thresholds.

## `sources/security/gnutls/tests/protocol-set-allowlist.c`
- **Purpose:** Command-driven helper binary for testing `gnutls_protocol_set_enabled()` interactions with live connections.
- **Important symbols/config:** Commands `protocol_set_enabled/disabled`, `connect`, `reinit`; parsers `parse_port`, `parse_protocol`; output is strict and diff-checked by shell harness.
- **Dependencies/integration:** Connects to server defined by `TEST_SERVER_PORT`/`TEST_SERVER_CA`; used by `protocol-set-allowlist.sh`.
- **Risks/study notes:** Command parser is intentionally strict; output format is API-contract-like for shell diff tests.

## `sources/security/gnutls/tests/protocol-set-allowlist.sh`
- **Purpose:** Main allowlist protocol-toggle test harness; validates behavior before and after `gnutls_init`.
- **Important symbols/config:** Generates system priority config (`override-mode=allowlist`), uses `@SYSTEM` and `+VERS-*`, drives helper via scripted input and `diff`.
- **Dependencies/integration:** Requires `certtool`, `gnutls-serv`, `gnutls-cli`, helper binary; uses `common.sh` server orchestration.
- **Risks/study notes:** Expected output includes full cipher/KX descriptors; comments note disabled reinit tests due to FIPS self-test complications.

## `sources/security/gnutls/tests/psk-file.c`
- **Purpose:** Comprehensive PSK handshake test using server-side credentials loaded from PSK password file.
- **Important symbols/config:** Client/server helpers, `run_test*` wrappers, binary vs text usernames, explicit expected error codes and expected KX (`PSK`, `DHE-PSK`, `ECDHE-PSK`).
- **Dependencies/integration:** Reads `PSK_FILE` (default `psk.passwd`), uses fork/socketpair and many priority variants including TLS1.3 cases.
- **Risks/study notes:** Large matrix makes failures informative but complex; behavior differs across TLS versions and binder/group constraints.

## `sources/security/gnutls/tests/psk-importer.c`
- **Purpose:** Tests external PSK importer interface (RFC 9258-style imported identity formatting).
- **Important symbols/config:** `gnutls_psk_format_imported_identity`, `GNUTLS_PSK_KEY_EXT` flags, fixed expected serialized imported identity bytes.
- **Dependencies/integration:** Uses callback-based PSK credentials functions (`*_function3`) and in-memory handshake transport.
- **Risks/study notes:** Strongly tied to exact wire-format bytes for identity encoding and SHA256-based TLS1.3 context.

## `sources/security/gnutls/tests/psk.passwd`
- **Purpose:** Fixture file for PSK tests.
- **Important symbols/config:** Valid entry `jas:...`, invalid hex entry `non-hex:...xx`, commented hex-encoded usernames (`#deadbeef`, etc.).
- **Dependencies/integration:** Consumed by `psk-file.c` and related PSK file-loading paths.
- **Risks/study notes:** Comment-prefixed lines are semantically important for tests that encode binary usernames as `#hex`.

## `sources/security/gnutls/tests/pskself.c`
- **Purpose:** Self-contained PSK client/server interoperability test using callback-based server PSK lookup.
- **Important symbols/config:** `pskfunc` returns fixed key bytes, DH params from `pkcs3`, tests hint presence across TLS1.2 and absence in TLS1.3 paths.
- **Dependencies/integration:** Local fork/socketpair harness; priority matrix includes PSK/ECDHE-PSK/DHE-PSK and group-constrained cases.
- **Risks/study notes:** Uses static test key material and legacy-style callback signature (`const char *username`).

## `sources/security/gnutls/tests/pskself2.c`
- **Purpose:** PSK self-test with binary usernames (`gnutls_psk_set_client_credentials2`) and callback v2 APIs.
- **Important symbols/config:** Validates full 5-byte username (includes embedded zero), tests both pure PSK and RSA-PSK scenarios.
- **Dependencies/integration:** Uses `cert-common.h` certs for RSA-PSK case and `gnutls_psk_server_get_username2` checks.
- **Risks/study notes:** Explicitly guards regression on truncated/binary username handling (`#1850` comment).

## `sources/security/gnutls/tests/psktool.sh`
- **Purpose:** CLI test for `psktool` file operations (create/update users, key length, special-char usernames).
- **Important symbols/config:** Verifies generated key length (64 hex chars = 256 bits), checks hex-escaped username storage for `user:3` (`#757365723a33:`).
- **Dependencies/integration:** Runs tool via optional valgrind/libtool wrapper; checks output file with `grep/cut/wc`.
- **Risks/study notes:** Assumes key format and line format stability in `psktool` output file.

## `sources/security/gnutls/tests/pubkey-import-export.c`
- **Purpose:** Validates raw import/export symmetry for DSA/RSA/ECC/Ed25519 public keys and NO_LZ export behavior.
- **Important symbols/config:** Large embedded vectors; helpers `CMP`/`CMP_NO_LZ`; checks invalid Ed25519 import size returns `GNUTLS_E_INVALID_REQUEST`.
- **Dependencies/integration:** Exercises `gnutls_pubkey_import_*_raw` and `gnutls_pubkey_export_*` APIs from abstract interface.
- **Risks/study notes:** Vector-heavy and strict byte comparisons; failures are precise but maintenance-heavy if encoding rules evolve.

## `sources/security/gnutls/tests/random-art.c`
- **Purpose:** Tests OpenSSH-style random art generation output stability.
- **Important symbols/config:** `gnutls_random_art(GNUTLS_RANDOM_ART_OPENSSH, ...)`; three fixed test vectors with exact expected ASCII art.
- **Dependencies/integration:** Pure formatting/encoding API check.
- **Risks/study notes:** Extremely sensitive to formatting changes (spacing/case/line widths).

## `sources/security/gnutls/tests/rawpk-api.c`
- **Purpose:** API-level validation for raw public-key credential and pcert import functions (mem/file/raw forms).
- **Important symbols/config:** Tests positive and NULL-input negative cases expecting `GNUTLS_E_INSUFFICIENT_CREDENTIALS`; uses `rawpk_*` fixtures and cert files.
- **Dependencies/integration:** Covers `gnutls_certificate_set_rawpk_key_{mem,file}` and `gnutls_pcert_import_rawpk*`.
- **Risks/study notes:** Test comments mention leak prevention; careful object deinit ordering matters.

## `sources/security/gnutls/tests/record-pad.c`
- **Purpose:** Verifies padded record send behavior and size accounting for TLS1.3 AEAD.
- **Important symbols/config:** `gnutls_record_send2(data,pad)`, custom `push` counts bytes, expected total includes `gnutls_record_overhead_size`; includes safe-padding-check variants.
- **Dependencies/integration:** Fork/socketpair client/server with cert+anon creds; tests success and expected failure (`GNUTLS_E_INVALID_REQUEST` for empty data+no pad case).
- **Risks/study notes:** Assumes deterministic overhead accounting and behavior under `GNUTLS_SAFE_PADDING_CHECK`.

## `sources/security/gnutls/tests/record-retvals.c`
- **Purpose:** Regression test for record send/recv return sizes across ciphers/TLS versions.
- **Important symbols/config:** Sends sizes `1..16383` then oversized `21056` expecting truncation to `16384` in most modes; sentinel 4-byte marker for loop termination.
- **Dependencies/integration:** In-process TLS client/server using embedded RSA cert/key and varied priority strings (CBC/GCM/TLS1.3/null/arcfour).
- **Risks/study notes:** Non-FIPS-only coverage for weak/null ciphers; behavior assumptions around max fragment sizes are central.

## `sources/security/gnutls/tests/record-sendfile.c`
- **Purpose:** Tests `gnutls_record_send_file` functionality and offset behavior.
- **Important symbols/config:** Sends from `tmpfile()` containing `"Hello world!"` starting at `OFFSET=2`; client checks received bytes match substring.
- **Dependencies/integration:** Fork/socketpair with X.509 creds; runs TLS1.2 and TLS1.3 AES-GCM variants.
- **Risks/study notes:** Depends on local `tmpfile()` availability and OS file descriptor semantics.

## `sources/security/gnutls/tests/record-sizes-range.c`
- **Purpose:** Tests `gnutls_record_send_range` with low/high fragment constraints.
- **Important symbols/config:** `range.low=1024`, `range.high=16384`, tries sending sizes 16384/1024/4096 over TLS1.2 AES-CBC anon-DH.
- **Dependencies/integration:** Uses `eagain-common` memory transport and DH params from `pkcs3`.
- **Risks/study notes:** Focuses on successful deliveries; does not include explicit out-of-range negative checks.

## `sources/security/gnutls/tests/record-sizes.c`
- **Purpose:** Legacy record-size transfer test for ARCFOUR-128 path and small-size transfers.
- **Important symbols/config:** Max send/recv at 16384 then `TRANSFER` loop for 1..127 bytes.
- **Dependencies/integration:** Uses anon-DH and weak cipher priorities; exits `77` in FIPS mode.
- **Risks/study notes:** Security-legacy cipher coverage only; mostly retained as behavioral regression for record framing.

## `sources/security/gnutls/tests/record-timeouts.c`
- **Purpose:** Ensures `gnutls_record_set_timeout` propagates expected timeout values to transport pull-timeout callback.
- **Important symbols/config:** `pull_timeout_func`, expected values `{0,1000,5000,GNUTLS_INDEFINITE_TIMEOUT}`, checks callback called/not called semantics.
- **Dependencies/integration:** TLS client/server over eagain transport with cert creds; runs across TLS1.2, TLS1.3, and `NORMAL`.
- **Risks/study notes:** Callback-logic check is strict and sensitive to timeout API semantics.

## `sources/security/gnutls/tests/recv-data-before-handshake.c`
- **Purpose:** Verifies app-data receive during handshake is blocked with `GNUTLS_E_UNAVAILABLE_DURING_HANDSHAKE`.
- **Important symbols/config:** Handshake hook on client (`GNUTLS_HANDSHAKE_ANY`, pre-hook), tries `gnutls_record_recv` on each handshake message except FINISHED.
- **Dependencies/integration:** Fork/socketpair with cert creds; runs TLS1.2/TLS1.3/NORMAL priorities.
- **Risks/study notes:** Designed to protect against accidental unauthenticated data processing during handshake phases.

## `sources/security/gnutls/tests/rehandshake-ext-secret.c`
- **Purpose:** Tests rehandshake behavior when extended master secret was initially negotiated but then disabled via `%NO_SESSION_HASH`.
- **Important symbols/config:** Checks EMS via `gnutls_session_ext_master_secret_status` and `GNUTLS_SFLAGS_EXT_MASTER_SECRET`; expects rehandshake failure (`GNUTLS_E_DECRYPTION_FAILED`).
- **Dependencies/integration:** Uses in-memory transport and cert fixtures; TLS1.2 only.
- **Risks/study notes:** Comment explicitly notes RFC7627 non-graceful behavior; skipped in FIPS mode.

## `sources/security/gnutls/tests/rehandshake-switch-cert-allow.c`
- **Purpose:** Confirms server certificate identity can change across rehandshake when client uses `GNUTLS_ALLOW_ID_CHANGE`.
- **Important symbols/config:** Two server cert credentials (`server_cert` and `server2_cert`), client init flag `GNUTLS_ALLOW_ID_CHANGE`.
- **Dependencies/integration:** TLS1.2 RSA-only KX path; uses `HANDSHAKE` twice.
- **Risks/study notes:** Positive counterpart to rejection tests; depends on ID-change flag semantics.

## `sources/security/gnutls/tests/rehandshake-switch-cert-client-allow.c`
- **Purpose:** Confirms client cert identity can change across rehandshake when server uses `GNUTLS_ALLOW_ID_CHANGE`.
- **Important symbols/config:** Server requests client cert (`GNUTLS_CERT_REQUEST`), client swaps creds between handshakes.
- **Dependencies/integration:** TLS1.2 RSA KX with CA-trusted cert fixtures.
- **Risks/study notes:** Mirrors server-side allow behavior; validates mutual-auth identity continuity exceptions.

## `sources/security/gnutls/tests/rehandshake-switch-cert-client.c`
- **Purpose:** Ensures server detects client identity change on rehandshake by default (without allow flag).
- **Important symbols/config:** Expects `GNUTLS_E_SESSION_USER_ID_CHANGED` via `HANDSHAKE_EXPECT`.
- **Dependencies/integration:** Same topology as allow variant but default server init flags.
- **Risks/study notes:** Regression-critical for session binding of client identity.

## `sources/security/gnutls/tests/rehandshake-switch-cert.c`
- **Purpose:** Ensures client detects server certificate identity change on rehandshake by default.
- **Important symbols/config:** Swaps server credential set; expects `GNUTLS_E_SESSION_USER_ID_CHANGED`.
- **Dependencies/integration:** TLS1.2 RSA path with trusted CA fixture.
- **Risks/study notes:** Core anti-confusion check for renegotiation identity continuity.

## `sources/security/gnutls/tests/rehandshake-switch-psk-id.c`
- **Purpose:** Tests PSK username changes across rehandshake, with and without `GNUTLS_ALLOW_ID_CHANGE`.
- **Important symbols/config:** Priority/KX matrix (`PSK`, `DHE-PSK`, `ECDHE-PSK`), username variants of different lengths, expected failure `GNUTLS_E_SESSION_USER_ID_CHANGED` when disallowed.
- **Dependencies/integration:** Uses callback server PSK key resolver and client credential swapping.
- **Risks/study notes:** Good combinational coverage; relies on precise credential identity semantics for PSK usernames.

## `sources/security/gnutls/tests/rehandshake-switch-srp-id.c`
- **Purpose:** Equivalent identity-change rehandshake checks for SRP/SRP-RSA.
- **Important symbols/config:** `ENABLE_SRP` gated; SRP verifier/salt constants and callback `srpfunc`; toggles allow/disallow behavior.
- **Dependencies/integration:** Uses SRP plus certificate creds (for SRP-RSA path), in-memory handshake transport.
- **Risks/study notes:** Complex fixture setup; disabled entirely when SRP not compiled.

## `sources/security/gnutls/tests/resume-dtls.c`
- **Purpose:** DTLS session resumption test across DB cache and session-ticket modes.
- **Important symbols/config:** `resume_tests[]` matrix (DB/ticket enablement and expected resume), 2-session client loop, wrap DB callbacks (`store/fetch/delete`).
- **Dependencies/integration:** Uses anon-DH DTLS with socketpairs and custom in-memory cache ring (`TLS_SESSION_CACHE`).
- **Risks/study notes:** Resumption expectations differ by client/server ticket enablement combinations; debug paths expose raw cache keys/data.

## `sources/security/gnutls/tests/resume-lifetime.c`
- **Purpose:** Verifies ticket lifetime handling and that resumed session lifetime cannot be improperly extended.
- **Important symbols/config:** Virtual time (`virt_time_init`, `virt_sec_sleep`), handshake hooks tracking PSK extension/NST, `gnutls_db_set_cache_expiration`.
- **Dependencies/integration:** TLS1.3-focused with explicit session ticket key and eagain transport.
- **Risks/study notes:** Time-sensitive logic depends on virtual-time hooks and handshake ordering; includes case where ticket expires during handshake.

## `sources/security/gnutls/tests/resume-with-false-start.c`
- **Purpose:** Checks that session export (`gnutls_session_get_data2`) is unavailable during false-start incomplete handshake and available after completion.
- **Important symbols/config:** Client flag `GNUTLS_ENABLE_FALSE_START`, expects `GNUTLS_E_UNAVAILABLE_DURING_HANDSHAKE` before completion.
- **Dependencies/integration:** TLS1.2 client/server with fixed-time hook and eagain transport.
- **Risks/study notes:** Subtle state-machine timing test; brittle if false-start semantics change.

## `sources/security/gnutls/tests/resume-with-previous-stek.c`
- **Purpose:** Tests that resumption fails when using tickets tied to previous/rotated STEKs under short expiration.
- **Important symbols/config:** `TICKET_EXPIRATION=1`, `TICKET_ROTATION_PERIOD=3`, internal rotation callback `_gnutls_set_session_ticket_key_rotation_callback`, expects exactly 3 rotations.
- **Dependencies/integration:** Uses virtual time, cert creds, multi-round client/server sessions.
- **Risks/study notes:** Relies on internal (underscored) callback API and exact rotation-count expectations.

## `sources/security/gnutls/tests/resume-with-record-size-limit.c`
- **Purpose:** Ensures `record_size_limit` extension state is reset/handled correctly on resumed sessions.
- **Important symbols/config:** Client sets `gnutls_record_set_max_size(8192)` only initially; handshake hook parses extension ID `28` in TLS1.2/TLS1.3 handshake structures.
- **Dependencies/integration:** Session-ticket-based resumption over cert-auth socketpair sessions.
- **Risks/study notes:** Manual extension parsing logic is protocol-structure-sensitive; intended to catch stale extension carryover bugs.

## `sources/security/gnutls/tests/resume-with-stek-expiration.c`
- **Purpose:** Validates resumption outcomes as STEK expiration/rotation progresses across multiple sessions.
- **Important symbols/config:** `TICKET_EXPIRATION=1`, expected resume pattern array `{0,1,1,0}`, internal STEK rotation callback and expected count `4`.
- **Dependencies/integration:** Virtual time + cert-auth TLS1.2/TLS1.3 runs; repeated `gnutls_session_set_data` resumptions.
- **Risks/study notes:** Time-driven assertions are strict; uses internal callback symbol similar to previous STEK test.

