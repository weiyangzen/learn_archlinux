# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-vlan/firmware/acpi/tables/NBFT-qemu-vlans-incomplete

Source group: `group-004100-929912403e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-vlan/firmware/acpi/tables/NBFT-qemu-vlans-incomplete`

**Purpose**
- Binary ACPI NBFT fixture used by `nm-initrd-generator` tests for the VLAN edge case (`/initrd/nbft/vlan`).
- Exercises parsing of a partially populated/mixed NBFT dataset (base NIC + VLAN child records).

**Important symbols / configuration visible in blob**
- Starts with NBFT/ACPI table signature (`NBFT`).
- Contains firmware-identifying strings (e.g., `BOCHS BXPC`) and multiple GUID-like firmware path strings (`Fv(...)/FvFile(...)`).
- Includes NVMe-oF related strings:
  - NQNs (e.g., `nqn.2014-08.org.nvmexpress.discovery`, `...boot.poc:test-target`)
  - transport URI (`nvme+tcp://192.168.122.1:4420/`)
  - port `4420` repeated.
- File is opaque binary (`file` reports `data`), size `2200` bytes.

**Dependencies**
- Consumed indirectly by `nmi_nbft_reader_parse()` in test flow.
- Behavioral expectations are defined in `tests/test-nbft-reader.c` (not in this blob itself).
- NBFT decoding depends on NetworkManager NBFT reader path (and its underlying NBFT parsing stack).

**Integration role**
- Loaded from the test fixture sysfs-like path `tests/nbft-vlan/firmware/acpi/tables/`.
- In `test_read_nbft_vlan`, this fixture is expected to produce **4** NM connections:
  - HFI 1 wired static IPv4 (`192.168.122.158/24`, gw `192.168.122.1`)
  - HFI 2 wired parent with IPv4/IPv6 disabled
  - HFI 2 VLAN 11 with static IPv4 (`192.168.124.58/24`)
  - HFI 2 VLAN 12 with static IPv4 (`192.168.125.58/24`)
- Test also expects `hostname == NULL` for this dataset.

**Risks**
- Binary fixture is hard to review/change safely; intent is mostly externalized in assertions.
- Any byte-level edit can silently alter record offsets/semantics and break tests non-obviously.
- Coupling risk: parser/lib changes may reinterpret borderline “incomplete” records differently.

**Study notes**
- Treat this file as test input data, not source logic.
- To study/debug, triangulate:
  1. `test-nbft-reader.c` expected outputs,
  2. NBFT reader implementation behavior,
  3. `strings`/hex dump of this blob for record clues.

