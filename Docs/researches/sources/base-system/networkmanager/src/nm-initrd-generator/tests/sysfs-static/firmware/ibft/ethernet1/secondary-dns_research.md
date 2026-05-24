# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/secondary-dns

Source group: `group-004130-99ce5ebea73f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/gateway`
- **Purpose:** Fixture value for iBFT NIC `ethernet1` default gateway (`10.16.52.254`).
- **Important symbols/config:** Parsed as `gateway` key by `nmi_ibft_read()`/`load_one_nic()`, validated in `ip_setting_add_from_block()`.
- **Dependencies:** `ip_setting_add_from_block()` infers IP family from `ip-addr` first, then `gateway`; here `ip-addr` is absent, so gateway drives AF_INET detection.
- **Integration role:** Contributes to NIC profile used to build an `NMConnection` when this MAC is selected.
- **Risks/study notes:** In current logic, gateway is only written to setting when `ip-addr` exists; with gateway-only data it influences family/method but may not be persisted as `NM_SETTING_IP_CONFIG_GATEWAY`.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/index`
- **Purpose:** Fixture NIC index (`1`) from iBFT metadata.
- **Important symbols/config:** Read as `index`; consumed by `connection_setting_add()`.
- **Dependencies:** Used to compose connection ID string.
- **Integration role:** Produces ID suffix, e.g. `iBFT Connection 1` for non-VLAN type.
- **Risks/study notes:** Primarily identity/labeling metadata; malformed/missing index affects naming consistency, not low-level IP parsing.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/mac`
- **Purpose:** Fixture hardware address (`00:33:21:98:b9:f1`) for NIC selection and wired setting.
- **Important symbols/config:** Key lookup for iBFT map (`nmi_ibft_read()` uppercases MAC key); validated via `nm_utils_hwaddr_valid()` in `wired_setting_add_from_block()`.
- **Dependencies:** `read_connection()` test helper selects NIC by MAC; this file is the anchor for selecting `ethernet1`.
- **Integration role:** Drives both NIC lookup and `NM_SETTING_WIRED_MAC_ADDRESS`.
- **Risks/study notes:** Missing/invalid MAC causes record ignore or hard error; MAC case normalization prevents case-only mismatches.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/origin`
- **Purpose:** Fixture origin code (`3`) controlling auto/manual IP method behavior.
- **Important symbols/config:** Read as `origin`; interpreted in `ip_setting_add_from_block()`.
- **Dependencies:** Combined with inferred family: for IPv4 + origin `3`, method becomes `auto` (DHCP-like path); other values fall back differently.
- **Integration role:** Decides whether the generated IP setting is manual or automatic.
- **Risks/study notes:** Numeric origin semantics are implicit in code, not self-describing in fixture; regressions are easy if mapping logic changes.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/primary-dns`
- **Purpose:** First DNS fixture (`10.16.255.2`) for NIC profile.
- **Important symbols/config:** Parsed as `primary-dns`; validated with `nm_inet_is_valid()` and added via `nm_setting_ip_config_add_dns()`.
- **Dependencies:** Validation depends on inferred family (here IPv4).
- **Integration role:** Seeds DNS list in resulting IP config when NIC is materialized.
- **Risks/study notes:** Invalid DNS causes connection build failure; DNS can be added even when no static `ip-addr` exists.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/secondary-dns`
- **Purpose:** Second DNS fixture (`10.16.255.3`) complementing primary DNS.
- **Important symbols/config:** Same handling path as `primary-dns`, key name `secondary-dns`.
- **Dependencies:** Same family-validation path and add-to-IP-setting logic.
- **Integration role:** Extends DNS list ordering (`primary` then `secondary`) in generated config.
- **Risks/study notes:** Same failure mode as DNS1 on invalid address; ordering matters for deterministic tests.

### `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet1/vlan`
- **Purpose:** Fixture VLAN marker (`0`) indicating “no VLAN” in iBFT semantics.
- **Important symbols/config:** Read as `vlan`; checked by `is_ibft_vlan_device()` and `vlan_setting_add_from_block()`.
- **Dependencies:** iBFT-specific rule: VLAN `0` is treated as absent (`no VLAN`), unlike generic VLAN contexts where 0 may be considered valid by some tooling.
- **Integration role:** Prevents adding `NMSettingVlan`; connection type remains wired.
- **Risks/study notes:** Subtle behavior split: VLAN `0` disables VLAN setting, but `connection_setting_add()` still sees non-NULL `vlan` string for UUID seed, so identity can differ from a truly missing `vlan` key.

