# Research: sources/base-system/iwd/autotests/testKnownNetworks/known_networks/ssidEAP-TLS.8021x

Source group: `group-003421-0b7816811bf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `hotspot.conf` (`sources/base-system/iwd/autotests/testKnownNetworks/known_networks/hotspot.conf`)
- **Purpose:** Test fixture for a known-network profile using **EAP-TTLS** with hotspot metadata.
- **Important symbols/config:**
  - `[Security]`
    - `EAP-Method=TTLS`
    - `EAP-Identity=anonymous@example.com`
    - `EAP-TTLS-Phase2-Method=Tunneled-MSCHAPv2`
  - `[Hotspot]`
    - `NAIRealmNames=realm1.random.net,example.com`
    - `Name=Hotspot Network`
  - `[Settings]`
    - `AutoConnect=False`
- **Dependencies:** iwd profile parser/support for EAP-TTLS, phase2 auth parsing, hotspot/NAI realm handling, and settings parsing.
- **Integration role:** Used by `testKnownNetworks` to validate import/interpretation of enterprise hotspot profiles and non-autoconnect behavior.
- **Risks:** Values are synthetic; real deployments may require cert validation/options not shown. `AutoConnect=False` may hide auto-join regressions if reused blindly.
- **Study notes:** Good reference for minimal TTLS + hotspot metadata profile structure.

### `ssidEAP-TLS.8021x` (`sources/base-system/iwd/autotests/testKnownNetworks/known_networks/ssidEAP-TLS.8021x`)
- **Purpose:** Test fixture for an **802.1X EAP-TLS** known network.
- **Important symbols/config:**
  - `EAP-Method=TLS`
  - `EAP-TLS-CACert=/tmp/certs/cert-ca.pem`
  - `EAP-TLS-ClientCert=/tmp/certs/cert-client.pem`
  - `EAP-TLS-ClientKey=/tmp/certs/cert-client-key-pkcs8.pem`
  - `EAP-Identity=abc@example.com`
- **Dependencies:** File-path based certificate/key loading; parser support for TLS credential keys; test environment expected to provide `/tmp/certs/*`.
- **Integration role:** Validates parsing and persistence/recognition of cert-based enterprise auth profiles in known-networks tests.
- **Risks:** Hardcoded `/tmp` paths are environment-sensitive; missing test cert material will cause failures unrelated to parser logic.
- **Study notes:** Shows required core fields for EAP-TLS in this test suite; key format appears PKCS#8.

### `ssidOpen.open` (`sources/base-system/iwd/autotests/testKnownNetworks/known_networks/ssidOpen.open`)
- **Purpose:** Fixture for an **open (unencrypted)** SSID profile.
- **Important symbols/config:** Empty file (no sections/keys).
- **Dependencies:** Relies on filename/extension and loader defaults rather than explicit security stanza.
- **Integration role:** Negative/minimal-case input to ensure open networks are accepted without security parameters.
- **Risks:** Ambiguity if parser behavior changes around empty files; may conflate “open network” with “missing/invalid config” if validation tightens.
- **Study notes:** Useful edge case for parser defaults and error classification.

### `ssidPSK.psk` (`sources/base-system/iwd/autotests/testKnownNetworks/known_networks/ssidPSK.psk`)
- **Purpose:** Fixture for a WPA-PSK known network.
- **Important symbols/config:**
  - `[Security]`
  - `PreSharedKey=3397a05e2cf7b50a179ecc876422a40c84626d7eb3261d9baa080032b843f066` (64-hex PSK)
- **Dependencies:** PSK parser/validator for raw 256-bit hex key format.
- **Integration role:** Baseline test input for standard PSK profile handling in known-networks logic.
- **Risks:** Static key reused across fixtures; not suitable as security example outside tests.
- **Study notes:** Demonstrates raw PSK form (not passphrase), useful for format-validation paths.

### `ssidTKIP.psk` (`sources/base-system/iwd/autotests/testKnownNetworks/known_networks/ssidTKIP.psk`)
- **Purpose:** Additional PSK fixture, likely tied to a TKIP-related test scenario by naming.
- **Important symbols/config:**
  - Same as `ssidPSK.psk`: `[Security]` + identical `PreSharedKey` value.
- **Dependencies:** Same PSK parsing path; any TKIP distinction likely comes from surrounding test metadata or mocked AP capabilities, not this file content.
- **Integration role:** Provides a second PSK profile input for scenario separation in tests.
- **Risks:** Name/content mismatch risk: file name implies TKIP, but config alone does not encode cipher suite; could mislead readers.
- **Study notes:** Investigate companion test code to see where TKIP semantics are injected (since not present in this fixture).

