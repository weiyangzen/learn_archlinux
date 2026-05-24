# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004119-77611ec3acfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/gateway`
- **Purpose:** Fixture value for iBFT NIC key `gateway` (`10.16.52.254`) in DHCP-oriented sysfs test data.
- **Important symbols/config:** Consumed via `g_hash_table_lookup(nic, "gateway")` in `ip_setting_add_from_block()`.
- **Dependencies:** Parsed with GLib hash-table loading from `load_one_nic()`; validated by `nm_inet_is_valid()` against inferred address family.
- **Integration role:** Helps determine IP family when `ip-addr` is absent; with `origin=3` and IPv4 gateway, method resolves to IPv4 auto.
- **Risks:** If gateway family mismatches other fields, parser behavior can shift (family detection path changes).
- **Study notes:** Gateway is only written into NM setting when `ip-addr` exists; in DHCP-style fixture it may be used mainly for family inference.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/index`
- **Purpose:** Fixture NIC index `0`.
- **Important symbols/config:** Key `index` is read during connection metadata assembly.
- **Dependencies:** Used by `connection_setting_add()` when building connection ID text.
- **Integration role:** Contributes to generated name pattern like `iBFT Connection 0` for this NIC record.
- **Risks:** Missing/invalid index does not block parse, but reduces deterministic naming clarity across multiple NICs.
- **Study notes:** Index is metadata-facing; network behavior (IP/DNS/method) is controlled by other keys.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/mac`
- **Purpose:** Fixture MAC `00:33:21:98:b9:f0`, primary identity key for NIC block.
- **Important symbols/config:** Key `mac` is mandatory in iBFT read/update path.
- **Dependencies:** Used by `nmi_ibft_read()` (uppercased hash key) and `wired_setting_add_from_block()` (format validation).
- **Integration role:** Enables lookup/selection of this NIC record and sets wired MAC in generated NM connection.
- **Risks:** Invalid or missing MAC causes record rejection or hard error (`missing MAC`, `invalid MAC`).
- **Study notes:** MAC normalization to uppercase affects matching semantics in tests and callers.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/origin`
- **Purpose:** Fixture origin code `3`, indicating DHCP-derived addressing mode in iBFT interpretation.
- **Important symbols/config:** Key `origin` drives method mapping in `ip_setting_add_from_block()`.
- **Dependencies:** Combined with detected family: for IPv4, `origin=3` maps to `NM_SETTING_IP4_CONFIG_METHOD_AUTO`.
- **Integration role:** Determines whether resulting profile is DHCP/auto vs manual.
- **Risks:** Mis-set origin can silently produce wrong method (auto/manual mismatch).
- **Study notes:** Family-sensitive behavior matters; same `origin=3` maps differently for IPv6 (`DHCP`).

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/primary-dns`
- **Purpose:** Fixture DNS1 `10.16.255.2`.
- **Important symbols/config:** Key `primary-dns`.
- **Dependencies:** Validated by `nm_inet_is_valid(family, s_dns1)` before add.
- **Integration role:** If valid, added to IP config DNS list via `nm_setting_ip_config_add_dns()`.
- **Risks:** Bad value hard-fails connection build (covered by bad-dns test families elsewhere).
- **Study notes:** DNS can still be explicitly injected even when method is auto/DHCP.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/secondary-dns`
- **Purpose:** Fixture DNS2 `10.16.255.3`.
- **Important symbols/config:** Key `secondary-dns`.
- **Dependencies:** Same validation/add pipeline as DNS1, after family resolution.
- **Integration role:** Appends second resolver in generated NM IP setting.
- **Risks:** Invalid DNS2 also fails parse/update, not ignored.
- **Study notes:** Ordering is deterministic: DNS1 then DNS2.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-dhcp/firmware/ibft/ethernet0/vlan`
- **Purpose:** Fixture VLAN marker `0`.
- **Important symbols/config:** Key `vlan` interpreted by `is_ibft_vlan_device()`.
- **Dependencies:** VLAN is considered active only for numeric range `1..4095`; iBFT-specific rule treats `0` as “no VLAN”.
- **Integration role:** Forces this NIC to be modeled as wired (not VLAN) in `nmi_ibft_update_connection_from_nic()`.
- **Risks:** Using `0` differs from generic VLAN semantics (where VLAN 0 may be meaningful), so cross-component assumptions can drift.
- **Study notes:** Good edge-case fixture: confirms iBFT parser’s explicit “VLAN 0 means none” behavior.

