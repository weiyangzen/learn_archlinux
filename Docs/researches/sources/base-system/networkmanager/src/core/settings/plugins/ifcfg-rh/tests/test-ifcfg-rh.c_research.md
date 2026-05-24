# Research: sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/test-ifcfg-rh.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/test-ifcfg-rh.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/test-ifcfg-rh.c/chunk-e18fe7561b9a-00001-of-00002_research.md` |
| 2 | 262144-454707 | `Docs/researches/chunks/sources/base-system/networkmanager/src/core/settings/plugins/ifcfg-rh/tests/test-ifcfg-rh.c/chunk-e18fe7561b9a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e18fe7561b9a-00001-of-00002`

## `test-ifcfg-rh.c` (CHUNK `e18fe7561b9a` 00001/00002)

### Purpose
This chunk is the core regression/round-trip test harness for NetworkManager’s `ifcfg-rh` plugin. It validates that:
- ifcfg/network files are parsed into `NMConnection` objects correctly.
- `NMConnection` objects are written back to ifcfg format correctly.
- read → write → reread behavior is stable across many profile types and edge cases.

### Important symbols and configuration
- Path macros:
  - `TEST_IFCFG_DIR`, `TEST_SCRATCH_DIR`, `TEST_SCRATCH_DIR_TMP`
- File helper/assert macros:
  - `_svOpenFile`, `_svGetValue_check`
- Round-trip helpers:
  - `_writer_update_connection[_reread]`
  - `_writer_new_connection[_reread|_FIXME|_fail]`
  - `_connection_from_file`, `_connection_from_file_fail`
- Expected-output control:
  - `NO_EXPECTED`
  - `_assert_expected_content()` supports `${UUID}` substitution.
  - Env toggles to rewrite expected fixtures:
    - `NMTST_IFCFG_RH_UPDATE_EXPECTED`
    - `NM_TEST_REGENERATE=1`
- Known mismatch handling:
  - `_assert_reread_same_FIXME()` marks expected failures needing investigation.

### Dependencies
- Heavy use of libnm setting APIs:
  - `NMSettingConnection`, `Wired`, `Wireless`, `WirelessSecurity`, `IP4/IP6`, `8021x`, `Ethtool`, etc.
- ifcfg-rh plugin internals:
  - `nms-ifcfg-rh-reader.h`, `...writer.h`, `...utils.h`
- Test infra:
  - `nm-test-utils-core.h`, `nmtst_*` helpers for assertions, object creation, randomization, warnings.
- shvar parser/writer APIs:
  - `svOpenFile`, `svGetValue`, `svSetValueStr`, `svWriteFile` for direct key checks.

### Integration role
This file is effectively the contract suite for `ifcfg-rh` behavior. It anchors compatibility for:
- Wired/Wi-Fi parsing semantics.
- Secret handling (agent-owned/system-owned flags, keyfile permissions).
- Routing/routes/routing-rule conversion fidelity.
- `ETHTOOL_OPTS` translation for legacy ifcfg interoperability.
- Specialized platform parsing (s390 qeth/ctc).
Because tests inspect exact generated text (`*.cexpected`), they also enforce serialization format stability, not just semantic equality.

### What this chunk covers (high level)
- Generic parsing/writing helpers and fixture comparison logic.
- Wired profile read tests:
  - static/manual, DHCP, DHCP+manual IP, no-prefix inference, routes (new + legacy), gateway behavior, DEFROUTE, never-default, link-local, DHCP hostnames.
- Wireless read tests:
  - open/WEP/WPA-PSK/SAE/OWE/LEAP/802.1X variants, SSID quoting/hex/bad-input, hidden SSID, MAC randomization, band/channel constraints.
- 802.1X certificate/key handling:
  - path vs blob nuances, secret flags, phase2 cert/key validation.
- Write/round-trip tests for:
  - DNS options, wake-on-lan, autonegotiation, band settings, AP mode, static configs, aliases, routing rules, match setting, etc.
- Randomized ethtool round-trip stress loop (`test_roundtrip_ethtool`).

### Risks and fragile areas
- Explicit `FIXME` paths indicate known non-idempotent behavior in reread comparisons.
- Expected-file rewriting via env vars can mask regressions if used carelessly.
- Some tests acknowledge format lossiness (example: `onlink=0` not preserved in ifcfg); equality must be patched post-read.
- Alias handling order is non-deterministic; tests avoid strict ordering, signaling potential flakiness if assumptions change.
- Secret/cert scheme transitions (blob → path on reread) are intentionally asymmetric and easy to break during refactors.

### Study notes
- Treat helper macros/functions at the top as the testing DSL for the rest of the file.
- Distinguish semantic equality checks (`nmtst_assert_connection_equals`) from exact file content checks (`_assert_expected_content`).
- Pay attention to cases that validate warning text (`NMTST_EXPECT_NM_WARN`): parser diagnostics are part of behavior.
- This chunk ends mid-function (`test_write_wifi_wep_104_ascii` continuation likely in chunk 00002), so registration (`main`/test additions) is not visible yet.

### Chunk 2: `chunk-e18fe7561b9a-00002-of-00002`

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
