# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004102-872fd9b7ea06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [gateway](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/gateway)
- **Purpose:** Provides the IPv4 default gateway for `ethernet0` in the synthetic iBFT sysfs fixture.
- **Important value:** `192.168.35.254` (syntactically valid IPv4).
- **Dependencies:** Interpreted with `ip-addr`, `prefix-len`/`subnet-mask` during route construction.
- **Integration role:** Helps ensure the test case remains mostly valid except for the intentionally bad DNS field.
- **Risk:** If parser coupling is too strict, unrelated gateway handling could be affected by DNS validation failures.
- **Study note:** Check whether generator accepts gateway even when primary DNS is invalid.

### [index](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/index)
- **Purpose:** Identifies adapter slot/order in iBFT data.
- **Important value:** `0` (first NIC entry).
- **Dependencies:** Used by discovery/iteration logic over firmware NIC entries.
- **Integration role:** Anchors this directory as the first interface record.
- **Risk:** Index parsing bugs can mis-associate sibling fields.
- **Study note:** Confirm tests don’t assume contiguous indices beyond this fixture.

### [ip-addr](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/ip-addr)
- **Purpose:** Static IPv4 address input from firmware.
- **Important value:** `192.168.32.72`.
- **Dependencies:** Combined with `prefix-len`/`subnet-mask`, gateway reachability, and route generation.
- **Integration role:** Provides baseline valid L3 config for the negative-DNS test.
- **Risk:** Invalid-IP handling paths are not exercised here; only DNS invalidity is targeted.
- **Study note:** Verify generated connection keeps this address despite bad primary DNS.

### [mac](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/mac)
- **Purpose:** Hardware address used to bind generated config to the intended NIC.
- **Important value:** `00:33:21:98:b9:f0`.
- **Dependencies:** MAC parser/normalizer and device matching logic.
- **Integration role:** Stabilizes interface identity in initrd generation tests.
- **Risk:** Formatting assumptions (lowercase/colon-separated) may hide normalization edge cases.
- **Study note:** Useful to compare with tests using malformed MACs.

### [origin](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/origin)
- **Purpose:** Firmware-provided origin marker for this NIC config.
- **Important value:** `1`.
- **Dependencies:** Semantics depend on iBFT/sysfs ABI interpretation in parser code.
- **Integration role:** Keeps fixture realistic for full record ingestion.
- **Risk:** If origin filtering exists, wrong interpretation could skip this NIC entirely.
- **Study note:** Cross-check parser enum/constant mapping for `origin`.

### [prefix-len](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/prefix-len)
- **Purpose:** CIDR prefix length for IPv4 addressing.
- **Important value:** `22`.
- **Dependencies:** Should align with `subnet-mask` and influence route/net calculations.
- **Integration role:** Supplies primary netmask representation.
- **Risk:** Conflict resolution between `prefix-len` and `subnet-mask` can be error-prone.
- **Study note:** Here it matches `255.255.252.0`; good control case for DNS-focused failure.

### [primary-dns](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/primary-dns)
- **Purpose:** Primary DNS server input; this is the intentional negative test field.
- **Important value:** `10000.500.250.1` (invalid IPv4 octets).
- **Dependencies:** DNS address validator/parser in `nm-initrd-generator`.
- **Integration role:** Core trigger for `sysfs-bad-dns1` behavior.
- **Risk:** Parser may crash, accept invalid DNS, or reject whole profile instead of only bad field.
- **Study note:** Key assertion should be graceful discard/report of this value without breaking other config.

### [secondary-dns](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/secondary-dns)
- **Purpose:** Backup DNS server in fixture.
- **Important value:** `10.16.255.3` (valid IPv4).
- **Dependencies:** DNS list assembly logic, especially when primary is invalid.
- **Integration role:** Tests whether valid secondary DNS is preserved despite bad primary.
- **Risk:** Overly strict validation could drop all DNS entries.
- **Study note:** Expected outcome likely includes only this DNS server in generated config.

### [subnet-mask](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/subnet-mask)
- **Purpose:** Netmask form of interface prefix.
- **Important value:** `255.255.252.0` (equivalent to `/22`).
- **Dependencies:** Address parser and prefix/mask reconciliation logic.
- **Integration role:** Redundant-but-consistent network boundary data for parser robustness.
- **Risk:** Divergent precedence rules (mask vs prefix) can cause subtle route bugs.
- **Study note:** Since consistent with `prefix-len`, this fixture isolates DNS parsing behavior.

### [vlan](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns1/firmware/ibft/ethernet0/vlan)
- **Purpose:** VLAN identifier for NIC config.
- **Important value:** `0`.
- **Dependencies:** VLAN parsing and conditional creation of tagged interface config.
- **Integration role:** Indicates untagged/default network in this scenario.
- **Risk:** Ambiguity of `0` (none vs valid ID edge) may differ by implementation.
- **Study note:** Confirm parser’s explicit handling of VLAN `0` to avoid accidental tag setup.

