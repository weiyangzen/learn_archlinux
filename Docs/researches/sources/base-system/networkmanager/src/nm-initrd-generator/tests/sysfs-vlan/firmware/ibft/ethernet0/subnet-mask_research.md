# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/subnet-mask

Source group: `group-004135-b67d7eb425b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/index`
- **Purpose:** Fixture value identifying this iBFT Ethernet record as interface slot `0`.
- **Important symbols/configuration:** Integer-like index string: `0`.
- **Dependencies:** Must align with sibling directory name `ethernet0` and any test logic that enumerates `ethernet*` entries.
- **Integration role:** Helps the initrd generator map iBFT NIC metadata to a deterministic interface entry.
- **Risks:** If index and directory naming diverge, tests may pass invalid mappings or miss ordering bugs.
- **Study notes:** Treat as identity/ordering metadata, not link/network configuration itself.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/ip-addr`
- **Purpose:** Provides static IPv4 address for the mocked iBFT NIC.
- **Important symbols/configuration:** `192.168.6.200`.
- **Dependencies:** Interpreted together with `prefix-len`/`subnet-mask`; expected to be parsed as IPv4 text.
- **Integration role:** Drives test coverage for IP extraction from firmware sysfs during initrd network profile generation.
- **Risks:** Inconsistency with mask/prefix values can hide parser normalization issues.
- **Study notes:** This is host address data; routing behavior would require separate gateway fields (not present in this item).

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/mac`
- **Purpose:** Supplies hardware address for NIC identity in the fixture.
- **Important symbols/configuration:** `00:33:21:98:b9:f0` (colon-delimited MAC).
- **Dependencies:** Parser must accept canonical MAC formatting; may be matched against discovered device attributes.
- **Integration role:** Enables mapping firmware network config to the correct runtime interface.
- **Risks:** Format mismatch (upper/lowercase, delimiters) could cause brittle matching if code is strict.
- **Study notes:** Useful for deterministic device binding in early boot where interface names may be unstable.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/origin`
- **Purpose:** Encodes provenance/source type for this iBFT Ethernet config.
- **Important symbols/configuration:** Numeric flag `1` (semantics defined by consumer code/spec, not in this file).
- **Dependencies:** Requires parser-side enum/flag mapping for `origin`.
- **Integration role:** May influence whether values are treated as firmware-provided defaults vs. user/static inputs.
- **Risks:** Opaque magic number; meaning can drift if enum mapping changes without fixture updates.
- **Study notes:** Verify origin constants in nm-initrd-generator source when tracing behavior differences.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/prefix-len`
- **Purpose:** CIDR prefix length for IPv4 network sizing.
- **Important symbols/configuration:** `24`.
- **Dependencies:** Should be logically equivalent to sibling `subnet-mask` (`255.255.255.0`).
- **Integration role:** Tests parser support for prefix-based netmask derivation/validation.
- **Risks:** Dual-representation (`prefix-len` + `subnet-mask`) can expose conflict-resolution edge cases.
- **Study notes:** Good candidate for negative tests with mismatched mask/prefix inputs.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/subnet-mask`
- **Purpose:** Legacy dotted-quad netmask form for the fixture’s IPv4 config.
- **Important symbols/configuration:** `255.255.255.0`.
- **Dependencies:** Should match `prefix-len=24`; parser may prioritize one field if both exist.
- **Integration role:** Ensures initrd generator handles mask-form metadata from firmware sysfs.
- **Risks:** Ambiguity if code accepts both forms but lacks strict consistency checks.
- **Study notes:** Compare parser behavior when only mask is present vs. both mask and prefix.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-vlan/firmware/ibft/ethernet0/vlan`
- **Purpose:** Declares VLAN ID attached to this iBFT NIC configuration.
- **Important symbols/configuration:** `123`.
- **Dependencies:** Consumed with NIC identity (`mac`, `index`) to synthesize VLAN interface config in tests.
- **Integration role:** Core datum for the `sysfs-vlan` scenario, validating VLAN-aware initrd network generation.
- **Risks:** VLAN parsing often needs bounds/format checks; fixture only covers a normal positive ID.
- **Study notes:** Add boundary cases (e.g., `0`, `1`, `4094`, invalid text) when expanding test robustness.

