# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004141-b3aebfa5185a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/dhcp`
- **Purpose:** Test fixture value for iBFT `dhcp` attribute in `ethernet0`.
- **Important symbol/config:** `2001:db8::2` (IPv6 documentation address), same as `ip-addr` in this fixture.
- **Dependencies:** Consumed by nm-initrd-generator test logic that reads sysfs-style iBFT files.
- **Integration role:** Exercises IPv6 parsing/path where DHCP-provided address may be represented.
- **Risks:** `dhcp` meaning may differ by iBFT origin mode; dual use with static-looking values can hide semantic bugs.
- **Study notes:** Check parser behavior when `dhcp` equals `ip-addr` and when absent/mismatched.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/flags`
- **Purpose:** Fixture for iBFT Ethernet flags bitfield.
- **Important symbol/config:** `3` (bitmask; exact flag meanings are enum-defined elsewhere).
- **Dependencies:** Parser must map numeric bitmask to internal booleans/state.
- **Integration role:** Influences whether this NIC record is treated as valid/enabled in initrd generation.
- **Risks:** Hard-coded numeric flags are opaque; enum drift can silently change test meaning.
- **Study notes:** Verify which bits `1` and `2` represent in current source and whether both are required.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/gateway`
- **Purpose:** Fixture default gateway for iBFT NIC entry.
- **Important symbol/config:** `2001:db8::1` (IPv6 gateway).
- **Dependencies:** IPv6 route generation and address-family detection.
- **Integration role:** Validates initrd network profile generation includes IPv6 default route.
- **Risks:** If parser assumes IPv4 gateway formatting, this path can break.
- **Study notes:** Cross-check generated route syntax and default route metric handling.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/hostname`
- **Purpose:** Fixture host name associated with iBFT ethernet entry.
- **Important symbol/config:** `host0.example.com`.
- **Dependencies:** Hostname sanitization/validation and profile propagation.
- **Integration role:** Tests whether firmware-provided hostname is imported into generated config.
- **Risks:** FQDN vs short-hostname handling may differ across consumers.
- **Study notes:** Confirm if nm-initrd-generator sets transient hostname or just connection property.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/index`
- **Purpose:** Fixture NIC index identifier within iBFT table.
- **Important symbol/config:** `0` (first Ethernet record).
- **Dependencies:** Device matching logic (index-to-interface correlation).
- **Integration role:** Helps order/select iBFT NIC records during test setup.
- **Risks:** Index may not be stable across firmware/vendors if misused as persistent identity.
- **Study notes:** Ensure MAC/device-path matching is preferred over index-only binding.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/ip-addr`
- **Purpose:** Fixture IP address for NIC.
- **Important symbol/config:** `2001:db8::2` (IPv6).
- **Dependencies:** IPv6 address parser and keyfile/connection generation code.
- **Integration role:** Core address input for static or firmware-derived IPv6 config.
- **Risks:** Zero-compression and canonicalization differences can affect string-based assertions.
- **Study notes:** Prefer normalized-address comparisons in tests to avoid representation noise.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/mac`
- **Purpose:** Fixture L2 hardware address for NIC identification.
- **Important symbol/config:** `00:53:00:ab:00:01`.
- **Dependencies:** MAC parsing, normalization, and interface match routines.
- **Integration role:** Anchors iBFT record to actual network device in initrd.
- **Risks:** Case/format variance (upper/lower, separators) can cause brittle tests.
- **Study notes:** Verify matching is format-insensitive and validates 6-byte length.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/origin`
- **Purpose:** Fixture for iBFT IP configuration origin enum.
- **Important symbol/config:** `4` (numeric origin code; exact semantic depends on enum definition).
- **Dependencies:** Origin-to-method mapping (`manual`, `dhcp`, etc.) in parser logic.
- **Integration role:** Determines how generated connection treats address source.
- **Risks:** Numeric enum changes can invert behavior without obvious fixture updates.
- **Study notes:** Locate enum constants in source and document mapping in test comments if missing.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/prefix-len`
- **Purpose:** Fixture IPv6 prefix length.
- **Important symbol/config:** `64`.
- **Dependencies:** CIDR composition from `ip-addr` + prefix.
- **Integration role:** Confirms correct subnet scope in generated IPv6 address config.
- **Risks:** Mis-typed as string/non-numeric could fail late if validation is weak.
- **Study notes:** Check boundary handling (`0`, `128`, invalid >128) in negative tests.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/primary-dns`
- **Purpose:** Fixture primary DNS server.
- **Important symbol/config:** `2001:db8::53`.
- **Dependencies:** DNS list parser and IPv6 resolver config generation.
- **Integration role:** Validates first resolver import from firmware.
- **Risks:** Ordering sensitivity if combined with secondary DNS and other sources.
- **Study notes:** Ensure deterministic DNS order in generated output.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/secondary-dns`
- **Purpose:** Fixture secondary DNS server.
- **Important symbol/config:** `2001:db8::5353`.
- **Dependencies:** Multi-DNS merge logic.
- **Integration role:** Tests additional resolver handling beyond single-value path.
- **Risks:** Dedup/merge bugs may drop or reorder this entry.
- **Study notes:** Validate behavior when primary/secondary are identical or one is empty.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/subnet-mask`
- **Purpose:** Fixture subnet mask field present in iBFT sysfs layout.
- **Important symbol/config:** `255.255.255.255` (IPv4-style mask) despite IPv6 address set in this fixture.
- **Dependencies:** Address-family-aware parser that should ignore or safely handle irrelevant mask format.
- **Integration role:** Edge-case input to ensure IPv6 path does not incorrectly depend on IPv4 mask.
- **Risks:** Mixed-family data can trigger invalid conversion or wrong prefix inference.
- **Study notes:** Confirm precedence: IPv6 should use `prefix-len`, not `subnet-mask`.

## `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet0/vlan`
- **Purpose:** Fixture VLAN ID for NIC.
- **Important symbol/config:** `666`.
- **Dependencies:** VLAN validation (expected range typically `1..4094`) and interface generation.
- **Integration role:** Tests tagged-network handling in firmware-derived initrd config.
- **Risks:** If VLAN bounds aren’t validated, invalid IDs could pass; if over-validated, legitimate edge IDs may fail.
- **Study notes:** Add/verify negative tests for `0`, `4095`, non-numeric values and behavior when VLAN missing.

