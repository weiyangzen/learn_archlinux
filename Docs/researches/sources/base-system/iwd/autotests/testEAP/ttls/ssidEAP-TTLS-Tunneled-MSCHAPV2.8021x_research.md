# Research: sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-Tunneled-MSCHAPV2.8021x

Source group: `group-003410-e1caae27a978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-CHAP.8021x`
- **Purpose:** TTLS profile variant for inner auth `Tunneled-CHAP`, likely used to validate CHAP phase-2 handling in EAP-TTLS autotests.
- **Important symbols/config:** `EAP-Method=TTLS`, outer identity `EAP-Identity=ttls@example.com`, `EAP-TTLS-Phase2-Method=Tunneled-CHAP`, `AutoConnect=False`.
- **Dependencies:** iwd EAP-TTLS implementation; test agent path for credential prompting when phase-2 identity/password are omitted (commented keys).
- **Integration role:** Covers interactive credential acquisition flow for TTLS+CHAP in the test matrix.
- **Risks:** Non-interactive runs may stall/fail if agent prompting is not available; fixed test identity values may not match external RADIUS setups.
- **Study notes:** This file explicitly documents agent fallback behavior via commented `EAP-TTLS-Phase2-Identity` and `...Password`.

### `sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-MD5.8021x`
- **Purpose:** TTLS profile for inner `MD5` auth with full credential and cert material provided.
- **Important symbols/config:** `EAP-TTLS-CACert`, `EAP-TTLS-ClientCert`, `EAP-TTLS-ClientKey`, `EAP-TTLS-Phase2-Method=MD5`, explicit phase-2 identity/password, `AutoConnect=False`.
- **Dependencies:** Certificate/key files under `/tmp/certs/*`; iwd support for TTLS+MD5 and client cert/key loading.
- **Integration role:** Represents a fully specified, non-interactive TTLS case (no agent prompt required) and exercises cert/key path handling.
- **Risks:** Hardcoded `/tmp/certs` paths are environment-sensitive; plaintext phase-2 password in test config.
- **Study notes:** Includes both server trust (`CACert`) and client auth material, unlike some other TTLS fixtures.

### `sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-MSCHAPV2.8021x`
- **Purpose:** TTLS profile variant for inner `MSCHAPV2`.
- **Important symbols/config:** `EAP-Method=TTLS`, outer identity, CA/client cert/client key, `EAP-TTLS-Phase2-Method=MSCHAPV2`, phase-2 identity present.
- **Dependencies:** `/tmp/certs/*` artifacts (notably key `cert-client-key-v2-des-ede3.pem`); iwd TTLS/MSCHAPV2 support.
- **Integration role:** Adds MSCHAPV2 inner-method coverage with certificate-backed outer tunnel setup.
- **Risks:** No phase-2 password shown; behavior may depend on agent prompting or external test harness injection. No `[Settings]` block shown in snippet, so autoconnect behavior is implicit/default.
- **Study notes:** Method naming here is plain `MSCHAPV2` (not `Tunneled-*`), useful when comparing parser/alias handling across fixtures.

### `sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-Tunneled-MSCHAP.8021x`
- **Purpose:** TTLS fixture for inner `Tunneled-MSCHAP`.
- **Important symbols/config:** `EAP-TTLS-Phase2-Method=Tunneled-MSCHAP`; phase-2 identity/password intentionally commented; `AutoConnect=False`.
- **Dependencies:** Agent prompt flow for missing MSCHAP phase-2 credentials.
- **Integration role:** Interactive credential-path coverage for TTLS tunneled MSCHAP.
- **Risks:** Test reliability depends on agent availability and prompt handling.
- **Study notes:** Comments clearly indicate expected runtime credential request behavior.

### `sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-Tunneled-MSCHAPV2.8021x`
- **Purpose:** TTLS fixture for inner `Tunneled-MSCHAPv2`.
- **Important symbols/config:** `EAP-TTLS-Phase2-Method=Tunneled-MSCHAPv2`; phase-2 credentials commented out; `AutoConnect=False`.
- **Dependencies:** Agent-driven credential entry for MSCHAPv2 phase-2 values.
- **Integration role:** Complements non-tunneled `MSCHAPV2` fixture by testing tunneled-method naming/behavior with interactive auth data.
- **Risks:** Case/style variation (`MSCHAPv2` vs `MSCHAPV2`) may be parser-sensitive if aliases are not normalized.
- **Study notes:** Good candidate for checking whether iwd treats method tokens case-insensitively or via explicit aliases.

### `sources/base-system/iwd/autotests/testEAP/ttls/ssidEAP-TTLS-Tunneled-PAP.8021x`
- **Purpose:** TTLS fixture for inner `Tunneled-PAP`.
- **Important symbols/config:** `EAP-TTLS-Phase2-Method=Tunneled-PAP`; commented phase-2 identity/password; `AutoConnect=False`.
- **Dependencies:** Agent prompt path for PAP credentials.
- **Integration role:** Provides PAP coverage in TTLS inner-method test set, focused on interactive credential acquisition.
- **Risks:** Missing explicit credentials can block unattended execution without agent support.
- **Study notes:** Pattern matches CHAP/MSCHAP tunneled fixtures, suggesting deliberate matrix coverage of inner auth types with common prompt-driven behavior.

