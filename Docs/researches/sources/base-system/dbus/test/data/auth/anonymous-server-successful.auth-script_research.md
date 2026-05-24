# Research: sources/base-system/dbus/test/data/auth/anonymous-server-successful.auth-script

Source group: `group-001440-eef17e0a26e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/test/data/auth/anonymous-client-successful.auth-script`
- **Purpose:** Validates client-side fallback/selection flow leading to successful `ANONYMOUS` authentication.
- **Important symbols/config:** `CLIENT`, `EXPECT_COMMAND AUTH`, `SEND 'REJECTED ... ANONYMOUS ...'`, second `AUTH` round, `BEGIN`, `EXPECT_STATE AUTHENTICATED`.
- **Dependencies:** Auth-script test harness, D-Bus auth command parser/state machine, mechanism negotiation behavior.
- **Integration role:** Ensures client retries after rejection and can switch to a supported mechanism from server-advertised list.
- **Risks:** Uses simplified `OK 1234deadbeef` (not real mech exchange), so mechanism internals are not covered.
- **Study notes:** Good reference for “reject-first-then-succeed” negotiation path.

### `sources/base-system/dbus/test/data/auth/anonymous-server-successful.auth-script`
- **Purpose:** Confirms server accepts `ANONYMOUS` auth and remains without peer credentials.
- **Important symbols/config:** `SERVER`, `EXPECT_HAVE_NO_CREDENTIALS`, `AUTH ANONYMOUS ...`, `EXPECT_COMMAND OK`, `BEGIN`, `EXPECT_STATE AUTHENTICATED`.
- **Dependencies:** Server-side auth handler, credential tracking in harness.
- **Integration role:** Guards behavior where authenticated session is allowed without identity binding.
- **Risks:** Does not validate anonymous token content semantics beyond command flow.
- **Study notes:** Shows expected distinction between authenticated state and credential presence.

### `sources/base-system/dbus/test/data/auth/cancel.auth-script`
- **Purpose:** Verifies `CANCEL` during `EXTERNAL` auth resets negotiation and allows restart.
- **Important symbols/config:** `AUTH EXTERNAL USERID_HEX` → `OK`; `CANCEL` → `REJECTED`; second `AUTH` then `BEGIN` succeeds.
- **Dependencies:** Auth state reset logic; retry handling.
- **Integration role:** Ensures mid-handshake abort is safe and does not poison subsequent auth attempts.
- **Risks:** Only exercises `EXTERNAL` path; other mechs’ cancel semantics untested here.
- **Study notes:** Key for state-machine correctness under interrupted handshakes.

### `sources/base-system/dbus/test/data/auth/client-out-of-mechanisms.auth-script`
- **Purpose:** Checks client disconnect behavior when server rejects with only unknown mechs.
- **Important symbols/config:** `CLIENT`, initial `AUTH`, `REJECTED BONGO_MD5`, `EXPECT_STATE NEED_DISCONNECT`.
- **Dependencies:** Client mechanism registry and disconnect policy.
- **Integration role:** Prevents infinite retries when no compatible mechanism exists.
- **Risks:** Single unknown mech case; mixed known/unknown lists not covered in this script.
- **Study notes:** Minimal negative-path test for client negotiation exhaustion.

### `sources/base-system/dbus/test/data/auth/cookie-sha1-username.auth-script`
- **Purpose:** Confirms `DBUS_COOKIE_SHA1` rejects wrong username and can proceed to challenge for correct username.
- **Important symbols/config:** `UNIX_ONLY`, `AUTH ... WRONG_USERNAME_HEX` → `REJECTED`; `AUTH ... USERNAME_HEX` → `DATA`.
- **Dependencies:** Unix-only username handling, cookie-sha1 mechanism entrypoint.
- **Integration role:** Covers identity pre-check before challenge-response exchange.
- **Risks:** Does not complete cookie proof; only pre-challenge behavior is validated.
- **Study notes:** Useful to isolate username-identity gate from cryptographic phase.

### `sources/base-system/dbus/test/data/auth/cookie-sha1.auth-script`
- **Purpose:** Same pattern as above but keyed by numeric user id instead of username.
- **Important symbols/config:** `AUTH DBUS_COOKIE_SHA1 WRONG_USERID_HEX` → `REJECTED`; correct `USERID_HEX` → `DATA`.
- **Dependencies:** User-id validation and cookie challenge initiation.
- **Integration role:** Verifies UID-based identity filtering for cookie mechanism.
- **Risks:** No full challenge-response completion; success proof omitted.
- **Study notes:** Complements username variant to ensure both identity forms are handled.

