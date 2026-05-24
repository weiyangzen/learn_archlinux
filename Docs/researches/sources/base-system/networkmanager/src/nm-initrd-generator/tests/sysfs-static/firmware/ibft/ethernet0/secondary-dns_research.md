# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004129-65b47fcc9d75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/gateway`
- **Purpose:** Test fixture value for iBFT NIC default gateway.
- **Important symbol/config:** `192.168.35.254` (next-hop router).
- **Dependencies:** Meaningful only with `ip-addr`, `prefix-len`/`subnet-mask`, and routing logic in nm-initrd-generator tests.
- **Integration role:** Helps verify generated initrd networking includes a default route from firmware data.
- **Risks:** Gateway may be out-of-subnet if parser/validation is weak; tests might miss invalid-routing handling.
- **Study notes:** With `192.168.32.72/22`, this gateway appears inside the same `/22` range, so fixture is internally consistent.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/index`
- **Purpose:** Fixture for interface index/slot identity in iBFT sysfs.
- **Important symbol/config:** `0`.
- **Dependencies:** Correlates with per-interface directory naming (`ethernet0`) and any enumeration logic.
- **Integration role:** Lets tests confirm deterministic handling of the first discovered iBFT Ethernet entry.
- **Risks:** Off-by-one assumptions if code expects 1-based indexing.
- **Study notes:** Value matches directory suffix (`ethernet0`), suggesting canonical “first entry” fixture.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/ip-addr`
- **Purpose:** Static IP address fixture from iBFT firmware.
- **Important symbol/config:** `192.168.32.72`.
- **Dependencies:** Must be combined with prefix/mask and gateway for complete IPv4 config.
- **Integration role:** Drives tests for static addressing output (non-DHCP path) in initrd generation.
- **Risks:** Parser must reject malformed IPs and avoid accepting conflicting address/mask combos.
- **Study notes:** Works coherently with `prefix-len=22` and `subnet-mask=255.255.252.0`.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/mac`
- **Purpose:** Fixture for NIC hardware address tied to iBFT entry.
- **Important symbol/config:** `00:33:21:98:b9:f0`.
- **Dependencies:** Matching logic may use this to bind generated config to the correct device.
- **Integration role:** Supports tests where predictable interface selection is required in early boot.
- **Risks:** Case/format normalization bugs (`:` separators, lowercase/uppercase hex) can break matching.
- **Study notes:** Unicast MAC format; good candidate for testing normalization behavior.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/origin`
- **Purpose:** Encodes provenance/type flag for the iBFT Ethernet setting.
- **Important symbol/config:** `1` (numeric enum-like value; exact semantic depends on kernel/iBFT ABI).
- **Dependencies:** Interpreted by nm-initrd-generator parsing logic against expected iBFT constants.
- **Integration role:** Helps test branch behavior based on how firmware reports source/origin.
- **Risks:** Magic-number handling without explicit enum mapping can cause fragile tests/logic.
- **Study notes:** Treat as ABI-controlled integer; verify code documents mapping for `1`.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/prefix-len`
- **Purpose:** CIDR prefix fixture for static IPv4 netmask.
- **Important symbol/config:** `22`.
- **Dependencies:** Should align with `subnet-mask` and influence route/network computation.
- **Integration role:** Validates that generator supports prefix-based mask derivation in early-boot config.
- **Risks:** If code prefers one source (`prefix-len` vs `subnet-mask`) inconsistently, output can diverge.
- **Study notes:** `/22` equals `255.255.252.0`, matching fixture mask (consistency check passes).

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/primary-dns`
- **Purpose:** Primary DNS server fixture from iBFT data.
- **Important symbol/config:** `10.16.255.2`.
- **Dependencies:** Combined with `secondary-dns` and written into resolver-related config.
- **Integration role:** Tests whether DNS servers from firmware are propagated into initrd networking.
- **Risks:** Missing/invalid DNS handling may silently produce unusable name resolution.
- **Study notes:** DNS IP is outside the local `192.168.32.0/22`, which is valid when reachable via gateway.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/secondary-dns`
- **Purpose:** Secondary DNS fallback fixture.
- **Important symbol/config:** `10.16.255.3`.
- **Dependencies:** Ordering with primary DNS may matter if tests assert deterministic output.
- **Integration role:** Verifies multi-DNS serialization and fallback support in generated network config.
- **Risks:** Dedup/order bugs can swap or drop servers.
- **Study notes:** Adjacent to primary DNS, useful for checking stable list handling.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/subnet-mask`
- **Purpose:** Netmask fixture in dotted-quad form.
- **Important symbol/config:** `255.255.252.0`.
- **Dependencies:** Should be consistent with `prefix-len`; parser may support both forms.
- **Integration role:** Exercises compatibility path for firmware exposing explicit subnet mask.
- **Risks:** Conflicts between mask and prefix can reveal precedence ambiguity.
- **Study notes:** Exactly equivalent to `/22`, matching `prefix-len` fixture.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-static/firmware/ibft/ethernet0/vlan`
- **Purpose:** VLAN ID fixture for the iBFT NIC.
- **Important symbol/config:** `0`.
- **Dependencies:** Interacts with interface creation/tagging logic if VLAN-aware handling exists.
- **Integration role:** Represents untagged/default case in static iBFT test data.
- **Risks:** Interpretation ambiguity (`0` as “no VLAN” vs valid VID edge-case policy) can cause mismatch.
- **Study notes:** Useful baseline case before testing non-zero VLAN-tagged fixtures.

