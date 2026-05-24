# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/secondary-dns

Source group: `group-004106-e9b4f7fc4ccc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/gateway](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/gateway)
- **Purpose:** Test fixture value for iBFT-provided default route.
- **Value:** `192.168.35.254` (valid IPv4 gateway).
- **Integration role:** Combined with `ip-addr` + mask/prefix to build static route config during initrd generation.
- **Risk/study note:** Route validity depends on subnet coherence; here it appears consistent with `192.168.32.0/22`.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/index](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/index)
- **Purpose:** Fixture index for selecting ethernet entry inside iBFT sysfs layout.
- **Value:** `0`.
- **Integration role:** Identifies this as first NIC record (`ethernet0`) when parser iterates firmware tables.
- **Risk/study note:** Low risk alone; mismatch with directory naming would break deterministic fixture mapping.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/ip-addr](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/ip-addr)
- **Purpose:** Fixture local IPv4 address from iBFT.
- **Value:** `192.168.32.72`.
- **Integration role:** Core static-address input for generated NetworkManager/initrd connection profile.
- **Risk/study note:** Must align with prefix/subnet fields; otherwise parser/validator behavior may change test outcome.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/mac](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/mac)
- **Purpose:** Fixture link-layer identity for NIC matching.
- **Value:** `00:33:21:98:b9:f0`.
- **Integration role:** Lets generator bind config to expected device in early boot.
- **Risk/study note:** Non-random fixture MAC improves reproducibility; malformed MAC would test different validation path.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/origin](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/origin)
- **Purpose:** Encodes source/origin metadata for this iBFT NIC record.
- **Value:** `1` (numeric flag; exact enum meaning not visible in this snippet).
- **Integration role:** Parser may use it to decide trust/activation logic for firmware-provided config.
- **Risk/study note:** Semantic meaning should be verified against nm-initrd-generator/iBFT enum docs before changing.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/prefix-len](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/prefix-len)
- **Purpose:** CIDR prefix length fixture.
- **Value:** `22`.
- **Integration role:** Alternative subnet encoding alongside `subnet-mask`; parser behavior may reconcile or prefer one.
- **Risk/study note:** Dual representation can expose precedence bugs if `prefix-len` and mask disagree.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/primary-dns](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/primary-dns)
- **Purpose:** Valid first DNS server in bad-secondary-DNS test case.
- **Value:** `10.16.255.2`.
- **Integration role:** Baseline resolver input; expected to be retained even when secondary DNS is invalid.
- **Risk/study note:** Confirms parser supports partial DNS acceptance, not all-or-nothing failure.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/secondary-dns](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/secondary-dns)
- **Purpose:** Negative-test payload for malformed secondary DNS.
- **Value:** `blah.foo.bar.baz` (hostname-like string, not IPv4 numeric DNS literal expected in many iBFT parsers).
- **Integration role:** Likely central trigger for `sysfs-bad-dns2` behavior: ensure invalid DNS2 is ignored/rejected safely.
- **Risk/study note:** Key robustness point; parser must avoid crash, invalid config emission, or dropping valid DNS1 unintentionally.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/subnet-mask](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/subnet-mask)
- **Purpose:** Netmask-form subnet fixture.
- **Value:** `255.255.252.0` (equivalent to `/22`).
- **Integration role:** Works with `ip-addr`/`gateway`; also cross-checks consistency with `prefix-len`.
- **Risk/study note:** Good fixture for validating conversion logic between mask and prefix formats.

### [sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/vlan](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/firmware/ibft/ethernet0/vlan)
- **Purpose:** VLAN tag fixture for NIC.
- **Value:** `0` (effectively untagged/default).
- **Integration role:** Ensures test focuses on DNS parsing, not VLAN sub-interface generation.
- **Risk/study note:** If VLAN semantics change (`0` treated specially), it could unintentionally alter this test’s setup path.

