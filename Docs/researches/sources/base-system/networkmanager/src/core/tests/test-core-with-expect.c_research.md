# Research: sources/base-system/networkmanager/src/core/tests/test-core-with-expect.c

Source group: `group-003994-15ebe93d051e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/tests/meson.build`
- **Purpose:** Defines the core test targets and how they are executed under Meson.
- **Important symbols/config:** `test_units` list (`test-core`, `test-dcb`, `test-netns`, `test-l3cfg`, etc.), shared `test_script`, `test_args`, `default_test_timeout`.
- **Dependencies:** Most tests link via `libNetworkManagerTest_dep`; `test-systemd` is special and explicitly links `libnm_systemd_*`, `glib_dep`, and utility libs (`libnm_glib_aux`, `libc_siphash`, etc.).
- **Integration role:** Build-system entrypoint that turns source files into runnable unit tests and wires them into `meson test`.
- **Risks:** Wrapper-script assumptions (`test_script`/env), dependency drift for `test-systemd`, timeout tuning mismatch across slow CI hosts.
- **Study notes:** `test-systemd` is intentionally separated from the generic loop because it has a distinct link/include surface.

### `sources/base-system/networkmanager/src/core/tests/test-core-with-expect.c`
- **Purpose:** Validates utility behavior plus expected logging side effects (especially process-kill flows).
- **Important symbols/config:**  
  `test_nm_utils_monotonic_timestamp_as_boottime`, `test_nm_utils_kill_child*`, `test_nm_utils_array_remove_at_indexes`, `test_nm_ethernet_address_is_valid`, `test_nmp_utils_new_vlan_name`; uses `NMTST_EXPECT_NM_DEBUG/ERROR`.
- **Dependencies:** GLib test framework and main loop, POSIX process APIs (`fork`, `waitpid`, signals), NetworkManager utility APIs.
- **Integration role:** Regression coverage for tricky runtime semantics where correctness includes both return values and emitted log messages.
- **Risks:** Timing/race sensitivity (explicitly noted around `waitpid`), process-group cleanup complexity, dependency on `bash` for spawned command behavior.
- **Study notes:** The sync/async kill test matrix is the core value: valid signal, invalid signal, already-dead child, timeout escalation to `SIGKILL`.

### `sources/base-system/networkmanager/src/core/tests/test-core.c`
- **Purpose:** Large umbrella test suite for core utility logic, matching policies, parsing/matching DSLs, and networking helpers.
- **Important symbols/config:**  
  Key areas include IPv6 prefix ops (`nm_ip6_addr_clear_host_address`, `nm_ip6_addr_same_prefix`), connection matching (`nm_utils_match_connection`), wildcard/match-spec parsing (`nm_wildcard_match_check`, `nm_match_spec_*`), stable ID parsing/completion, reverse DNS generation, DHCP client-id derivation, kernel cmdline matching, nft mlag script generation, checksum helpers.
- **Dependencies:** Broad core stack (`NetworkManagerUtils`, core internals, DNS manager, connectivity, firewall utils), GLib objects/containers, libc networking.
- **Integration role:** Behavioral contract tests for many pure and semi-pure helpers used across daemon/device/config paths.
- **Risks:**  
  Host-dependent behavior (`/etc/machine-id` test), libc variance (`fnmatch` behavior branch), random-input tests can complicate reproducibility if not seeded consistently.
- **Study notes:** This file captures many “policy decisions” (what counts as equivalent connections, match precedence, version spec semantics), not just low-level correctness.

### `sources/base-system/networkmanager/src/core/tests/test-dcb.c`
- **Purpose:** Verifies DCB/FCoE setup/cleanup command construction and sequencing.
- **Important symbols/config:** `DcbExpected`, `test_dcb_func` callback comparator, `DCB_FLAGS_ALL`, tests for app priorities/flags (`fcoe`, `iscsi`, `fip`), PFC and priority-group encoding.
- **Dependencies:** `nm-dcb` internals plus GLib test machinery; no real command execution (string-level validation).
- **Integration role:** Guards command-line contract between NM DCB configuration logic and external tools (`dcbtool`, `fcoeadm`).
- **Risks:** Brittle to intentional command format/order changes; tests lock exact string forms.
- **Study notes:** Good reference for expected serialized forms like `appcfg`, `pfcup`, `pgid`, `strict`, `up2tc`.

### `sources/base-system/networkmanager/src/core/tests/test-l3cfg.c`
- **Purpose:** Integration-heavy tests for L3 config commit notifications, IPv4LL, and IPv6LL behavior on virtual links.
- **Important symbols/config:**  
  `TestFixture1` (veth/netns setup), `TestL3cfgNotifyType`, `_test_l3cfg_signal_notify`, `test_l3_ipv4ll`, `test_l3_ipv6ll`; uses ACD timeout/defend-mode variants.
