# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004110-46d639bb307c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/gateway`

- **Purpose**: Test fixture input for iBFT NIC gateway in `sysfs-bad-gateway` scenario.
- **Important value**: `bb.cc.dd.ee` (intentionally malformed as an IP gateway).
- **Dependencies/Integration**: Consumed by nm-initrd-generator test logic that reads sysfs-like iBFT files and validates/parses network parameters.
- **Risks**: If parser validation is weak, malformed gateway text could be accepted or mishandled.
- **Study notes**: This file is likely the core “bad input” trigger for this test case.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/index`

- **Purpose**: Fixture for iBFT ethernet entry index.
- **Important value**: `0` (first interface slot).
- **Dependencies/Integration**: Helps map this directory to interface ordering in parser logic.
- **Risks**: Low alone; mismatch with test expectations could cause wrong interface association.
- **Study notes**: Use together with sibling files under `ethernet0/` to represent one complete NIC record.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/ip-addr`

- **Purpose**: Fixture IP address for the test NIC.
- **Important value**: `192.168.32.72` (valid IPv4).
- **Dependencies/Integration**: Parsed alongside prefix/subnet/gateway to build static addressing in generated initrd config.
- **Risks**: None obvious; provides valid baseline so gateway error is isolated.
- **Study notes**: Useful contrast: good IP data paired with bad gateway input.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/mac`

- **Purpose**: Fixture MAC identifier for NIC matching.
- **Important value**: `00:33:21:98:b9:f0`.
- **Dependencies/Integration**: Likely used to bind parsed iBFT config to the correct link device.
- **Risks**: Format-sensitive parsing; malformed MAC handling is not under test here.
- **Study notes**: Confirms this fixture models a realistic interface record.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/origin`

- **Purpose**: Fixture metadata for source/origin flag from iBFT sysfs.
- **Important value**: `1`.
- **Dependencies/Integration**: Parser may branch behavior based on origin semantics (firmware-provided/static mode flags).
- **Risks**: Meaning is numeric and context-dependent; misinterpretation could alter config generation path.
- **Study notes**: Needs cross-reference with nm-initrd-generator iBFT parsing code to decode exact enum/flag meaning.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/prefix-len`

- **Purpose**: CIDR prefix fixture for IP config.
- **Important value**: `22`.
- **Dependencies/Integration**: Used with `ip-addr` and/or `subnet-mask` during address object construction.
- **Risks**: Dual presence of prefix and mask can expose precedence/consistency bugs.
- **Study notes**: Check whether parser prefers `prefix-len` over `subnet-mask` when both exist.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/primary-dns`

- **Purpose**: Primary DNS fixture.
- **Important value**: `10.16.255.2`.
- **Dependencies/Integration**: Read into resolver config for generated early-boot network profile.
- **Risks**: Minimal in this case; mainly ensures other fields stay valid while gateway is invalid.
- **Study notes**: Confirms test fixture represents a mostly valid network config envelope.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/secondary-dns`

- **Purpose**: Secondary DNS fixture.
- **Important value**: `10.16.255.3`.
- **Dependencies/Integration**: Parsed as fallback resolver, often appended after primary.
- **Risks**: Ordering and dedup behavior could matter in parser outputs.
- **Study notes**: Presence of both DNS values helps test full-field parsing continuity despite gateway failure.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/subnet-mask`

- **Purpose**: Netmask fixture for IPv4 config.
- **Important value**: `255.255.252.0` (equivalent to `/22`).
- **Dependencies/Integration**: May be converted to prefix length or used as fallback if `prefix-len` absent.
- **Risks**: Inconsistency risk if mask and prefix diverge; here they are consistent.
- **Study notes**: Good test data quality: reinforces that gateway is the intentional bad field.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/ethernet0/vlan`

- **Purpose**: VLAN ID fixture for interface config.
- **Important value**: `0` (typically no VLAN tagging).
- **Dependencies/Integration**: Parser may conditionally create VLAN link config only for non-zero IDs.
- **Risks**: Interpretation of `0` must be explicit; ambiguity could create unintended VLAN device.
- **Study notes**: Keeps fixture simple and focused on gateway-validation behavior rather than VLAN handling.

