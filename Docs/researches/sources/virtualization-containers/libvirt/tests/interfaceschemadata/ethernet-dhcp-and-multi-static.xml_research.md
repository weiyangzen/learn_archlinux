# Research: sources/virtualization-containers/libvirt/tests/interfaceschemadata/ethernet-dhcp-and-multi-static.xml

Source group: `group-029725-5f647870db4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `bond-arp.xml`
- **Purpose:** Bonded interface fixture (`bond0`) testing ARP-based link monitoring in active-backup mode.
- **Important symbols/config:** `<bond mode='active-backup'>`, `<arpmon interval='100' target='192.168.50.1' validate='active'/>`, IPv4 static IP + gateway, slave NICs `eth1`/`eth0`.
- **Dependencies/integration role:** Depends on bond-capable host networking and libvirt interface XML parser/validator handling `arpmon`.
- **Risks/study notes:** ARP monitoring behavior is environment-sensitive (gateway reachability, ARP replies). `start mode='none'` avoids auto-bringup side effects in tests.

### `bond.xml`
- **Purpose:** Bonded interface fixture using MII monitoring instead of ARP monitoring.
- **Important symbols/config:** `<miimon freq='100' updelay='10' carrier='ioctl'/>`, `<link speed='1000' state='up'/>`, active-backup bond with two slaves.
- **Dependencies/integration role:** Exercises schema support for `miimon` parameters and top-level link settings on a bond interface.
- **Risks/study notes:** Carrier detection mode (`ioctl`) can differ by driver/kernel capability; link speed declarations may be declarative vs enforced depending on backend.

### `bridge-bond.xml`
- **Purpose:** Nested topology fixture: bridge `br0` containing a bonded interface.
- **Important symbols/config:** `<interface type='bridge'>` with `<bridge stp='off'>`; child `<interface type='bond' name='bond0'>` including `miimon` and `eth1`/`eth0`.
- **Dependencies/integration role:** Tests recursive interface composition (bridge -> bond -> ethernet children).
- **Risks/study notes:** Multi-level nesting can expose parser ordering/validation edge cases and backend bring-up sequencing issues.

### `bridge-empty.xml`
- **Purpose:** Minimal/edge-case bridge fixture with no member interfaces.
- **Important symbols/config:** Bridge with `start`, `mtu`, `stp='off'`, but empty `<bridge>` body.
- **Dependencies/integration role:** Validates schema acceptance/rejection behavior for empty bridge membership.
- **Risks/study notes:** Runtime usability is questionable; key value is parser/schema boundary testing.

### `bridge-no-address.xml`
- **Purpose:** Bridge fixture with member NICs but no protocol/IP block on bridge.
- **Important symbols/config:** `br0`, `mtu 1500`, `stp off`, child ethernet `eth0` (link+MAC) and `eth1`.
- **Dependencies/integration role:** Tests L2-only bridge representation and child interface metadata parsing.
- **Risks/study notes:** No L3 config means connectivity expectations must rely on external config; good for separation-of-concerns tests.

### `bridge-vlan.xml`
- **Purpose:** Bridge fixture with VLAN subinterface as member.
- **Important symbols/config:** Bridge has IPv4 DHCP; child `type='vlan' name='eth0.42'` with `<vlan tag='42'><interface name='eth0'/>`.
- **Dependencies/integration role:** Exercises bridge+VLAN nesting and VLAN parent reference serialization/parsing.
- **Risks/study notes:** Correct lower-layer dependency ordering (base NIC before VLAN before bridge attach) is critical in real deployment.

### `bridge.xml`
- **Purpose:** Rich bridge fixture with DHCP, MTU, delay, and detailed member NIC attributes.
- **Important symbols/config:** `<bridge stp='off' delay='0.01'>`, child `eth0` with `link speed='10'` + MAC, plus `eth1`.
- **Dependencies/integration role:** Baseline comprehensive bridge test case for schema and formatter coverage.
- **Risks/study notes:** Very small bridge delay (`0.01`) can reveal float/precision handling in XML consumers.

### `bridge42.xml`
- **Purpose:** Simple bridge variant using non-default naming (`br42`, `eth42`).
- **Important symbols/config:** Bridge with one ethernet child, no protocol block.
- **Dependencies/integration role:** Likely sanity fixture for naming/path handling without extra features.
- **Risks/study notes:** Useful to detect accidental assumptions about canonical names like `br0`/`eth0`.

### `ethernet-dhcp-and-multi-static.xml`
- **Purpose:** Mixed-mode IPv4 fixture combining DHCP and multiple static addresses/routes.
- **Important symbols/config:** `<dhcp peerdns='yes'/>` plus two `<ip>` entries and a route.
- **Dependencies/integration role:** Tests whether parser accepts simultaneous DHCP + static declarations and multiple addresses.
- **Risks/study notes:** Semantics may be backend-specific or ambiguous; important for conflict-resolution logic in higher layers.

### `ethernet-dhcp.xml`
- **Purpose:** DHCP-only ethernet fixture with explicit operational attributes.
- **Important symbols/config:** `start mode='none'`, `mtu 1492`, `dhcp peerdns='no'`, `link state='down'`, fixed MAC.
- **Dependencies/integration role:** Covers DHCP flags and independent link/MAC/MTU properties on a plain NIC.
- **Risks/study notes:** `state='down'` plus DHCP can intentionally model inactive config; good negative/idle-state test input.

### `ethernet-static-no-prefix.xml`
- **Purpose:** Static IPv4 fixture missing CIDR prefix on IP entry.
- **Important symbols/config:** `<ip address='192.168.0.5'/>` with gateway route.
- **Dependencies/integration role:** Edge-case validation for required/optional `prefix` handling in schema.
- **Risks/study notes:** Expected behavior (default mask, reject, or infer) is implementation-defined; high-value compatibility test.

### `ethernet-static.xml`
- **Purpose:** Canonical static IPv4 ethernet fixture.
- **Important symbols/config:** Single static IP with `prefix='24'` and default gateway route.
- **Dependencies/integration role:** Baseline positive case for static IPv4 parsing.
- **Risks/study notes:** Useful control sample when comparing failure cases like missing prefix.

### `ipv6-autoconf-dhcp.xml`
- **Purpose:** IPv6 fixture enabling both SLAAC and DHCPv6.
- **Important symbols/config:** `<protocol family='ipv6'><autoconf/><dhcp/></protocol>`.
- **Dependencies/integration role:** Tests dual-mechanism IPv6 config representation.
- **Risks/study notes:** Real behavior depends on network RA flags and DHCPv6 mode; parser should preserve both without policy assumptions.

### `ipv6-autoconf.xml`
- **Purpose:** IPv6 SLAAC-only fixture.
- **Important symbols/config:** IPv6 protocol block with only `<autoconf/>`.
- **Dependencies/integration role:** Minimal positive case for autoconfiguration parsing.
- **Risks/study notes:** No static address/route; runtime result depends entirely on Router Advertisements.

### `ipv6-dhcp.xml`
- **Purpose:** DHCPv6-only fixture.
- **Important symbols/config:** IPv6 protocol block with `<dhcp/>`.
- **Dependencies/integration role:** Validates explicit DHCPv6 config path independent of SLAAC/static.
- **Risks/study notes:** DHCPv6 availability varies by environment; this is mainly a schema/translation test fixture.

### `ipv6-local.xml`
- **Purpose:** IPv6 protocol block present but empty.
- **Important symbols/config:** `<protocol family='ipv6'>` with no child elements.
- **Dependencies/integration role:** Edge case for implicit link-local/unspecified IPv6 behavior in parser.
- **Risks/study notes:** Ambiguous semantics; valuable for testing defaults and no-op handling.

### `ipv6-static-multi.xml`
- **Purpose:** Multiple static IPv6 address fixture.
- **Important symbols/config:** Three `<ip ... prefix='128'/>` entries, no route.
- **Dependencies/integration role:** Tests repeated IPv6 address parsing and storage.
- **Risks/study notes:** `/128` host routes only; lack of gateway is intentional for multi-address syntax coverage.

### `ipv6-static.xml`
- **Purpose:** Static IPv6 single-address + gateway fixture.
- **Important symbols/config:** One IPv6 address (`prefix='128'`) and `<route gateway='...'>`.
- **Dependencies/integration role:** Baseline static IPv6 with routing configuration.
- **Risks/study notes:** Gateway reachability with `/128` local address is topology-dependent; fixture is primarily structural.

### `vlan.xml`
- **Purpose:** Standalone VLAN interface fixture (`eth0.42`) with DHCP.
- **Important symbols/config:** `<interface type='vlan' name='eth0.42'>`, `tag='42'`, parent `<interface name='eth0'/>`, `link state='lowerlayerdown'`.
- **Dependencies/integration role:** Tests VLAN interface schema, naming, parent binding, and lower-layer state propagation.
- **Risks/study notes:** `lowerlayerdown` reflects dependency on parent NIC state; good for testing operational-state reporting paths.

