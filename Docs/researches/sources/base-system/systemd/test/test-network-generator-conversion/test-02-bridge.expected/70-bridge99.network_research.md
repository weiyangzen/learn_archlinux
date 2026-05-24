# Research: sources/base-system/systemd/test/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.network

Source group: `group-009139-d5892df5523d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.netdev`

- **Purpose**: Golden expected output for bridge device creation in `systemd-network-generator` conversion test `test-02-bridge`.
- **Important symbols/config**:
  - `[NetDev]`
  - `Kind=bridge` (virtual L2 bridge type)
  - `Name=bridge99` (stable interface name for later `.network` match/attach)
- **Dependencies**:
  - Consumed by `systemd-networkd` netdev parser.
  - Coupled to matching `70-bridge99.network` and member interfaces that reference `Bridge=bridge99`.
- **Integration role**: Defines the bridge object itself; without this file, slave interfaces can reference a non-existent bridge.
- **Risks/fragility**:
  - Name coupling (`bridge99`) is strict across files.
  - Any format/order change in generator output can fail conversion tests even if runtime behavior is equivalent.
- **Study notes**: This file is minimal by design; all behavioral policy (DHCP/MTU/MAC) is intentionally placed in `.network` files.

---

### FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-02-bridge.expected/70-bridge99.network`

- **Purpose**: Expected bridge interface runtime config for `bridge99`.
- **Important symbols/config**:
  - `[Match] Name=bridge99`
  - `[Link] MACAddress=00:11:22:33:44:55`, `MTUBytes=1530`
  - `[Network] DHCP=ipv4`
  - Empty `[DHCP]` section present (generator emits section scaffold)
- **Dependencies**:
  - Depends on `70-bridge99.netdev` for actual device creation.
  - DHCP behavior depends on networkd DHCP client integration.
- **Integration role**: Applies L2/L3 policy to the bridge master interface (not to physical member NICs).
- **Risks/fragility**:
  - Static MAC/MTU may conflict with environment defaults.
  - Empty sections can be semantically harmless but test-sensitive.
- **Study notes**: Confirms separation of concerns: bridge gets DHCP; member NICs are set to no DHCP and enslaved.

---

### FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-02-bridge.expected/70-eth0.network`

- **Purpose**: Expected config for first bridge member NIC (`eth0`) after conversion.
- **Important symbols/config**:
  - `[Match] Name=eth0`
  - `[Network] DHCP=no`, `LinkLocalAddressing=no`, `IPv6AcceptRA=no`
  - `DNS=10.10.10.10` and `DNS=10.10.10.11`
  - `Bridge=bridge99`
  - `[DHCP] Hostname=hogehoge` (retained stanza despite `DHCP=no`)
  - Static `[Address] 192.168.0.10/24`, `[Route] Gateway=192.168.0.1`
- **Dependencies**:
  - Requires bridge device `bridge99` to exist.
  - Parsed by networkd `.network` parser; DNS/route/address handling by network stack.
- **Integration role**: Enslaves `eth0` into bridge and sets deterministic static IPv4 + DNS behavior.
- **Risks/fragility**:
  - Coexistence of `DHCP=no` with `[DHCP]` keys may be confusing to readers/tooling.
  - Static gateway duplicated across members can create policy ambiguity depending on runtime merge behavior.
- **Study notes**: Useful example of generator preserving source fields even when some become effectively inactive.

---

### FILE: `sources/base-system/systemd/test/test-network-generator-conversion/test-02-bridge.expected/70-eth1.network`

- **Purpose**: Expected config for second bridge member NIC (`eth1`), parallel to `eth0`.
- **Important symbols/config**:
  - `[Match] Name=eth1`
  - Same network policy as `eth0`: `DHCP=no`, no link-local, no IPv6 RA, dual DNS, `Bridge=bridge99`
  - `[DHCP] Hostname=hogehoge`
  - Static `[Address] 192.168.0.11/24`, `[Route] Gateway=192.168.0.1`
- **Dependencies**:
  - Same as `eth0`: bridge existence and networkd config ingestion.
- **Integration role**: Adds second physical interface to bridge with per-interface static address differentiation.
- **Risks/fragility**:
  - Per-member L3 config in bridged setups can be easy to misinterpret operationally.
  - Repeated gateway on multiple interfaces may be environment-sensitive.
- **Study notes**: Pair with `70-eth0.network` to validate conversion consistency across multiple bridge members with only address variance.

