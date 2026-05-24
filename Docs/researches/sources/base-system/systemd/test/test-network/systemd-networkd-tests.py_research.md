# Research: sources/base-system/systemd/test/test-network/systemd-networkd-tests.py

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/test/test-network/systemd-networkd-tests.py`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/test/test-network/systemd-networkd-tests.py/chunk-771b075be955-00001-of-00002_research.md` |
| 2 | 262144-455855 | `Docs/researches/chunks/sources/base-system/systemd/test/test-network/systemd-networkd-tests.py/chunk-771b075be955-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-771b075be955-00001-of-00002`

## `sources/base-system/systemd/test/test-network/systemd-networkd-tests.py` (CHUNK `00001/00002`)

### Purpose
This chunk is the core test harness plus a large body of integration tests for `systemd-networkd` and related tools (`networkctl`, `systemd-networkd-wait-online`, `resolvectl`, `timedatectl`).  
It prepares an isolated runtime testbed under `/run/*`, starts/stops systemd units, creates/removes network objects, and verifies kernel/networkd state via `ip`, `tc`, `busctl`, sysctls, and state files.

### Important symbols and configuration
- Runtime dirs/files:
  - `network_unit_dir`, `networkd_conf_dropin_dir`, `networkd_ci_temp_dir`, `udev_rules_dir`, `credstore_dir`
  - PID/log/lease files for `dnsmasq`, `isc-dhcpd`, `radvd`
- Binary discovery:
  - `networkd_bin`, `resolved_bin`, `timesyncd_bin`, `wait_online_bin`, `networkctl_bin`, `resolvectl_bin`, `timedatectl_bin`, `udevadm_bin`
- Execution wrappers:
  - `check_output`, `call`, `call_check`, `call_quiet`, `run` (uniform subprocess behavior + error handling)
- Environment/instrumentation toggles:
  - `use_valgrind`, `enable_debug`, `asan_options`, `lsan_options`, `ubsan_options`, `with_coverage`, `show_journal`
- Testbed lifecycle:
  - `setUpModule()` / `tearDownModule()` save and restore host state (active units, links, routes, policy rules, timezone)
  - `setup_system_units()` injects service drop-ins (test mode, sanitizer/valgrind env, debug logging)
- Utility mixin:
  - `Utilities` provides wait/assert helpers (`wait_online`, `wait_operstate`, `wait_address`, `check_networkd_log`, `networkctl_check_unit`, etc.)
- Conditional execution:
  - `expectedFailureIfModuleIsNotAvailable(...)`
  - `@unittest.skipUnless(compare_kernel_version(...))`
  - CPU-count based skips

### Dependencies
- Python: stdlib + `psutil`; optional `packaging.version` for kernel gating.
- System tools/services: `systemctl`, `journalctl`, `ip`, `tc`, `busctl`, `udevadm`, `dnsmasq`, `dhcpd`, `radvd`, `wg`, `nft`, plus kernel modules (`vxlan`, `wireguard`, `l2tp_*`, `sch_*`, etc.).
- Requires privileged execution and a systemd-based environment (as comments note, intended inside mkosi/QEMU test VM).

### Integration role
- Acts as end-to-end behavioral validation for networkd:
  - netdev kinds (bond/bridge/vlan/vxlan/tunnels/wireguard/macsec/etc.),
  - address/route/routing-policy-rule/nexthop semantics,
  - wait-online and DNS readiness behavior,
  - sysctl, qdisc/traffic control, and state-file synchronization.
- Uses config fixtures copied from `conf/` into `/run/networkd-ci`, then dynamically edits/reloads/reconfigures to test live transitions and regressions.

### Risks and fragility points
- Host mutation is extensive (routes, rules, links, sysctls, timezone, system units); cleanup correctness is critical.
- Timing-sensitive waits and asynchronous kernel operations (L2TP deletion, udev/networkd pickup, DAD/state transitions) can cause flakes.
- Output-string assertions depend on kernel/iproute2 wording variants; code includes some compatibility regexes but still brittle.
- Module availability differences lead to expected-failure/skips; coverage varies by kernel/userspace feature set.
- Test order/isolation relies on `tear_down_common()`; missed cleanup can cascade failures.

### Study notes
- This chunk mostly defines infrastructure and a very large matrix of scenario tests; it is integration-heavy, not unit-level.
- Prioritize reading these anchors first:
  1. Lifecycle: `setUpModule`, `tearDownModule`, `setup_common`, `tear_down_common`
  2. Command wrappers and state restore/flush helpers
  3. `Utilities.wait_online` and `wait_operstate` (central synchronization logic)