### `sources/base-system/dbus/test/data/auth/external-auto.auth-script`
- **Purpose:** Tests `EXTERNAL` auth with empty initial response (`AUTH EXTERNAL` then `DATA`).
- **Important symbols/config:** `EXPECT_HAVE_NO_CREDENTIALS`; `EXPECT_COMMAND DATA` prompt; `SEND 'DATA'`; `BEGIN`; ends with `EXPECT_HAVE_SOME_CREDENTIALS`.
- **Dependencies:** Kernel/socket credential extraction, EXTERNAL mech continuation flow.
- **Integration role:** Ensures standard SASL-style two-step EXTERNAL negotiation works.
- **Risks:** Assumes credential transport availability in environment; platform differences may affect behavior.
- **Study notes:** Canonical flow for implicit identity claim.

### `sources/base-system/dbus/test/data/auth/external-failed.auth-script`
- **Purpose:** Ensures EXTERNAL fails when transport credentials are absent.
- **Important symbols/config:** `NO_CREDENTIALS`, `AUTH EXTERNAL USERID_HEX`, expect `REJECTED`, remain no credentials.
- **Dependencies:** Credential fixture control in harness; EXTERNAL verifier.
- **Integration role:** Security regression guard against accepting unverifiable identity claims.
- **Risks:** Only one failure mode (no credentials), not malformed credential payloads.
- **Study notes:** Direct negative counterpart to successful EXTERNAL tests.

### `sources/base-system/dbus/test/data/auth/external-root.auth-script`
- **Purpose:** Verifies EXTERNAL succeeds for root credentials with explicit authz id.
- **Important symbols/config:** `UNIX_ONLY`, `ROOT_CREDENTIALS`, `AUTH EXTERNAL 30` (`"0"` in hex), `BEGIN` → authenticated.
- **Dependencies:** Unix credential APIs, root identity mapping.
- **Integration role:** Confirms privileged UID path remains accepted and correctly encoded.
- **Risks:** Narrow coverage: only uid `0` case and happy path.
- **Study notes:** Handy encoding example for numeric authz id hex format.

### `sources/base-system/dbus/test/data/auth/external-silly.auth-script`
- **Purpose:** Checks EXTERNAL rejection when socket reports invalid/silly credentials.
- **Important symbols/config:** `SILLY_CREDENTIALS`, `AUTH EXTERNAL USERID_HEX` → `REJECTED`, still no credentials.
- **Dependencies:** Harness fixture for bogus credential source; EXTERNAL consistency checks.
- **Integration role:** Hardens against trusting corrupted/implausible transport identity.
- **Risks:** “Silly” semantics depend on harness fixture definition not shown here.
- **Study notes:** Security-focused negative test for credential sanity.

### `sources/base-system/dbus/test/data/auth/external-successful.auth-script`
- **Purpose:** Baseline successful EXTERNAL authentication as current user.
- **Important symbols/config:** start no credentials, `AUTH EXTERNAL USERID_HEX` → `OK`, `BEGIN`, authenticated with some credentials.
- **Dependencies:** Credential passing from socket and UID matching.
- **Integration role:** Core happy-path guard for most common Unix auth mechanism.
- **Risks:** Does not test alternate EXTERNAL forms (`AUTH EXTERNAL` without arg is elsewhere).
- **Study notes:** Foundational reference script for EXTERNAL success state transition.

### `sources/base-system/dbus/test/data/auth/external-username.auth-script`
- **Purpose:** Asserts EXTERNAL accepts numeric uid claims but rejects login-name claims.
- **Important symbols/config:** `UNIX_ONLY`; `AUTH EXTERNAL USERNAME_HEX` → `REJECTED`; `AUTH EXTERNAL USERID_HEX` → `OK`; `BEGIN` → authenticated.
- **Dependencies:** Unix-only username fixture, EXTERNAL parser/validator.
- **Integration role:** Prevents NSS/passwd lookup dependency and username ambiguity in auth path.
- **Risks:** Behavior intentionally excludes username auth; consumers expecting names could misinterpret this.
- **Study notes:** Documents policy decision: EXTERNAL is UID-centric, not username-centric.

