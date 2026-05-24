# Research: sources/base-system/networkmanager/src/core/supplicant/tests/test-supplicant-config.c

Source group: `group-003992-9476f895ae60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/core/supplicant/tests/meson.build`

- **Purpose**: Defines and registers the supplicant config unit test binary `test-supplicant-config`.
- **Important symbols/config**:
  - `test_unit = 'test-supplicant-config'`
  - `executable(...)` builds from `test-supplicant-config.c` with `libNetworkManagerTest_dep` and `test_c_flags`.
  - `test(...)` runs via shared `test_script`, passes `test_args + [exe.full_path()]`, and applies `default_test_timeout`.
- **Dependencies**: Meson test harness variables/macros from parent build (`libNetworkManagerTest_dep`, `test_script`, `test_args`, `default_test_timeout`).
- **Integration role**: Connects this test source into NetworkManager’s automated core/supplicant test suite namespace (`supplicant/test-supplicant-config`).
- **Risks**:
  - Hidden coupling to parent Meson variables; failures can come from harness config, not test logic.
  - Timeout inherited globally; heavy CI load could cause false negatives if too strict.
- **Study notes**:
  - Start here when tracing “why test didn’t run” issues (binary wiring, args, timeout).
  - Confirms this is a unit-style test executed through the common script wrapper, not standalone direct execution.

---

### FILE: `sources/base-system/networkmanager/src/core/supplicant/tests/test-supplicant-config.c`

- **Purpose**: Validates translation of `NMConnection` wireless settings into wpa_supplicant config (`GVariant` dict) and validates capability-bitmask helpers.
- **Important symbols/config**:
  - `build_supplicant_config(...)`: central helper; calls:
    - `nm_supplicant_config_add_setting_wireless`
    - `nm_supplicant_config_add_setting_wireless_security` or `nm_supplicant_config_add_no_security`
    - `nm_supplicant_config_add_bgscan`
    - `nm_supplicant_config_to_variant`
  - `validate_opt(...)`: asserts key existence/type/value for `INT`, `BYTES`, `KEYWORD/STRING`.
  - `new_basic_connection(...)`: creates baseline Wi-Fi + IPv4 auto NM connection.
  - Test cert root: `TEST_CERT_DIR` for EAP-TLS fixtures.
  - Registered test cases in `main()`:
    - open Wi-Fi, WEP variants, WPA-PSK variants/PMF, SAE, EAP locked/unlocked/FILS, Suite-B-192, capability mask macros.
- **Dependencies**:
  - GLib test framework (`g_test_*`, assertions, `GVariant`, `GBytes`).
  - NetworkManager internal test/core APIs (`nm-default-daemon.h`, `nm-supplicant-config.h`, `nm-test-utils-core.h`).
  - External fixture files under `.../tests/certs` (`test-cert.p12`, `test-ca-cert.pem`).
- **Integration role**:
  - Regression guard for NetworkManager-to-supplicant option mapping (`ssid`, `key_mgmt`, `proto`, `pairwise`, `group`, `bgscan`, `fragment_size`, etc.).
  - Captures behavior under capability masks (`PMF`, `FILS`) and security modes (WEP/WPA-PSK/SAE/EAP/Suite-B-192).
  - Verifies both emitted config values and expected log messages (`NMTST_EXPECT_NM_INFO`).
- **Risks**:
  - Log-string coupling is brittle; formatting/log text changes can fail tests without behavior regressions.
  - Strong assumptions about exact output strings (example: expected key_mgmt `" WPA-PSK-SHA256"` with leading space in one branch) can encode quirks.
  - EAP tests depend on fixture paths/cert parsing; environment/path issues can fail otherwise-correct logic.
  - Helper `validate_opt` returns `found` but most callers don’t assert it, so missing keys may go unnoticed unless another assertion catches it.
- **Study notes**:
  - Best entry points: `test_wifi_wpa_psk_types`, `test_wifi_eap_unlocked_bssid`, `test_wifi_eap_suite_b_generation` for modern security-path coverage.
  - Capability semantics are explicitly exercised in `test_suppl_cap_mask`; use it when modifying mask macros.
  - When changing supplicant option-generation code, update both value assertions and expected log patterns in tandem.

