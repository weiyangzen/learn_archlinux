# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/secondary-dns

Source group: `group-004120-fe73a6cb58be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/gateway`
- **Purpose**: Test fixture value representing the iBFT NIC gateway address exposed via mock sysfs.
- **Important config/symbols**: `10.16.52.254` (IPv4 default gateway candidate).
- **Dependencies**: Meaningful only with sibling iBFT fields (`ip-addr`, `subnet-mask`, etc., not shown here) and parser logic in `nm-initrd-generator`.
- **Integration role**: Helps validate initrd network profile generation from firmware-provided DHCP/iBFT data.
- **Risks**: If parser assumes gateway presence/format incorrectly, route setup in generated config could be wrong.
- **Study notes**: Confirm how empty/invalid gateway files are handled in adjacent tests.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/index`
- **Purpose**: Fixture for NIC slot/order identifier in iBFT sysfs tree.
- **Important config/symbols**: `1` (device index).
- **Dependencies**: Correlates with directory naming (`ethernet1`) and any multi-interface selection logic.
- **Integration role**: Supports deterministic mapping when multiple iBFT NIC entries exist.
- **Risks**: Off-by-one or string-vs-integer handling bugs may select the wrong interface.
- **Study notes**: Check tests covering multiple `ethernet*` directories and index collision behavior.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/mac`
- **Purpose**: Fixture MAC address for the firmware-reported NIC.
- **Important config/symbols**: `00:33:21:98:b9:f1`.
- **Dependencies**: Consumed with interface matching logic in early boot networking.
- **Integration role**: Ensures generated config can bind to the intended physical NIC.
- **Risks**: Parser normalization issues (case, separators) could break device matching.
- **Study notes**: Verify behavior for malformed MACs and zero MAC cases in other fixtures.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/origin`
- **Purpose**: Fixture for iBFT “origin” metadata (source/mode code).
- **Important config/symbols**: `3` (numeric enum-like value; exact semantic depends on parser definitions not provided here).
- **Dependencies**: Requires parser-side enum mapping to interpret correctly.
- **Integration role**: May influence trust/priority of firmware network parameters.
- **Risks**: Unknown enum handling can cause silent fallback or wrong precedence.
- **Study notes**: Locate enum constants in source to map `3` precisely and document fallback behavior.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/primary-dns`
- **Purpose**: Primary DNS server fixture from iBFT network data.
- **Important config/symbols**: `10.16.255.2`.
- **Dependencies**: Typically paired with `secondary-dns`; parser must preserve ordering.
- **Integration role**: Validates resolver configuration generation in initrd context.
- **Risks**: Incorrect parsing/order could degrade name resolution reliability at boot.
- **Study notes**: Check handling when only one DNS file exists or contains invalid IP.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/secondary-dns`
- **Purpose**: Secondary DNS server fixture.
- **Important config/symbols**: `10.16.255.3`.
- **Dependencies**: Depends on resolver list assembly with primary DNS and any dedup logic.
- **Integration role**: Tests multi-DNS propagation into generated network config.
- **Risks**: Duplicate suppression or truncation bugs may drop secondary resolver unexpectedly.
- **Study notes**: Compare with test cases where secondary is missing, duplicate, or malformed.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet1/vlan`
- **Purpose**: VLAN tag fixture for iBFT NIC config.
- **Important config/symbols**: `0` (commonly interpreted as untagged/no VLAN).
- **Dependencies**: Interacts with VLAN creation logic in initrd network generation.
- **Integration role**: Ensures parser handles “no VLAN” sentinel correctly.
- **Risks**: Misinterpreting `0` as valid VLAN ID could create incorrect VLAN interfaces.
- **Study notes**: Confirm accepted VLAN range handling and whether `0` is explicit disable vs default.

