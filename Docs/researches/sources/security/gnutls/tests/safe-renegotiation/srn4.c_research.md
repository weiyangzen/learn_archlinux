# Research: sources/security/gnutls/tests/safe-renegotiation/srn4.c

Source group: `group-026733-253a94876129`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/tests/safe-renegotiation/README`
- **Purpose:** High-level test intent for safe renegotiation behavior across compatibility scenarios.
- **Important symbols/configuration:** References `srn0.c`, `srn4.c`, `srn5.c` and expected outcomes for initial handshake vs rehandshake.
- **Dependencies:** Conceptual dependency on GnuTLS safe renegotiation extension semantics and corresponding test binaries.
- **Integration role:** Serves as scenario map for this test directory.
- **Risks:** It omits `srn1.c`/`srn2.c`/`srn3.c`, so it is a partial overview and can mislead readers about total coverage.
- **Study notes:** Use this as a quick entry point, then read all `srn*.c` for complete matrix.

## FILE: `sources/security/gnutls/tests/safe-renegotiation/srn0.c`
- **Purpose:** Positive-path test that default client/server negotiate safe renegotiation on initial handshake and on renegotiation.
- **Important symbols/configuration:**  
`gnutls_priority_set_direct(..., "NORMAL:-VERS-ALL:+VERS-TLS1.2", ...)`, `gnutls_safe_renegotiation_status()`, `gnutls_session_get_flags() & GNUTLS_SFLAGS_SAFE_RENEGOTIATION`, `gnutls_rehandshake()`, `GNUTLS_E_REHANDSHAKE`, `HANDSHAKE`.
- **Dependencies:** GnuTLS APIs, test transport/macro harness from `../eagain-common.h` and `../utils.h`, embedded PEM cert/key fixtures.
- **Integration role:** Baseline “both peers support extension” regression test.
- **Risks:** Hardcoded TLS 1.2 only; behavior coverage for TLS 1.3+ is intentionally out of scope here.
- **Study notes:** Key flow is server-triggered rehandshake, client receives `GNUTLS_E_REHANDSHAKE`, then second handshake succeeds with safe flag still set.

## FILE: `sources/security/gnutls/tests/safe-renegotiation/srn1.c`
- **Purpose:** Verifies a strict server requiring safe renegotiation rejects a client that disables the extension.
- **Important symbols/configuration:**  
Server priority includes `%SAFE_RENEGOTIATION`; client uses `%DISABLE_SAFE_RENEGOTIATION`; `HANDSHAKE_EXPECT(..., GNUTLS_E_AGAIN, GNUTLS_E_SAFE_RENEGOTIATION_FAILED)`.
- **Dependencies:** Same harness and GnuTLS primitives as `srn0.c`.
- **Integration role:** Negative-path policy-enforcement test on server side.
- **Risks:** Error expectation ordering is asymmetric by side; incorrect macro semantics could hide regressions.
- **Study notes:** Pre-handshake assertions ensure no false-positive safe status before negotiation starts.

## FILE: `sources/security/gnutls/tests/safe-renegotiation/srn2.c`
- **Purpose:** Checks safe renegotiation status/flags lifecycle across handshake and multiple renegotiations.
- **Important symbols/configuration:**  
Default TLS1.2 priorities on both peers, repeated `gnutls_rehandshake()` + `GNUTLS_E_REHANDSHAKE` handling, repeated status/flag assertions. Contains commented historical API references (`gnutls_safe_negotiation_set_initial`, `gnutls_safe_renegotiation_set`).
- **Dependencies:** Same GnuTLS + nonblocking test harness infrastructure.
- **Integration role:** Behavioral continuity test for “safe state stays consistent over successive renegotiations.”
- **Risks:** Commented-out API checks indicate historical drift; this test no longer exercises those toggles directly.
- **Study notes:** Good file to understand expected state transitions before handshake, after handshake, and after each rehandshake.

## FILE: `sources/security/gnutls/tests/safe-renegotiation/srn3.c`
- **Purpose:** Inverse of `srn1.c`: strict client requiring safe renegotiation rejects server that disables extension.
- **Important symbols/configuration:**  
Server uses `%DISABLE_SAFE_RENEGOTIATION`; client uses `%SAFE_RENEGOTIATION`; `HANDSHAKE_EXPECT(..., GNUTLS_E_SAFE_RENEGOTIATION_FAILED, GNUTLS_E_AGAIN)`.
- **Dependencies:** Same shared harness and embedded credentials.
- **Integration role:** Negative-path policy-enforcement test on client side.
- **Risks:** Similar side-specific error-code ordering sensitivity as `srn1.c`.
- **Study notes:** Together with `srn1.c`, forms bidirectional strict-policy coverage.

## FILE: `sources/security/gnutls/tests/safe-renegotiation/srn4.c`
- **Purpose:** Compatibility test: legacy client (safe reneg disabled) can do initial handshake with default server, but renegotiation is denied.
- **Important symbols/configuration:**  
Client priority `%DISABLE_SAFE_RENEGOTIATION`; initial `HANDSHAKE` succeeds; renegotiation path ends with `HANDSHAKE_EXPECT(..., GNUTLS_E_AGAIN, GNUTLS_E_UNSAFE_RENEGOTIATION_DENIED)`.
- **Dependencies:** Same test harness, GnuTLS status/flag checks, server-triggered rehandshake signaling.
- **Integration role:** Validates fallback interoperability while preserving renegotiation safety.
- **Risks:** Relies on renegotiation behavior specific to tested protocol/profile; not a broad protocol-agnostic guarantee.
- **Study notes:** Distinguish clearly between “connection allowed” and “renegotiation forbidden.”

## FILE: `sources/security/gnutls/tests/safe-renegotiation/srn5.c`
- **Purpose:** Compatibility inverse of `srn4.c`: safe-capable client with legacy server; initial handshake allowed, renegotiation cannot complete.
- **Important symbols/configuration:**  
Server priority `%DISABLE_SAFE_RENEGOTIATION`; client default priorities; renegotiation fails with `HANDSHAKE_EXPECT(..., GNUTLS_E_UNSAFE_RENEGOTIATION_DENIED, GNUTLS_E_AGAIN)`.
- **Dependencies:** Same common harness/APIs and embedded cert/key.
- **Integration role:** Completes matrix for mixed-capability peers where server lacks safe renegotiation support.
- **Risks:** As with similar tests, outcome checks depend on exact per-side error mapping in `HANDSHAKE_EXPECT`.
- **Study notes:** Compare with `srn4.c` to understand which peer reports denial under each mixed-capability direction.

