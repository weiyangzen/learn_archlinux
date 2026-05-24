# Research: sources/base-system/systemd/test/test-network/conf/25-address-ipv4acd-veth99.network.d/conflict-address.conf

Source group: `group-009150-ff2b9f2f0268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-network/conf/25-address-ipv4acd-veth99.network.d/conflict-address.conf`

**Purpose**  
Defines an extra `[Address]` stanza for a systemd-networkd test fixture. It assigns a static IPv4 address and explicitly enables IPv4 duplicate address detection behavior, likely to exercise conflict-handling paths in the `25-address-ipv4acd-veth99` test scenario.

**Important symbols / configuration**  
- `[Address]`: Networkd per-address section.
- `Address=192.168.100.10/24`: Static IPv4 address with `/24` prefix.
- `DuplicateAddressDetection=ipv4`: Requests IPv4 DAD/ACD handling for this address.

**Dependencies**  
- Parsed by `systemd-networkd` `.network` processing logic.
- Relies on kernel/network stack support for ARP-based IPv4 Address Conflict Detection.
- Depends on surrounding test assets in `test-network/conf/25-address-ipv4acd-veth99...` (base `.network` file and test harness), which are not shown here.

**Integration role**  
- Located in a `.network.d/` drop-in directory, so it augments/overrides base `.network` config for interface/test case `veth99`.
- Serves as targeted test input to validate behavior when a configured IPv4 address participates in duplicate/conflict checks.

**Risks / edge cases**  
- Test behavior can be timing-sensitive due to ACD probe/announce windows.
- If environment lacks a real conflict peer, “conflict” paths may not be exercised despite filename intent.
- Drop-in precedence can change outcomes if other `.network.d` fragments set conflicting `[Address]` entries.

**Study notes**  
- To fully understand expected assertions, pair this file with:
  1. The parent `.network` file for `25-address-ipv4acd-veth99`.
  2. The corresponding test script/unit that validates ACD results.
  3. Any additional drop-ins in the same directory that affect address/DAD policy.

