# Research: sources/base-system/iwd/autotests/testNetconfig/connection_test.py

Source group: `group-003426-6e5751ed0d95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/iwd/autotests/testNetconfig/ap-main.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/ap-main.conf)
- Purpose: Hostapd AP profile for the `ap-main` test network used by static/conflict scenarios.
- Key config: `hw_mode=g`, `channel=1`, `ssid=ap-main`, `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=secret123`.
- Dependencies/integration: Loaded via `HostapdCLI('ap-main.conf')` in `static_test.py`; mapped to `rad2` in `hw.conf`.
- Risks/study notes: Uses legacy WPA1+TKIP (intentional for test compatibility, not secure for production); channel fixed to 1 can conflict in non-isolated environments.

### [sources/base-system/iwd/autotests/testNetconfig/ap-ns1.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/ap-ns1.conf)
- Purpose: Hostapd AP profile for namespace-based netconfig tests (`connection`, `slaac`, `stateless`, `timeout` flows).
- Key config: Same as `ap-main.conf` except `ssid=ap-ns1`.
- Dependencies/integration: Used by `HostapdCLI('ap-ns1.conf')`; mapped to `rad3` and namespace `ns1` in `hw.conf`.
- Risks/study notes: Same legacy crypto caveat; duplicated config with `ap-main.conf` suggests potential consolidation opportunity.

### [sources/base-system/iwd/autotests/testNetconfig/auto.psk](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/auto.psk)
- Purpose: PSK network profile for manual-connect tests with DHCP/SLAAC/stateless behavior validation.
- Key config: `[IPv4] SendHostname=true`; `[Settings] AutoConnect=false`.
- Dependencies/integration: Copied to storage as `ap-ns1.psk` before connecting; hostname emission is verified in DHCP lease assertions.
- Risks/study notes: `AutoConnect=false` is important to keep test sequencing deterministic.

### [sources/base-system/iwd/autotests/testNetconfig/autoconnect.psk](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/autoconnect.psk)
- Purpose: Profile for timeout/autoconnect behavior testing.
- Key config: Only `[IPv4] SendHostname=true`; no explicit `AutoConnect` override.
- Dependencies/integration: Used in `timeout_test.py` as `ap-ns1.psk` to exercise autoconnect fallback cycle.
- Risks/study notes: Relies on default autoconnect semantics from IWD profile handling.

### [sources/base-system/iwd/autotests/testNetconfig/connection_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/connection_test.py)
- Purpose: End-to-end stateful netconfig test (IPv4 DHCP + DHCPv6 + RA routes + DNS handoff + lease renewal/retry timing).
- Important symbols: `Test.test_connection_success`, `setUpClass`, `tearDownClass`, `parse_lease_file`, helpers `check_addr`, `get_ll_addrs6`.
- Dependencies: `iwd`/`IWD`/`PSKAgent`, `HostapdCLI`, `testutil`, `ctx`, system daemons (`dhcpd`, `radvd`), and a stub `resolvconf` binary.
- Integration role: Validates IWD network configuration outputs against route tables, address assignment, resolvconf writes, and DHCP lease timestamps under failure/retry conditions.
- Risks/study notes: Timing-sensitive sleeps/waits may be flaky; test mutates host state (`hostname`, routes, temp files); route/RA preference comments should be cross-checked with expected route entries.

### [sources/base-system/iwd/autotests/testNetconfig/dhcpd-v6.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/dhcpd-v6.conf)
- Purpose: DHCPv6 server config for IPv6 stateful/stateless test inputs.
- Key config: `subnet6 3ffe:501:ffff:100::/72`, DNS server `3ffe:501:ffff:100::2`, two `range6` pools.
- Dependencies/integration: Consumed by `dhcpd -6` in `connection_test.py` and `stateless_test.py`.
- Risks/study notes: Uses documentation-like prefix values (`3ffe::`); pool overlap with expected client checks should be reviewed when altering tests.

### [sources/base-system/iwd/autotests/testNetconfig/dhcpd.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/dhcpd.conf)
- Purpose: IPv4 DHCP config tuned for short renewal cycles to make retry logic testable quickly.
- Key config: Lease lifetime `120s`, `option dhcp-renewal-time 15`, `dhcp-cache-threshold 1`, subnet `192.168.0.0/17`, DNS `192.168.1.2`, range blocks including `.10`.
- Dependencies/integration: Used by all tests starting `dhcpd`; `connection_test.py` asserts renew timing around this T1.
- Risks/study notes: Global router option is overridden in subnet block; behavior depends on ISC dhcpd-specific options and may not port directly.

### [sources/base-system/iwd/autotests/testNetconfig/hw.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/hw.conf)
- Purpose: Testbed topology declaration for radios/AP mappings and namespace placement.
- Key config: `num_radios=4`, `start_iwd=0`, hostapd assignments `rad2=ap-main.conf`, `rad3=ap-ns1.conf`, namespaces `ns0=rad0`, `ns1=rad3`.
- Dependencies/integration: Consumed by autotest harness to provision interfaces before Python tests run.
- Risks/study notes: Namespace/radio mapping is foundational; mismatches here produce cascading failures in all netconfig tests.

### [sources/base-system/iwd/autotests/testNetconfig/main.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/main.conf)
- Purpose: IWD runtime config enabling netconfig behavior under test.
- Key config: `EnableNetworkConfiguration=true`, `EnableIPv6=true`, `NameResolvingService=resolvconf`.
- Dependencies/integration: Drives IWD to perform address/route/DNS configuration and invoke `resolvconf`.
- Risks/study notes: DNS verification depends on `PATH` injection of test `resolvconf` script.

### [sources/base-system/iwd/autotests/testNetconfig/resolvconf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/resolvconf)
- Purpose: Stub resolver helper that logs invocations/payload for assertions.
- Key behavior: Appends command args and stdin (only for `-a`) to `/tmp/resolvconf.log`.
- Dependencies/integration: Copied into `/tmp/test-bin` and prepended to `PATH` in test setup methods.
- Risks/study notes: Minimal shell script, no validation; log file is a shared side effect across tests if cleanup fails.

### [sources/base-system/iwd/autotests/testNetconfig/slaac_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/slaac_test.py)
- Purpose: SLAAC-focused IPv6 test with RA-provided prefixes, RDNSS, and DNSSL, plus IPv4 DHCP reachability.
- Important symbols: `Test.test_connection_success`, class setup creating `radvd.conf` with `AdvManagedFlag off`, dual autonomous prefixes, `RDNSS`, `DNSSL`.
- Dependencies: Same core test stack (`iwd`, `HostapdCLI`, `testutil`, `ctx`) plus `dhcpd` (IPv4 only) and `radvd`.
- Integration role: Verifies route table and resolver domain/name-server updates in SLAAC mode.
- Risks/study notes: The loop mutates `expected_rclog` while iterating it, which can skip checks; timing around rapid RA (`MinDelayBetweenRAs 0.05`) may be environment-sensitive.

### [sources/base-system/iwd/autotests/testNetconfig/stateless_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/stateless_test.py)
- Purpose: Stateless DHCPv6/RA mixed-mode test (`AdvManagedFlag off`, `AdvOtherConfigFlag on`) with IPv4 DHCP.
- Important symbols: `Test.test_connection_success`, setup RA with two SLAAC prefixes and DNSSL, plus DHCPv6 server process.
- Dependencies: `iwd`, hostapd namespace AP, IPv4+IPv6 dhcpd, radvd, test `resolvconf`.
- Integration role: Ensures IWD composes routing and DNS/domain config correctly when addressing comes from SLAAC and “other config” from DHCPv6/RA.
- Risks/study notes: Expects exact tail lines from resolver log, so ordering changes in implementation can break test without functional regression.

### [sources/base-system/iwd/autotests/testNetconfig/static.psk](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/static.psk)
- Purpose: Static IPv4/IPv6 network profile used to test route setup and address-conflict detection.
- Key config: IPv4 static `192.168.1.10/25`, gateway `192.168.1.3`, DNS `192.168.1.4`; IPv6 static `3ffe:501:ffff:200::10/80`, gateway/DNS in same /80; `AutoConnect=false`.
- Dependencies/integration: Copied as `ap-main.psk` into per-instance storage dirs in `static_test.py`.
- Risks/study notes: Intentionally conflicts with DHCP candidate address to trigger ACD behavior.

### [sources/base-system/iwd/autotests/testNetconfig/static_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/static_test.py)
- Purpose: Validates static addressing, route/DNS programming, and IPv4 conflict handling across multiple IWD instances/namespaces.
- Important symbols: `test_connection_success`, multiple `IWD(...iwd_storage_dir=...)` instances, namespace `ns0`, explicit `gc.collect()` before re-instantiating IWD, conflict scenario using `icmp_echo_ignore_all`.
- Dependencies: `iwd`/`PSKAgent`, `HostapdCLI`, `testutil`, namespace tooling via `ctx`, local `dhcpd`, stub `resolvconf`.
- Integration role: Exercises advanced lifecycle and conflict paths not covered by basic connect tests, including post-connect conflict impact on existing client.
- Risks/study notes: Changes global `/proc/sys/net/ipv4/icmp_echo_ignore_all` but does not restore it; relies on destructor timing and GC, indicating fragile process-lifecycle coupling.

### [sources/base-system/iwd/autotests/testNetconfig/timeout_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testNetconfig/timeout_test.py)
- Purpose: Tests netconfig timeout/error-path behavior and autoconnect state-machine transitions.
- Important symbols: `connect_failure` callback, async `connect(wait=False, timeout=1000, error_handler=...)`, event waits for `"netconfig-failed"`, `"disconnected"`, `"autoconnect_full"`.
- Dependencies: `IWD`, `PSKAgent`, `NetworkType`, and test `resolvconf` path setup; no AP/daemon setup here, so it depends on harness-provided environment.
- Integration role: Validates user-visible failure signaling and subsequent automatic scanning/reconnect attempts.
- Risks/study notes: Event-count expectations are strict (`netconfig-failed` twice) and may be brittle if internal retry policy changes.