### `sources/base-system/dbus/test/data/auth/extra-bytes.auth-script`
- **Purpose:** Validates handling of trailing bytes arriving with `BEGIN`.
- **Important symbols/config:** `SEND 'BEGIN\r\nHello'`, `EXPECT_STATE AUTHENTICATED_WITH_UNUSED_BYTES`, `EXPECT_UNUSED 'Hello\r\n'`, then `AUTHENTICATED`.
- **Dependencies:** Input framing/parser, post-auth byte buffering.
- **Integration role:** Ensures protocol handoff preserves extra stream data for next-layer processing.
- **Risks:** Only simple ASCII payload tested; binary/large leftovers not covered.
- **Study notes:** Important for transports that pipeline first message immediately after auth.

### `sources/base-system/dbus/test/data/auth/fail-after-n-attempts.auth-script`
- **Purpose:** Confirms repeated failed auth attempts trigger forced disconnect threshold.
- **Important symbols/config:** `NO_CREDENTIALS`; six repeated `AUTH EXTERNAL USERID_HEX`; first five `REJECTED` + waiting; sixth leads to `NEED_DISCONNECT`.
- **Dependencies:** Attempt counter and policy limit in auth engine.
- **Integration role:** Brute-force/thrashing mitigation behavior.
- **Risks:** Threshold value is implicitly encoded as 6th failure; policy changes will require test updates.
- **Study notes:** Useful to locate lockout constant and retry accounting logic.

### `sources/base-system/dbus/test/data/auth/fallback.auth-script`
- **Purpose:** Tests client fallback from default `EXTERNAL` to secondary `DBUS_COOKIE_SHA1`.
- **Important symbols/config:** `CLIENT`; first `AUTH` rejected with mech list `EXTERNAL DBUS_COOKIE_SHA1 ...`; second `AUTH` then `OK`; `BEGIN` authenticated.
- **Dependencies:** Client mech-priority logic and parsing of server `REJECTED` mech list.
- **Integration role:** Verifies resilient negotiation across multiple supported mechs.
- **Risks:** Cookie mech internals bypassed with synthetic `OK`.
- **Study notes:** Complements anonymous fallback by targeting default-to-secondary flow.

### `sources/base-system/dbus/test/data/auth/invalid-command-client.auth-script`
- **Purpose:** Ensures client handles unknown server command by returning `ERROR`.
- **Important symbols/config:** `CLIENT`; after initial `AUTH`, server sends `NONEXISTENT_COMMAND ...`; client expected `ERROR` and remains waiting.
- **Dependencies:** Client command dispatcher/error path.
- **Integration role:** Protocol robustness against malformed or unsupported peer input.
- **Risks:** Single invalid token case; malformed argument shape variants not explored.
- **Study notes:** Good quick check for parser hardening on client side.

### `sources/base-system/dbus/test/data/auth/invalid-command.auth-script`
- **Purpose:** Server-side analogue: server should emit `ERROR` on unknown incoming command.
- **Important symbols/config:** `SERVER`; `SEND 'NONEXISTENT_COMMAND ...'`; expect `ERROR`; state remains waiting.
- **Dependencies:** Server parser/dispatcher validation.
- **Integration role:** Symmetric robustness coverage for both endpoints.
- **Risks:** Does not test disconnect/escalation policy for repeated protocol violations.
- **Study notes:** Pair with client version to verify bidirectional defensive parsing.

### `sources/base-system/dbus/test/data/auth/invalid-hex-encoding.auth-script`
- **Purpose:** Verifies invalid hex in auth argument is rejected as protocol error.
- **Important symbols/config:** `AUTH EXTERNAL willy` (non-hex), `EXPECT_COMMAND ERROR`, stay in waiting state.
- **Dependencies:** Hex decoder/validator in auth parser.
- **Integration role:** Input sanitization guard for EXTERNAL authz-id field.
- **Risks:** Only one malformed token example; edge cases like odd-length hex not shown.
- **Study notes:** Indicates parser should fail fast without authenticating or disconnecting immediately.

### `sources/base-system/dbus/test/data/auth/mechanisms.auth-script`
- **Purpose:** Checks server returns mechanism list when receiving blank `AUTH`.
- **Important symbols/config:** `SERVER`; `SEND AUTH`; expect `REJECTED`; remain waiting.
- **Dependencies:** SASL negotiation entry behavior and mechanism advertisement.
- **Integration role:** Discovery/bootstrap step for client mechanism selection.
- **Risks:** Script validates command type/state only, not exact mechanism list content.
- **Study notes:** Minimal probe for mechanism enumeration handshake.

