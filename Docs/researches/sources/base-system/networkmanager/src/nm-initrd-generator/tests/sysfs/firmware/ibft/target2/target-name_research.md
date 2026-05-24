# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/target-name

Source group: `group-004145-1a9d66eee3a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/chap-type`

- **Purpose**: Test fixture value for iBFT target2 CHAP authentication mode.
- **Observed value**: `0`
- **Important symbol/config**: `chap-type` appears to be an enum-like numeric field.
- **Dependencies**: Consumed by nm-initrd-generator iBFT sysfs parser during tests.
- **Integration role**: Helps validate how target auth settings are interpreted when generating initrd-time network/storage config.
- **Risks**: Meaning of `0` is not defined in this file alone; enum mapping must be verified in parser/docs to avoid misreading.
- **Study notes**: Cross-check parser constants for CHAP type handling and whether `0` means disabled/none.

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/flags`

- **Purpose**: Fixture for target2 iBFT flags bitfield.
- **Observed value**: `3`
- **Important symbol/config**: `flags` is likely a bitmask, not a scalar state.
- **Dependencies**: Parser logic that decodes iBFT target flags.
- **Integration role**: Exercises multi-bit enabled state in test coverage.
- **Risks**: Bit semantics are opaque here; incorrect assumptions about bit meanings can produce wrong behavioral conclusions.
- **Study notes**: Locate flag bit definitions in nm-initrd-generator/iBFT support code.

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/index`

- **Purpose**: Fixture index for this iBFT target entry.
- **Observed value**: `2`
- **Important symbol/config**: `index` identifies ordering/identity among targets.
- **Dependencies**: Any parser code that enumerates `target*` entries and matches by index.
- **Integration role**: Confirms parser handles non-zero/secondary target identity.
- **Risks**: If parser relies on directory name vs. file `index`, mismatch behavior can be subtle.
- **Study notes**: Compare with sibling target fixtures (`target0/target1`) to verify expected ordering logic.

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/ip-addr`

- **Purpose**: Fixture target portal IP for iSCSI target2.
- **Observed value**: `2001:0db8:0000:0000:0000:0000:0002:3260`
- **Important symbol/config**: Full IPv6 literal (documentation prefix `2001:db8::/32`).
- **Dependencies**: IPv6 address parsing/normalization in iBFT reader.
- **Integration role**: Ensures IPv6 target addresses are accepted in initrd generation path.
- **Risks**: Potential confusion with trailing `:3260` in the address body (looks port-like); parser must treat this strictly as IPv6 text from fixture.
- **Study notes**: Verify whether tests expect canonical compression and how address+separate port file combine.

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/lun`

- **Purpose**: Fixture for iSCSI logical unit number.
- **Observed value**: `01000000`
- **Important symbol/config**: Hex-formatted LUN representation.
- **Dependencies**: LUN decoding/format handling in parser and generated connection settings.
- **Integration role**: Validates non-trivial LUN string handling beyond zero/default.
- **Risks**: Endianness/format interpretation ambiguity if code expects numeric vs. raw hex text.
- **Study notes**: Check how parser maps this value into NM/iSCSI properties and whether it preserves string form.

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/nic-assoc`

- **Purpose**: Fixture linking target2 to a NIC entry.
- **Observed value**: `2`
- **Important symbol/config**: Association index (`nic-assoc`) likely references `nic2`.
- **Dependencies**: Cross-reference logic between iBFT NIC and target records.
- **Integration role**: Tests target-to-interface binding in generated initrd networking config.
- **Risks**: Broken association handling can bind iSCSI root to wrong interface, causing boot-time failure.
- **Study notes**: Inspect corresponding NIC fixture directories to confirm association consistency.

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/port`

- **Purpose**: Fixture for target TCP port.
- **Observed value**: `3260`
- **Important symbol/config**: Standard iSCSI port.
- **Dependencies**: Endpoint assembly logic combining `ip-addr` + `port`.
- **Integration role**: Confirms explicit port handling in iBFT-driven target config.
- **Risks**: Duplicate/contradictory host:port interpretation if parser mishandles IPv6 formatting.
- **Study notes**: Verify generated endpoint syntax for IPv6 targets (bracket handling, if applicable).

---

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/target2/target-name`

- **Purpose**: Fixture iSCSI IQN for target2.
- **Observed value**: `iqn.1994-05.com.example.target:48b055851337`
- **Important symbol/config**: iSCSI qualified name identifier.
- **Dependencies**: IQN validation/storage in parser and connection profile generation.
- **Integration role**: Primary identity key for selecting/authenticating the iSCSI target.
- **Risks**: Strict/incorrect IQN validation could reject otherwise valid fixture-like names.
- **Study notes**: Confirm whether parser normalizes or passes through IQN verbatim and how uniqueness is enforced across targets.

