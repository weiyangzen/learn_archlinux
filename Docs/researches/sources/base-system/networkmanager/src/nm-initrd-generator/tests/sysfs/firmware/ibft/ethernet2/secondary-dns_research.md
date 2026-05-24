# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/secondary-dns

Source group: `group-004142-ef8c5328cf1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/dhcp`
- **Purpose**: iBFT NIC fixture field carrying DHCP-provided address data (`192.0.2.2`) for `ethernet2`.
- **Important symbols/config**: Key name `dhcp`; value matches `ip-addr` in this fixture.
- **Dependencies**: Parsed generically by `load_one_nic()`, but current iBFT connection synthesis in `nmi-ibft-reader.c` uses `origin`/`ip-addr` rather than this key directly.
- **Integration role**: Part of realistic sysfs snapshot used by `test-ibft-reader` / `test-cmdline-reader` dataset completeness.
- **Risks**: Easy to assume this field drives DHCP mode; in current code path it does not.
- **Study notes**: DHCP/manual decision is derived from `origin` + address family in `ip_setting_add_from_block()`.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/flags`
- **Purpose**: Raw iBFT NIC flags field (`3`) preserved in fixture.
- **Important symbols/config**: Key `flags`; integer-like string.
- **Dependencies**: Loaded into NIC hash table, not consumed in `nmi_ibft_update_connection_from_nic()`.
- **Integration role**: Fidelity field for sysfs emulation; may matter to other tooling/tests later.
- **Risks**: Semantic drift risk if future code starts interpreting flags and fixtures aren’t updated.
- **Study notes**: Compare with NBFT reader where transport/IP-origin flags are explicitly interpreted; iBFT path here remains origin-centric.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/gateway`
- **Purpose**: Default gateway fixture (`192.0.2.1`) for this NIC.
- **Important symbols/config**: Key `gateway`.
- **Dependencies**: Validated with `nm_inet_is_valid()` against selected family; set as `NM_SETTING_IP_CONFIG_GATEWAY` when address block is built.
- **Integration role**: Helps produce complete IPv4 config for generated `ibft2` connection.
- **Risks**: Family mismatch or invalid literal causes connection generation failure with iBFT error.
- **Study notes**: Family is inferred from `ip-addr` first, fallback gateway second.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/hostname`
- **Purpose**: Hostname metadata in fixture (`host2.example.com`).
- **Important symbols/config**: Key `hostname`.
- **Dependencies**: Not consumed by current iBFT connection-update routine.
- **Integration role**: Realism/completeness for firmware table snapshot.
- **Risks**: Readers may expect hostname propagation into connection settings; currently absent.
- **Study notes**: Good candidate to track if future code adds DHCP hostname behavior.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/index`
- **Purpose**: NIC index (`2`) used for naming.
- **Important symbols/config**: Key `index`.
- **Dependencies**: Used in connection ID string formatting (`iBFT Connection 2`); cmdline aggregation exposes key `ibft2`.
- **Integration role**: Distinguishes this NIC from other firmware NIC records.
- **Risks**: Missing index still allows merge but triggers warning in some flows and affects deterministic naming.
- **Study notes**: `_test_ibft_ip()` asserts existence of generated `ibft2`.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/ip-addr`
- **Purpose**: Primary IP (`192.0.2.2`) for connection construction.
- **Important symbols/config**: Key `ip-addr`.
- **Dependencies**: Drives family selection (IPv4 here), method branch (with `origin`), address object creation, and UUID seed (`A` vs `DHCP` token).
- **Integration role**: Central input for IP config and stable identity generation.
- **Risks**: Invalid or family-inconsistent value hard-fails connection creation.
- **Study notes**: Prefix validation (from `prefix-len`) is enforced when this field exists.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/mac`
- **Purpose**: NIC hardware identity (`00:53:06:66:AB:01`).
- **Important symbols/config**: Key `mac`; normalized to uppercase for iBFT hash key lookup.
- **Dependencies**: Required for record acceptance, wired setting MAC assignment, UUID generation, and external lookup (`ip=<mac>:ibft` path).
- **Integration role**: Primary key binding sysfs NIC record to generated NM connection.
- **Risks**: Missing/invalid MAC causes record drop or explicit error.
- **Study notes**: `test_ibft_ip_dev_mac` exercises this exact MAC path.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/origin`
- **Purpose**: IP origin classifier (`3`) controlling DHCP/manual interpretation.
- **Important symbols/config**: Key `origin`; value `3` maps to DHCP for IPv4 and DHCPv6 for IPv6 in this code.
- **Dependencies**: Directly used in `ip_setting_add_from_block()` method selection logic.
- **Integration role**: Governs whether `ibft2` becomes auto/DHCP vs manual despite presence of static-looking fields.
- **Risks**: Numeric magic values are brittle/documentation-light; incorrect value silently flips behavior.
- **Study notes**: For this IPv4 fixture, `origin=3` yields `ipv4.method=auto`.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/prefix-len`
- **Purpose**: Network prefix (`24`) for IP address object creation.
- **Important symbols/config**: Key `prefix-len`; parsed as integer range `0..128`.
- **Dependencies**: Used when `ip-addr` exists; required for successful `nm_ip_address_new()`.
- **Integration role**: Supplies subnet width for generated static address object (even when method may be auto depending on origin).
- **Risks**: Invalid string/range causes hard failure.
- **Study notes**: `subnet-mask` exists separately but this code path relies on `prefix-len`.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/primary-dns`
- **Purpose**: First DNS server (`192.0.2.53`).
- **Important symbols/config**: Key `primary-dns`.
- **Dependencies**: Family-validated; added via `nm_setting_ip_config_add_dns()`.
- **Integration role**: Populates resolver list for resulting connection.
- **Risks**: Invalid literal aborts connection generation.
- **Study notes**: Order is preserved (`primary-dns` before `secondary-dns`).

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/secondary-dns`
- **Purpose**: Second DNS server (`192.0.2.54`).
- **Important symbols/config**: Key `secondary-dns`.
- **Dependencies**: Same validation/addition path as primary.
- **Integration role**: Completes dual-DNS fixture for generated profile.
- **Risks**: Bad secondary alone still fails whole connection build.
- **Study notes**: Helpful for testing deterministic multi-DNS parsing and order.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/subnet-mask`
- **Purpose**: Legacy subnet mask field (`255.255.255.0`) included in iBFT sysfs snapshot.
- **Important symbols/config**: Key `subnet-mask`.
- **Dependencies**: Not used by `nmi-ibft-reader.c` IP assembly (prefix-len is used instead).
- **Integration role**: Compatibility realism with firmware exports.
- **Risks**: Divergence risk if `subnet-mask` and `prefix-len` disagree; current code ignores mask so mismatch may go unnoticed.
- **Study notes**: Keep synchronized with `prefix-len` in fixtures to avoid misleading test data.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs/firmware/ibft/ethernet2/vlan`
- **Purpose**: VLAN indicator (`0`) for this NIC.
- **Important symbols/config**: Key `vlan`; special-case semantics in iBFT.
- **Dependencies**: `is_ibft_vlan_device()` treats only `1..4095` as VLAN; `0` means “no VLAN” here.
- **Integration role**: Ensures `ethernet2` builds as wired (not VLAN) profile (`iBFT Connection 2`), unlike `ethernet0` fixture (`vlan=666`).
- **Risks**: Subtle semantic difference from general VLAN rules where 0 can be considered valid in other contexts.
- **Study notes**: This is a deliberate iBFT-specific convention encoded in comments and logic.

