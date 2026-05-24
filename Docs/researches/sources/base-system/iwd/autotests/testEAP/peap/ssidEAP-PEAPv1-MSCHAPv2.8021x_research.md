# Research: sources/base-system/iwd/autotests/testEAP/peap/ssidEAP-PEAPv1-MSCHAPv2.8021x

Source group: `group-003407-cbe639a6ec41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ssidEAP-PEAP-GTC.8021x`
- **Purpose:** Test PEAP with inner method `GTC` in iwd EAP autotests.
- **Important config:** `EAP-Method=PEAP`; outer identity `peap@example.com`; CA/client cert/key paths; inner `EAP-PEAP-Phase2-Method=GTC`; phase2 identity/password present.
- **Dependencies:** `/tmp/certs/cert-ca.pem`, `/tmp/certs/cert-client.pem`, `/tmp/certs/cert-client-key-pkcs8.pem`; test harness must provide reachable EAP server accepting these creds.
- **Integration role:** One matrix case in PEAP phase2 coverage, with `AutoConnect=false` to keep execution deterministic/manual.
- **Risks:** Hardcoded temp cert paths and plaintext password; failures can be environment setup rather than protocol logic.
- **Study notes:** Good baseline for “PEAP + credentialed phase2” shape (identity + password fields required).

### `ssidEAP-PEAP-MD5.8021x`
- **Purpose:** Test PEAP with inner `MD5`.
- **Important config:** Same outer PEAP/cert material as above; `EAP-PEAP-Phase2-Method=MD5`; phase2 identity/password set.
- **Dependencies:** Same `/tmp/certs/*` files and MD5-capable backend in test server.
- **Integration role:** Validates PEAP tunnel with challenge/response-style inner auth variant.
- **Risks:** Extra blank lines in file may expose parser strictness issues if parser behavior changes.
- **Study notes:** Compare behavior/errors against GTC/MSCHAPV2 to isolate phase2-method-specific regressions.

### `ssidEAP-PEAP-MSCHAPv2.8021x`
- **Purpose:** Test PEAP with inner `MSCHAPV2`.
- **Important config:** Outer PEAP identity `peap@example.com`; cert chain + client key; `EAP-PEAP-Phase2-Method=MSCHAPV2`; phase2 identity/password.
- **Dependencies:** Same cert files; server must allow MSCHAPv2 inner auth for provided credentials.
- **Integration role:** Common enterprise PEAP variant coverage.
- **Risks:** Plaintext secret in fixture; auth failures may come from server-side user db mismatch.
- **Study notes:** Serves as likely “real-world” PEAP profile among this set.

### `ssidEAP-PEAP-SIM.8021x`
- **Purpose:** Test PEAP with inner `SIM`.
- **Important config:** Outer PEAP identity/certs/key present; `EAP-PEAP-Phase2-Method=SIM`; no phase2 identity/password fields.
- **Dependencies:** Same cert files plus SIM-capable test backend/state.
- **Integration role:** Covers non-password inner method parsing/negotiation path.
- **Risks:** Easy to misread as incomplete config; absence of phase2 creds is intentional for SIM.
- **Study notes:** Useful contrast file for which phase2 keys are method-dependent.

### `ssidEAP-PEAPv0-GTC.8021x`
- **Purpose:** PEAPv0-labeled fixture with inner `GTC`.
- **Important config:** Same as PEAP-GTC, but outer identity is `peapv0@example.com`; no explicit `PEAP-Version` key present.
- **Dependencies:** Same cert files and matching server-side account/expectation for this identity.
- **Integration role:** Part of filename-driven v0/v1 scenario matrix.
- **Risks:** Version intent is implicit (filename/identity), so mapping to actual PEAP version depends on test harness/server behavior.
- **Study notes:** Key point: filename carries semantics not visible in config keys.

