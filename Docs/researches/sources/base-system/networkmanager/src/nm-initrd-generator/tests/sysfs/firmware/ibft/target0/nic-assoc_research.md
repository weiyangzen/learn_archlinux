# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/nic-assoc

Source group: `group-004144-dc34806b7a32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/chap-type`
- **Purpose**: Test-fixture leaf representing target authentication mode metadata for iBFT `target0`.
- **Value / config**: `0` (stored as plain text, newline-trimmed by fixture loader behavior).
- **Dependencies**: Relies on Linux-style iBFT sysfs naming under `firmware/ibft/target*`.
- **Integration role**: Present in the comprehensive `tests/sysfs` fixture; current `nmi_ibft_read()` path only ingests `ethernet*` directories, so this key is not consumed in connection synthesis.
- **Risks**: Silent drift risk if future code starts parsing target auth fields; no current assertions tie behavior to this value.
- **Study notes**: Track alongside `target0/flags` and `target0/nic-assoc` if adding iSCSI target/session generation logic.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/flags`
- **Purpose**: Fixture for target-level iBFT flags bitfield.
- **Value / config**: `3`.
- **Dependencies**: Same sysfs fixture contract as other `target0/*` entries.
- **Integration role**: Included to mirror realistic iBFT table content; not used by `nmi-ibft-reader.c` in current NetworkManager initrd flow.
- **Risks**: Bit semantics are currently unvalidated in tests; parser additions could mis-handle legacy fixtures if assumptions change.
- **Study notes**: Good candidate for future decode tests once target records are parsed (enabled/boot/auth bits, etc.).

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/index`
- **Purpose**: Identifies target record index within iBFT fixture.
- **Value / config**: `0`.
- **Dependencies**: iBFT convention of per-target indexed directories (`target0`, `target2`, ...).
- **Integration role**: Not currently wired into `nmi_ibft_update_connection_from_nic()`; that function uses **NIC** `index` (from `ethernet*`) for connection ID generation.
- **Risks**: Easy to confuse with NIC index; wrong binding logic could map target metadata to wrong interface in future work.
- **Study notes**: If implementing target parsing, explicitly separate namespaces: target index vs NIC index.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/ip-addr`
- **Purpose**: Fixture for iSCSI target portal IP address.
- **Value / config**: `2001:0db8:...:3260` (IPv6 documentation-prefix style address).
- **Dependencies**: Depends on textual IP format compatibility with sysfs conventions.
- **Integration role**: Not used by current NIC-focused parser; current IP method/address logic reads `ip-addr` from `ethernet*` blocks, not `target*`.
- **Risks**: Name collision risk (`ip-addr` exists in both NIC and target records) if parsing scope broadens without record-type discrimination.
- **Study notes**: Future target support should validate family/format separately from NIC IP config paths.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/lun`
- **Purpose**: Fixture for iSCSI target LUN identifier.
- **Value / config**: `01000000` (hex-encoded textual form).
- **Dependencies**: Depends on expected firmware/sysfs LUN encoding format.
- **Integration role**: Currently inert for connection generation; preserved only as fixture realism.
- **Risks**: Encoding interpretation ambiguity (endianness/width) if later parsed without explicit spec handling.
- **Study notes**: Add dedicated normalization/parsing tests before using this in boot target selection.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/nic-assoc`
- **Purpose**: Fixture field linking target to NIC record.
- **Value / config**: `0`.
- **Dependencies**: Assumes index-based association scheme across iBFT record types.
- **Integration role**: No active consumer in current code path; `nmi_ibft_read()` keys NICs directly by MAC and ignores `target*`.
- **Risks**: Association semantics are untested today; future implementation could mis-associate targets if relying on directory names only.
- **Study notes**: When adding target parsing, cross-check `nic-assoc` against NIC `index` and MAC for robust mapping.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target0/port`
- **Purpose**: Fixture for iSCSI target TCP port.
- **Value / config**: `3260` (standard iSCSI port).
- **Dependencies**: Depends on string-to-integer parsing expectations if/when consumed.
- **Integration role**: Included in fixture completeness; currently ignored by initrd NetworkManager iBFT NIC connection builder.
- **Risks**: No validation coverage for non-default/invalid ports yet; future parser changes could accept bad values without tests.
- **Study notes**: If target session config is introduced, add boundary tests (`0`, `65535`, non-numeric) and defaulting rules.

