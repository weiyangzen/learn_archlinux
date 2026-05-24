# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/class/net/eth0/address

Source group: `group-004105-8ac1aa819e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-dns2/class/net/eth0/address`

- **Purpose**
  - Provides the mock sysfs NIC MAC address (`00:33:21:98:b9:f0`) for the `sysfs-bad-dns2` iBFT fixture used by `nm-initrd-generator` tests.

- **Important symbols/configuration**
  - Value is a single MAC string for `eth0`.
  - It matches the same MAC used in sibling fixture file `firmware/ibft/ethernet0/mac`, keeping NIC identity consistent inside this test dataset.

- **Dependencies**
  - Consumed indirectly by `nmi_ibft_read(sysfs_dir)` and lookup flow in `read_connection(...)` (`test-ibft-reader.c`), which looks up NIC data by expected MAC (`"00:33:21:98:b9:f0"` in bad-address tests).
  - The `sysfs-bad-dns2` case is registered in `test-ibft-reader.c` as `/initrd/ibft/bad-dns2-read`, routed to `test_read_ibft_bad_address`.

- **Integration role**
  - Acts as identity glue between mock `/class/net/.../address` and iBFT NIC records so the parser reaches the intended failure point (invalid `secondary-dns` in this fixture), rather than failing earlier due to NIC mismatch.

- **Risks**
  - If this MAC diverges from expected test MAC or iBFT `ethernet0/mac`, the test may fail for the wrong reason (NIC not found / null connection), reducing diagnostic value.
  - Format drift (case/separators) could affect strict matching behavior in parser/test utilities.

- **Study notes**
  - In all related negative fixtures (`sysfs-bad-ipaddr`, `bad-gateway`, `bad-dns1`, `bad-dns2`), this address is intentionally identical; only one malformed network field varies per fixture. This isolates parser error handling per field.