### `ssidEAP-PEAPv0-MD5.8021x`
- **Purpose:** PEAPv0-labeled case with inner `MD5`.
- **Important config:** Outer identity `peapv0@example.com`; cert/key paths; inner `MD5`; phase2 identity/password.
- **Dependencies:** Same `/tmp/certs/*`; backend must support this user + inner method.
- **Integration role:** v0+MD5 cell in combinational test coverage.
- **Risks:** Hidden coupling between filename and external test orchestration.
- **Study notes:** Compare with non-v0 MD5 file to see whether only identity/label differs.

### `ssidEAP-PEAPv0-MSCHAPv2.8021x`
- **Purpose:** PEAPv0-labeled case with inner `MSCHAPV2`.
- **Important config:** Outer identity `peapv0@example.com`; same cert triplet; phase2 identity/password for MSCHAPV2.
- **Dependencies:** Cert files and matching EAP server config.
- **Integration role:** v0+MSCHAPV2 coverage in PEAP suite.
- **Risks:** If test infra ignores filename conventions, this may collapse into a duplicate of non-v0 behavior.
- **Study notes:** Useful for verifying version-specific negotiation paths when infra enforces them.

### `ssidEAP-PEAPv0-SIM.8021x`
- **Purpose:** PEAPv0-labeled case with inner `SIM`.
- **Important config:** Outer identity `peapv0@example.com`; cert/key paths; inner method `SIM`; no phase2 credentials.
- **Dependencies:** Same cert files and SIM-enabled backend.
- **Integration role:** Non-password phase2 branch under v0-labeled scenarios.
- **Risks:** Same implicit-version ambiguity; SIM backend availability can be a flaky dependency.
- **Study notes:** Check parser expectations for missing phase2 identity/password with `SIM`.

### `ssidEAP-PEAPv1-GTC.8021x`
- **Purpose:** PEAPv1-labeled fixture with inner `GTC`.
- **Important config:** Outer identity `peapv1@example.com`; cert/key paths; inner `GTC` + phase2 identity/password.
- **Dependencies:** `/tmp/certs/*` and v1-associated server/test profile.
- **Integration role:** v1+GTC matrix entry.
- **Risks:** No explicit version key; behavior relies on external orchestration conventions.
- **Study notes:** Mirrors v0/non-versioned structure except identity label.

### `ssidEAP-PEAPv1-MD5.8021x`
- **Purpose:** PEAPv1-labeled fixture with inner `MD5`.
- **Important config:** `EAP-Method=PEAP`; outer `peapv1@example.com`; certs/key; inner MD5 with phase2 identity/password.
- **Dependencies:** Same cert files and MD5-capable test server path.
- **Integration role:** v1+MD5 branch in PEAP coverage set.
- **Risks:** Static secrets and temp paths; implicit version signaling.
- **Study notes:** Good candidate to inspect alongside v0/non-versioned MD5 for true differentiator in harness.

### `ssidEAP-PEAPv1-MSCHAPv2.8021x`
- **Purpose:** PEAPv1-labeled fixture with inner `MSCHAPV2`.
- **Important config:** Outer identity `peapv1@example.com`; CA/client cert + key; phase2 method MSCHAPV2 plus identity/password.
- **Dependencies:** Cert files and backend support for this combo.
- **Integration role:** Enterprise-like inner method under v1-labeled scenario.
- **Risks:** Could mask version-regression testing if orchestration does not bind filename semantics.
- **Study notes:** Strong comparison point vs `PEAP-MSCHAPv2` and `PEAPv0-MSCHAPv2`.

### `ssidEAP-PEAPv1-SIM.8021x`
- **Purpose:** PEAPv1-labeled fixture with inner `SIM`.
- **Important config:** Outer PEAP identity `peapv1@example.com`; cert material; `EAP-PEAP-Phase2-Method=SIM`; no phase2 user/password.
- **Dependencies:** Same cert files and SIM-compatible EAP test setup.
- **Integration role:** v1+SIM matrix endpoint; validates non-credential phase2 path.
- **Risks:** Environment sensitivity (SIM backend/test vectors) and implicit version encoding.
- **Study notes:** Highlights method-dependent key presence and shared baseline (`AutoConnect=false`) across the whole group.

