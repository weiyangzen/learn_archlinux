# Research: sources/base-system/networkmanager/src/core/devices/wifi/tests/test-devices-wifi.c

Source group: `group-003959-612ed390e526`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/devices/wifi/tests/test-devices-wifi.c`

**Purpose**
- GLib unit-test suite for Wi-Fi connection completion and Wi-Fi utility helpers in NetworkManager.
- Primarily validates `nm_wifi_utils_complete_connection()`, `nm_wifi_utils_level_to_quality()`, and `nmtst_ssids_options_to_ptrarray()` behavior across security-mode combinations and edge cases.

**Important symbols / configuration**
- `COMPARE(...)` macro: central assertion helper for success/failure paths; does exact connection equality (`NM_SETTING_COMPARE_FLAG_EXACT`) and error-domain/code checks.
- `complete_connection(...)`: wrapper that ensures a wireless setting exists, builds SSID bytes, and calls `nm_wifi_utils_complete_connection(...)`.
- Builder helpers:
- `set_items(...)` maps `KeyData` arrays into setting properties (string/uint/int/boolean/bytes and list-like special props).
- `fill_wifi[_empty]()`, `fill_wsec()`, `fill_8021x()`, `create_basic()` create/seed `NMConnection` objects for tests.
- Security scenario index model:
- `IDX_*` enum + `flags_for_idx()`, `wpa_flags_for_idx()`, `rsn_flags_for_idx()`, `error_code_for_idx()` generate AP capability matrices and expected error classes.
- Test registration in `main()` uses many `g_test_add_data_func()` loops to sweep WPA/RSN permutations.

**Dependencies**
- NetworkManager core/types: `nm-device-wifi`, `nm-wifi-utils`, `libnm-core-intern`.
- GLib/GObject test and data APIs: `GError`, `GBytes`, `GVariant`, `g_test_*`, `g_assert_*`.
- NM test utilities: `nm-test-utils-core.h`, random/ref-sink behavior helpers.

**Integration role**
- Acts as regression guard for Wi-Fi security auto-completion logic:
- Open AP vs privacy-only AP vs WPA/RSN AP handling.
- LEAP, static WEP, dynamic WEP, WPA-PSK, WPA-EAP compatibility/invalidity decisions.
- Also protects utility-layer conversions/parsing:
- Signal-level-to-quality normalization for dBm/percent/WEXT-like inputs.
- SSID options variant (`aay`) conversion to `GPtrArray<GBytes>`.

**Risks / gaps**
- Heavy table-driven branching means subtle helper logic errors can misclassify many cases at once.
- Expected outcomes are largely property-exact snapshots; changes in default-setting normalization may cause broad test churn.
- Coverage is strong on security-mode combinations but does not exercise runtime device state transitions, only pure completion/validation behavior.

**Study notes**
- Start with `complete_connection()` + `COMPARE()` to understand pass/fail semantics.
- Then trace one family end-to-end: `test_ap_wpa_psk_connection_base()` and `test_ap_wpa_eap_connection_base()`.
- For capability mapping, read `IDX_*` + `*_for_idx()` helpers before reading looped registrations in `main()`.
- Utility tests at end (`test_strength_*`, `test_ssids_options_to_ptrarray`) are independent and easier entry points for understanding non-connection helpers.