- **Dependencies:** NM platform/netns/l3cfg/l3ipv4ll/l3ipv6ll, linux platform test harness (`platform/tests/test-common.h`), GLib main-loop signaling.
- **Integration role:** Validates asynchronous state-machine behavior and platform object synchronization for address lifecycle.
- **Risks:** High flake potential from timing, randomness, and kernel/network interactions; `test_l3cfg` currently hard-skipped due known bug (`rhbz#2165141`).
- **Study notes:** Distinguish three layers: fixture setup/teardown, notify assertions, and long-poll event progression.

### `sources/base-system/networkmanager/src/core/tests/test-netns.c`
- **Purpose:** Tests namespace-local IP reservation pools and exhaustion behavior.
- **Important symbols/config:** `nm_netns_ip_reservation_get/release`, reservation types `SHARED4` and `CLAT`.
- **Dependencies:** `NMPlatform`, `NMNetns`, GLib test/assert helpers.
- **Integration role:** Ensures deterministic allocation order, reuse semantics, and error-path logging when pools are exhausted.
- **Risks:** Assumes fixed allocation sequences (`10.42.x.1`, `192.0.0.{5..}`); policy changes would require expected updates.
- **Study notes:** `SHARED4` allows reuse of last slot with refcount growth; `CLAT` exhaustion returns `NULL` (no reuse).

### `sources/base-system/networkmanager/src/core/tests/test-secret-agent.py`
- **Purpose:** Minimal D-Bus secret agent test utility that can register with NM and answer `GetSecrets`.
- **Important symbols/config:** `IFACE_SECRET_AGENT`, `IFACE_AGENT_MANAGER`, `NotAuthorizedException`, `Agent.GetSecrets`, `register/unregister`.
- **Dependencies:** Python `dbus`, `dbus.mainloop.glib`, GI/GLib; requires system bus and running NetworkManager.
- **Integration role:** Manual/integration harness for agent-manager interaction and authorization behavior.
- **Risks:** Hardcoded dummy secret, root-only sender check (`uid == 0`), not suitable as production agent logic.
- **Study notes:** Designed as a runnable helper script, not a Meson unit test target in this snippet.

### `sources/base-system/networkmanager/src/core/tests/test-systemd.c`
- **Purpose:** Verifies NM’s systemd event-loop integration wrapper around `sd_event`.
- **Important symbols/config:** `TestSdEventData`, `_test_sd_event_timeout_cb`, `nm_sd_event_attach_default`, `sd_event_add_time`.
- **Dependencies:** `libnm-systemd-core`, `libnm-systemd-shared`, GLib main loop.
- **Integration role:** Confirms that attached default `sd_event` context dispatches timeout callbacks and cleans up safely across repeated runs.
- **Risks:** Event-loop lifecycle bugs would surface as hangs/leaks; this test checks basic happy-path teardown but not stress/error branches.
- **Study notes:** Random extra `sd_event_default()` creations probe coexistence with multiple event contexts.

### `sources/base-system/networkmanager/src/core/tests/test-utils.c`
- **Purpose:** Tests utility helpers for stable IPv6 privacy addresses, stable MAC generation, hostname shortening, and rate-limiting.
- **Important symbols/config:**  
  `nm_utils_ipv6_addr_set_stable_privacy_with_host_id`,  
  `nm_utils_hw_addr_gen_stable_eth_impl`,  
  `nm_utils_shorten_hostname`,  
  `nm_rate_limit_check`.
- **Dependencies:** Core utils and GLib timer/main-loop primitives.
- **Integration role:** Protects deterministic output contracts for identity/address derivation logic used in device/profile behavior.
- **Risks:** Timer-based assertions in rate-limit test can be sensitive on overloaded environments; expected cryptographic outputs are intentionally strict.
- **Study notes:** MAC-generation tests cover mask semantics, including multi-mask forms and locally-administered bit behavior.

### `sources/base-system/networkmanager/src/core/tests/test-wired-defname.c`
- **Purpose:** Validates default wired connection name generation with and without ID collisions.
- **Important symbols/config:** `_get_default_wired_name`, `nm_device_ethernet_utils_get_default_wired_name`, conflict scenarios for `"Wired connection N"`.
- **Dependencies:** NM connection/setting objects and Ethernet utils.
- **Integration role:** Ensures user-visible auto-generated profile names remain stable and collision-free.
- **Risks:** Low technical risk; behavior is policy-sensitive (string format changes would break expectations).
- **Study notes:** Coverage includes no existing connections, unrelated names, single conflict, and multiple sequential conflicts.

