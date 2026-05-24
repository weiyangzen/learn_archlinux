# Research: sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-False.conf

Source group: `group-009153-d53c3bb6b2e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-False.conf`

- **Purpose**: Test override fragment that disables adding DHCP-learned routes specifically for DNS and NTP servers.
- **Important symbols/config**:  
  - `[DHCPv4]`
  - `RoutesToDNS=no`
  - `RoutesToNTP=no`
- **Dependencies**: Parsed by `systemd-networkd` `.network` config loader; meaningful only when DHCPv4 is enabled in the base `.network` file.
- **Integration role**: One variant in a matrix test directory (`...use-routes-use-gateway...`) to verify behavior when per-service route injection is turned off.
- **Risks/edge cases**: Could make DNS/NTP servers unreachable when they are off-link and no other route exists.
- **Study notes**: Filename encodes expected boolean state (`False`), useful for parameterized tests.

---

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-dns-and-ntp-routes-True.conf`

- **Purpose**: Test override fragment that enables adding routes to DHCP-provided DNS and NTP endpoints.
- **Important symbols/config**:  
  - `[DHCPv4]`
  - `RoutesToDNS=yes`
  - `RoutesToNTP=yes`
- **Dependencies**: Depends on DHCPv4 lease fields carrying DNS/NTP server addresses; consumed by `systemd-networkd`.
- **Integration role**: Positive counterpart to the `False` variant; validates route creation path in test permutations.
- **Risks/edge cases**: May install extra routes that influence path selection; interaction with `UseRoutes`/`UseGateway` likely covered by surrounding test matrix.
- **Study notes**: Helps isolate whether DNS/NTP route behavior is independently controllable from general DHCP route handling.

---

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-gateway-False.conf`

- **Purpose**: Disable acceptance/use of DHCP-provided default gateway in test scenarios.
- **Important symbols/config**:  
  - `[DHCPv4]`
  - `UseGateway=no`
- **Dependencies**: Relevant when DHCP server advertises a router option; processed by `systemd-networkd`.
- **Integration role**: One axis in gateway/route behavior testing, allowing verification that default route is not installed from DHCP gateway data.
- **Risks/edge cases**: Host may lose default outbound connectivity unless static/default routes exist elsewhere.
- **Study notes**: Useful for validating policy where route learning is allowed but gateway installation is intentionally suppressed.

---

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-gateway-True.conf`

- **Purpose**: Enable use of DHCP-provided gateway.
- **Important symbols/config**:  
  - `[DHCPv4]`
  - `UseGateway=yes`
- **Dependencies**: Requires DHCPv4 router option from server; interpreted by `systemd-networkd`.
- **Integration role**: Baseline/enabled case for default-route installation behavior in tests.
- **Risks/edge cases**: Could override expected traffic egress if multiple uplinks exist and metrics/policy routing are not constrained.
- **Study notes**: Pairs with `use-gateway-False.conf` to assert explicit boolean control.

---

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-routes-False.conf`

- **Purpose**: Disable installation of DHCP-learned classless/static routes.
- **Important symbols/config**:  
  - `[DHCPv4]`
  - `UseRoutes=no`
- **Dependencies**: Applies when DHCP lease includes route options; handled by `systemd-networkd`.
- **Integration role**: Negative route-learning variant in the test matrix.
- **Risks/edge cases**: Reachability to non-local networks may fail without alternate route provisioning.
- **Study notes**: Important control when distinguishing default gateway handling from broader route option handling.

---

### `sources/base-system/systemd/test/test-network/conf/25-dhcp-client-ipv4-use-routes-use-gateway.network.d/use-routes-True.conf`

- **Purpose**: Enable installation of DHCP-learned routes.
- **Important symbols/config**:  
  - `[DHCPv4]`
  - `UseRoutes=yes`
- **Dependencies**: Depends on DHCP route options in lease data; consumed by `systemd-networkd`.
- **Integration role**: Enabled counterpart for route-learning behavior verification.
- **Risks/edge cases**: Additional DHCP routes can alter path selection and potentially conflict with static/admin-defined routes.
- **Study notes**: Combined with `UseGateway` and `RoutesToDNS/NTP` toggles, this file likely participates in combinational regression tests for DHCPv4 route policy.

