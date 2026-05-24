# Research: sources/base-system/systemd/test/test-network/conf/21-vlan.netdev.d/override.conf

Source group: `group-009148-cb071767b360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-network/conf/21-vlan.netdev.d/override.conf`

**Purpose**
- Drop-in override config for a `.netdev` test fixture in systemd’s network test suite, focused on VLAN behavior.
- Sets non-default `NetDev` and `VLAN` parameters to validate parsing/handling of advanced VLAN options.

**Important symbols / configuration**
- `[NetDev]`
  - `MTUBytes=2000`: overrides MTU for the virtual netdev.
- `[VLAN]`
  - `Id=99`: VLAN ID under test.
  - `GVRP=yes`, `MVRP=yes`: enables VLAN registration protocols.
  - `LooseBinding=yes`: looser carrier/binding behavior between VLAN and underlying link.
  - `ReorderHeader=yes`: VLAN header reordering behavior enabled.
  - `EgressQOSMaps=0-1 1-3 10-3 6-6 7-7`: maps internal priorities to VLAN PCP on transmit.
  - `IngressQOSMaps=15-13 20-100`: maps received VLAN priorities to internal priorities.

**Dependencies**
- systemd-networkd `.netdev` parser and VLAN netdev implementation.
- Linux kernel VLAN support (for runtime behavior beyond parse-level validation).
- Parent/base `.netdev` config in `21-vlan.netdev` test setup (this is only an override fragment).

**Integration role**
- Likely loaded as `*.netdev.d/override.conf` to override/extend baseline VLAN test config.
- Exercises combined option handling in test coverage (MTU + protocol flags + QoS maps), not just minimal VLAN creation.

**Risks / edge cases**
- QoS map values (especially large values like `20-100`) may be accepted syntactically but could be constrained or interpreted differently by kernel/userland paths.
- Behavior of `GVRP/MVRP` may depend on kernel/bridge capabilities and can be environment-sensitive in integration tests.
- `LooseBinding`/`ReorderHeader` semantics can vary in practical effect across link states and drivers.

**Study notes**
- Verify whether this test asserts only successful parsing or also netlink/application behavior.
- Cross-check expected ranges/validation rules for ingress/egress QoS map pairs in systemd docs/tests.
- Compare with sibling VLAN test fixtures to identify what this override is specifically trying to stress.

