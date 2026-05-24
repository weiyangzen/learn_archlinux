# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/sec-radius-server

Source group: `group-004143-15f88ddf3360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/flags`
- **Purpose:** Test-fixture sysfs value for iBFT initiator flags.
- **Important symbol/config:** Value is `3` (likely a bitmask; exact bit semantics are not shown in this snippet).
- **Dependencies:** Consumed by `nm-initrd-generator` test code that reads iBFT initiator attributes from fake sysfs.
- **Integration role:** Helps validate flag parsing/handling in early-boot network configuration generation.
- **Risks:** Bitmask meaning is opaque here; tests can become brittle if parser assumptions about bit meanings change.
- **Study notes:** Locate the parser/constants mapping for initiator `flags` to confirm what bits `3` represents.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/index`
- **Purpose:** Fixture for iBFT initiator entry index.
- **Important symbol/config:** Value `0` indicates first/primary entry in table-style data.
- **Dependencies:** Read alongside sibling initiator files (`flags`, `initiator-name`, servers).
- **Integration role:** Supports deterministic test ordering and object identity in parsed iBFT structures.
- **Risks:** If code expects non-zero/multiple entries, single-index fixture may miss edge cases.
- **Study notes:** Check whether tests also cover multi-initiator scenarios and index collision handling.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/initiator-name`
- **Purpose:** Fixture for iSCSI initiator identity string.
- **Important symbol/config:** `iqn.1994-05.com.example.initiator:48b055856417` uses IQN format.
- **Dependencies:** Parsed by iBFT/iSCSI-related logic in initrd generator tests.
- **Integration role:** Verifies name extraction/validation and propagation into generated network/storage config.
- **Risks:** Only one well-formed IQN is present; invalid/edge-format names may be untested.
- **Study notes:** Add/confirm tests for malformed IQN, empty value, and length limits.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/isns-server`
- **Purpose:** Fixture for iSNS server address tied to initiator metadata.
- **Important symbol/config:** IPv6 documentation address `2001:db8::3205` (expanded form in file).
- **Dependencies:** Address parser/normalizer handling IPv6 literals.
- **Integration role:** Ensures generator can ingest iSNS endpoint fields from sysfs.
- **Risks:** No port/zone/scope complexity shown; may not cover all IPv6 parsing branches.
- **Study notes:** Verify behavior for compressed IPv6, invalid literals, and missing value.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/pri-radius-server`
- **Purpose:** Fixture for primary RADIUS server field in initiator context.
- **Important symbol/config:** IPv6 documentation address `2001:db8::1812` (value hints at RADIUS auth port number but stored as address text).
- **Dependencies:** Same sysfs field reader and IP parser used for iBFT initiator attributes.
- **Integration role:** Confirms primary AAA server data is read and represented correctly.
- **Risks:** Potential ambiguity between “server address” vs “address+semantic port hint”; no explicit port delimiter.
- **Study notes:** Inspect consumer code to confirm whether this field is treated strictly as IP address.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/sec-radius-server`
- **Purpose:** Fixture for secondary RADIUS server.
- **Important symbol/config:** IPv4 documentation address `192.0.2.181`.
- **Dependencies:** Dual-stack parsing path (contrasts with IPv6 values in sibling files).
- **Integration role:** Provides mixed-family coverage to ensure IPv4/IPv6 handling parity.
- **Risks:** Single IPv4 case may not expose subnet/broadcast/invalid-address handling.
- **Study notes:** Confirm tests assert correct address-family retention through parse and output stages.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/initiator/slp-server`
- **Purpose:** Fixture for SLP server field in initiator data.
- **Important symbol/config:** IPv6 documentation address `2001:db8::427` (expanded form in file; `427` aligns with common SLP port number convention).
- **Dependencies:** Shared iBFT sysfs reader and IP normalization logic.
- **Integration role:** Ensures optional discovery-service endpoint fields are ingested without parse errors.
- **Risks:** Semantic coupling to known port numbers may be misunderstood if field is address-only.
- **Study notes:** Verify whether downstream code uses this as endpoint metadata only or attempts protocol-specific interpretation.

