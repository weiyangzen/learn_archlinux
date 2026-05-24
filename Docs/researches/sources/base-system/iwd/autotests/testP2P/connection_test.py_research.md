# Research: sources/base-system/iwd/autotests/testP2P/connection_test.py

Source group: `group-003431-bbcad978ffda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testP2P/connection_test.py`

- Purpose: End-to-end P2P interoperability test between `iwd` and `wpa_supplicant`, covering four negotiation paths: initiator/responder and GO/client role outcomes.
- Important symbols/configuration: `Test.p2p_connect_test(preauthorize, go)` is the core flow; `wpas_go_intent` is role steering; checks peer identity/type metadata (`device_name`, `pri_dev_type`, `config_methods`); validates GO Negotiation request fields (`dev_passwd_id=4`, `go_intent=2` for non-preauth path); validates IP assignment and link connectivity.
- Dependencies: Python modules `iwd`, `wpas.Wpas`, `testutil`, `config.ctx`, `utils.Process`; external binaries `ip`, `dhcpd`, `dhclient`; temp files `/tmp/dhcp.lease`, `/tmp/dhcpd.conf`, `/tmp/dhclient-script`.
- Integration role: Primary orchestrator for the `testP2P` suite; drives discovery, authorization/acceptance, group formation, DHCP behavior, and teardown. Relies on companion config/scripts in this directory.
- Risks: Timing sensitivity (`wait_for_object_condition`, fixed sleeps) can cause flakiness; hardcoded behavioral assumptions (e.g., iwd-side `go_intent='2'`) may break with implementation changes; interface naming assumption (`p2p-<if>-0`) may vary; use of `/tmp` shared paths can conflict in parallel runs.
- Study notes: The GO/client branch has a specific workaround resetting `config_methods` due to wpa_supplicant behavior/hostap NOOP detection; tests validate both control-plane negotiation and data-plane L3 connectivity, not just association success.

## `sources/base-system/iwd/autotests/testP2P/dhclient-script`

- Purpose: Minimal DHCP client hook to apply/remove IPv4 address on lease state changes during P2P tests.
- Important symbols/configuration: Switch on `$reason`; on `BOUND|RENEW|REBIND|REBOOT` runs `/sbin/ip addr add ...`; on `EXPIRE|FAIL|RELEASE|STOP` runs `/sbin/ip -4 addr flush dev $interface`.
- Dependencies: ISC `dhclient` environment variables (`new_ip_address`, `old_ip_address`, `new_subnet_mask`, `new_broadcast_arg`, `interface`); `/sbin/ip`.
- Integration role: Passed via `dhclient -sf /tmp/dhclient-script` in GO=false/true branch logic to make IP assignment deterministic for assertions.
- Risks: Uses `ip addr add` without replacing existing address; repeated renew paths may fail or duplicate behavior depending on kernel/iproute2 state; no logging or error handling.
- Study notes: Script intentionally avoids distro network-stack complexity and keeps DHCP side effects local to test interface.

## `sources/base-system/iwd/autotests/testP2P/dhcpd.conf`

- Purpose: Tiny DHCP server config for the wpa_supplicant GO branch where test code launches `dhcpd`.
- Important symbols/configuration: Subnet `192.168.1.0/24`; only lease range endpoint shown as `192.168.1.30` (single-address pool semantics in this test context).
- Dependencies: `dhcpd` process invocation in `connection_test.py`; interface-specific serving controlled by command-line target interface.
- Integration role: Ensures predictable client lease (`192.168.1.30`) that test assertions check.
- Risks: Extremely narrow pool; fragile if more than one client appears; assumes no conflicting DHCP service on same segment.
- Study notes: Aligns with assertions: peer side expects connected interface IP `192.168.1.30` in non-`go` path.

## `sources/base-system/iwd/autotests/testP2P/hw.conf`

- Purpose: Testbed hardware/runtime mapping for autotest harness.
- Important symbols/configuration: `num_radios=2`; `WPA_SUPPLICANT` section maps `rad1` to `rad1-p2p.conf`.
- Dependencies: Harness parser for `hw.conf`; radio naming conventions (`rad1`).
- Integration role: Declares multi-radio environment needed for P2P interaction between iwd-controlled side and wpa_supplicant peer.
- Risks: Tight coupling to harness radio labels; mismatch with actual test lab topology will fail setup before logic execution.
- Study notes: Confirms this suite is not single-radio loopback; orchestration expects at least two radios.

## `sources/base-system/iwd/autotests/testP2P/main.conf`

- Purpose: iwd runtime config for this P2P test suite.
- Important symbols/configuration: `EnableNetworkConfiguration=true` enables iwd network config; `[P2P] DeviceType=desktop` intentionally non-default for peer-type validation; `[IPv4] APAddressPool=192.168.1.0/28` defines iwd AP/GO pool.
- Dependencies: iwd daemon config loading in test harness.
- Integration role: Supplies values directly asserted in test (peer dev type mapping and GO/client IP expectations like `192.168.1.1`/`192.168.1.2` on iwd-managed side).
- Risks: If default iwd behavior changes around AP pool allocation, hardcoded expected IPs may drift; device-type textual mapping assumptions may vary with parser/encoding changes.
- Study notes: This file is central to making metadata/IP assertions meaningful rather than relying on defaults.

## `sources/base-system/iwd/autotests/testP2P/rad1-p2p.conf`

- Purpose: `wpa_supplicant` P2P peer configuration for radio `rad1`.
- Important symbols/configuration: Control socket path `/tmp/rad1-p2p-wpas`; identity (`device_name=testdev2`, `device_type=7-0050F204-4`); WPS method `virtual_push_button`; fixed listen/oper classes/channels (81/11); `p2p_go_intent=10`.
- Dependencies: Loaded via `hw.conf` mapping and `Wpas(p2p=True)` wrapper behavior.
- Integration role: Defines the remote peer characteristics that iwd discovers and that tests assert (`display/monitor`, config methods, role negotiation behavior).
- Risks: Fixed channel/class can fail in environments where channel 11/regclass 81 is unavailable or restricted; temp control interface path can collide if tests run concurrently.
- Study notes: Combined with test-time override of GO intent (`wpas_go_intent`), this config provides baseline defaults while allowing branch-specific negotiation control.

