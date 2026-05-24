# Research: sources/base-system/systemd/test/test-network/conf/10-dropin-test.netdev.d/name.conf

Source group: `group-009142-59c763e30a75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-network/conf/10-dropin-test.netdev.d/mac.conf`

**Purpose**  
Drop-in override for a `.netdev` test fixture, setting a deterministic MAC address for the virtual device used in `systemd-networkd` tests.

**Important symbols / configuration**  
- `[NetDev]`: Section for netdev-level properties.
- `MACAddress=00:50:56:c0:00:28`: Explicit L2 address assignment.

**Dependencies**  
- Parsed by `systemd-networkd` netdev config loader.
- Requires an associated base `.netdev` unit (`10-dropin-test.netdev`) to attach this drop-in to.

**Integration role**  
- Verifies drop-in merging behavior for `NetDev` properties.
- Ensures tests can assert exact MAC-related behavior without randomness.

**Risks / edge cases**  
- If multiple drop-ins set `MACAddress`, later precedence may mask this value.
- Fixed MAC can conflict if reused across parallel tests/namespaces without isolation.

**Study notes**  
- Good example of how systemd drop-ins alter only targeted keys while inheriting the rest from the base unit.


### FILE: `sources/base-system/systemd/test/test-network/conf/10-dropin-test.netdev.d/name.conf`

**Purpose**  
Drop-in override setting the netdev object name, likely to validate that `Name=` can be supplied/overridden via drop-in in test scenarios.

**Important symbols / configuration**  
- `[NetDev]`: Netdev definition section.
- `Name=dropin-test`: Declares the interface/netdev name.

**Dependencies**  
- Consumed by `systemd-networkd` alongside the main `.netdev` file and other drop-ins in the same `.d` directory.
- Interacts with drop-in ordering and merge semantics.

**Integration role**  
- Participates in test coverage for configuration layering (base file + drop-ins).
- May pair with `mac.conf` to validate multi-file composition into one final netdev config.

**Risks / edge cases**  
- Naming collisions if another test/device already uses `dropin-test`.
- If base file defines a conflicting `Name=`, expected result depends on lexical drop-in precedence rules.

**Study notes**  
- Useful minimal fixture for understanding how systemd tests isolate one field per drop-in to exercise parser/merge behavior precisely.

