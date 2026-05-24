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