- Chunk ends mid-`NetworkdStateFileTests.test_address_state`; remaining behaviors and later classes are likely in `00002/00002`.

### Chunk 2: `chunk-771b075be955-00002-of-00002`

## `systemd-networkd-tests.py` (chunk `00002/00002`) — Research Notes

### Purpose
This chunk is the bulk of the **integration/regression test suite** for `systemd-networkd` behavior across advanced networking scenarios: bonding, bridging, SR-IOV, LLDP, IPv6 RA/NDISC, DHCP server/client/relay, DHCP-PD/6rd, MTU/sysctl handling, and WWAN static config.

### Important Symbols / Configuration
- Test classes:
  - `NetworkdBondTests`, `NetworkdBridgeTests`, `NetworkdSRIOVTests`, `NetworkdLLDPTests`
  - `NetworkdRATests`, `NetworkdDHCPServerTests`, `NetworkdDHCPServerRelayAgentTests`
  - `NetworkdDHCPClientTests`, `NetworkdDHCPPDTests`, `NetworkdIPv6PrefixTests`
  - `NetworkdMTUTests`, `NetworkdSysctlTest`, `NetworkdWWANTests`
- Core pattern:
  - `setUp()` calls `setup_common()`, `tearDown()` calls `tear_down_common()`.
  - Tests stage unit files via `copy_network_unit(...)`, run daemons (`start_networkd()`, `start_dnsmasq()`, `start_isc_dhcpd()`, `start_radvd()`), then assert via `ip`, `bridge`, `networkctl`, `resolvectl`, logs, JSON.
- Regression anchors:
  - Many tests explicitly reference issue/PR IDs (`#37629`, `#31165`, `#32186`, `#33470`, `#34837`, etc.), so these are behavior locks.
- Runtime configuration entrypoint:
  - `argparse` wires runtime knobs: `--build-dir`, `--source-dir`, `--valgrind`, `--debug`, `--asan-options`, `--lsan-options`, `--ubsan-options`, `--with-coverage`, `--no-journal`.
  - Chooses binaries (`systemd-networkd`, `networkctl`, `resolvectl`, etc.) and test helpers (`test-ndisc-send`, `test-modem-manager-mock`), then calls `unittest.main(...)`.

### Dependencies
- Kernel features/modules and tools:
  - `bond`, `bridge`, `vrf`, `netdevsim`, namespaces, sysctl, nftables, SR-IOV, LLDP.
  - Userspace helpers: `iproute2`, `dnsmasq`, `radvd`, `dhcpd`, `udevadm`, `systemd-run`, `journalctl`.
- Heavy reliance on helper methods from `Utilities` and shared globals (`network_unit_dir`, `networkd_ci_temp_dir`, binary paths), which are defined outside this chunk.

### Integration Role
- Acts as the **high-coverage behavior gate** for networkd in CI:
  - Verifies correctness of dynamic reconfiguration (`networkctl_reload/reconfigure`), restart semantics, route/address persistence/removal, and protocol option interpretation.
  - Validates interoperability with kernel state transitions and external daemons.
  - Confirms D-Bus and CLI observability (`networkctl_json`, lease dumps, logs) in addition to raw kernel state.

### Risks / Fragility
- Timing/flakiness risk:
  - Many polling loops, `sleep()` calls, and lease-expiry waits (notably 120s).
  - Some tests explicitly acknowledge best-effort packet behavior (DHCP RELEASE).
- Environment sensitivity:
  - Kernel-version-dependent behavior and feature probes.
  - Optional-module/test-binary skips; behavior differs by distro/tool versions.
- Broad system side effects:
  - Creates namespaces, virtual links, sysctls, and transient services; cleanup correctness is critical.

### Study Notes
- Useful for understanding networkd policy precedence and edge behavior:
  - Static vs RA routes, route metric/preference mapping, carrier-loss handling, DHCP option toggles (`UseDNS`, `UseSIP`, `UseCaptivePortal`, `UseRoutes`, `UseGateway`), and prefix delegation/subnet-id allocation.
- The file encodes a lot of “expected behavior contracts” better than docs; issue-number comments are a good index for historical intent.
- The bottom `if __name__ == '__main__':` block is important for reproducing tests against custom build trees and sanitizer/valgrind runs.
