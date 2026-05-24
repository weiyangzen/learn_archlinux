# Research: sources/base-system/systemd/test/test-network/conf/12-dummy.network.d/ipv6-mtu-1400.conf

Source group: `group-009146-835f07191ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-network/conf/12-dummy.network.d/ipv6-mtu-1400.conf`
- **Purpose**: Test drop-in that sets IPv6 MTU on a test network unit.
- **Important config**:  
  - `[Network]`
  - `IPv6MTUBytes=1400`
- **Dependencies**: Consumed by `systemd-networkd` `.network` parser and the surrounding `test-network` fixture for `12-dummy.network`.
- **Integration role**: Acts as one candidate value for the same key also defined in another drop-in (`ipv6-mtu-1550.conf`), helping verify merge/override behavior.
- **Risks / edge cases**: By itself, not risky; in combination, its value may be superseded by later-ordered drop-ins.
- **Study notes**: Compare final effective value via drop-in ordering rules (lexicographic file order in `.d` directory).

### `sources/base-system/systemd/test/test-network/conf/12-dummy.network.d/ipv6-mtu-1550.conf`
- **Purpose**: Alternate/override IPv6 MTU setting for the same test network.
- **Important config**:  
  - `[Network]`
  - `IPv6MTUBytes=1550`
- **Dependencies**: Same parser/test harness path as above.
- **Integration role**: Competes with `ipv6-mtu-1400.conf` on identical key, likely intended to validate that the later drop-in wins for `IPv6MTUBytes`.
- **Risks / edge cases**: Test expectations can break if file ordering semantics or naming changes.
- **Study notes**: Effective IPv6 MTU should be checked after all drop-ins are merged.

### `sources/base-system/systemd/test/test-network/conf/12-dummy.network.d/mtu.conf`
- **Purpose**: Sets link-layer MTU for the same dummy interface test case.
- **Important config**:  
  - `[Link]`
  - `MTUBytes=1600`
- **Dependencies**: Parsed by networkd link/network config handling; applied alongside `[Network]` settings from sibling drop-ins.
- **Integration role**: Provides baseline link MTU while IPv6-specific MTU is configured separately, enabling tests of interaction between link MTU and IPv6 MTU.
- **Risks / edge cases**: Potential mismatch between `MTUBytes` and `IPv6MTUBytes` may be intentional for validation; behavior depends on networkd constraints and test assertions.
- **Study notes**: Distinguish scope: `MTUBytes` is link-level; `IPv6MTUBytes` is protocol-specific.

