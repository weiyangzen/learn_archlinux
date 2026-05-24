## `test-ifcfg-rh.c` (chunk 2/2) — Research Notes

### Purpose
This chunk is the large integration/regression test surface for the `ifcfg-rh` settings plugin in NetworkManager.  
It validates read/write round-trips between `NMConnection` objects and `ifcfg-*`/`keys-*` files across many device types and edge cases.

### Important Symbols and Configuration
- Test groups in this chunk:
  - Wi-Fi write/read variants: LEAP, WPA-PSK, WPA-EAP (TLS/TTLS/MSCHAPv2), dynamic WEP, secret-flag behavior, migration cases (WPA -> open/WEP).
  - s390 wired (`qeth`, `ctc`) handling and option serialization.
  - VLAN read/write permutations (flags, legacy keys, `VLAN_ID`, `PHYSDEV`, reorder behavior).
  - Bond/bridge/team controller/port read-write coverage (including bond/team ports on InfiniBand).
  - InfiniBand and IPoIB pkey/interface-name semantics.
  - DCB/FCoE parsing/writing, including validation failures.
  - SR-IOV and TC config parsing/writing.
  - Proxy setting read/write.
  - Utility-level tests: escaping (`svUnescape`), filename/path helpers, ignored-file detection, well-known key table, route syntax detection, ethtool name mapping.
- Core helper/test APIs used repeatedly:
  - `_connection_from_file(...)`, `_connection_from_file_fail(...)`
  - `_writer_new_connection(...)`, `_writer_new_connec_exp(...)`, `_writer_update_connection(...)`, `_writer_new_connection_fail(...)`
  - `nmtst_assert_connection_equals(...)`, `nmtst_assert_connection_verifies(...)`
  - `utils_get_keys_path(...)`, `utils_get_ifcfg_path(...)`, `utils_should_ignore_file(...)`
- Test registration is centralized in `main()` via `g_test_add_func` / `g_test_add_data_func` under prefix `"/settings/plugins/ifcfg-rh/"`.

### Dependencies
- GLib test/runtime: `g_test_*`, `GError`, `GBytes`, `GPtrArray`, string/file utilities.
- NetworkManager setting classes/APIs:
  - `NMSettingConnection`, `Wireless`, `WirelessSecurity`, `8021x`, `Bond`, `Bridge`, `Team`, `Vlan`, `Dcb`, `Sriov`, `TCConfig`, `Proxy`, etc.
- ifcfg-rh internal helpers and shell-variable file utilities:
  - `shvarFile`, `_svOpenFile`, `_svGetValue_check`, `svWriteFile`, `svEscape/svUnescape_full`.
- Expected fixture files under `TEST_IFCFG_DIR` and scratch output under `TEST_SCRATCH_DIR`.

### Integration Role
This chunk acts as a compatibility contract for the plugin:
- Confirms parser behavior for legacy/new syntaxes and malformed inputs.
- Confirms writer canonicalization and key cleanup on config transitions.
- Guards secret persistence semantics (system-owned vs agent-owned/not-saved).
- Ensures low-level utility functions keep stable behavior required by parser/writer.

### Risks and Fragility Points
- Heavy dependence on golden `.cexpected` fixtures; small formatting changes can break many tests.
- Some tests intentionally rely on normalized vs non-normalized comparisons; behavior shifts in normalization may cascade.
- Randomized branches (`nmtst_get_rand_*`) increase coverage but can complicate reproducibility if a latent edge fails.
- Secret handling tests are sensitive to ownership flag semantics and file side effects (`keys-*` creation/absence).
- Backward-compat escaping behavior is intentionally preserved even when non-shell-like; refactors here are high-risk.

### Study Notes
- Read this chunk by subsystem: Wi-Fi/security -> VLAN -> bond/bridge/team -> DCB/SR-IOV/TC -> utility functions -> `main()` registration map.
- For implementation tracing, pair each test with corresponding parser/writer modules in `ifcfg-rh` core (`reader`, `writer`, utilities).
- Use `main()` as an index: test path names map directly to behavioral contracts the plugin is expected to maintain.
