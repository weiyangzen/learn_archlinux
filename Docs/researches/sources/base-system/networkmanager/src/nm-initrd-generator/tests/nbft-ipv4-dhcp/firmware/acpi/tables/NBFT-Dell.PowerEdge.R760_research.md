# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv4-dhcp/firmware/acpi/tables/NBFT-Dell.PowerEdge.R760

Source group: `group-004096-888b10bdd90c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `NBFT-Dell.PowerEdge.R760`

- **Purpose**
  - Binary ACPI NBFT fixture used by `test_read_nbft_ipv4_dhcp()` in `nm-initrd-generator` tests.
  - Exercises vendor firmware-style NBFT parsing (Dell PowerEdge R760 sample) for DHCP IPv4 path.

- **Important symbols / configuration visible in payload**
  - ACPI signature/header bytes start with `NBFT`; OEM strings include `DELL` / `PE_SC3`.
  - Visible identifiers:  
    - `nqn.1988-11.com.dell:PowerEdge.R760.1234567`  
    - `nqn.1988-11.com.dell:powerstore:...` (repeated)  
    - `nvme+tcp://100.71.103.50:8009/`  
    - `nqn.2014-08.org.nvmexpress.discovery`
  - HFI MAC bytes include `B0 26 28 E8 7C 0E` (matches test expectation `b0:26:28:e8:7c:0e`).

- **Dependencies**
  - Parsed via `nmi_nbft_reader_parse()` -> `libnvme` (`nvme_nbft_read`, `nvme_nbft_free`).
  - Included only when build/test NBFT support is enabled (`WITH_NBFT`, `enable_nbft`).

- **Integration role**
  - Lives in `tests/nbft-ipv4-dhcp/firmware/acpi/tables/`.
  - In `test_read_nbft_ipv4_dhcp()`, contributes one connection expected to be:
    - Wired connection with firmware autoconnect priority.
    - IPv4 method `auto` (DHCP).
    - IPv6 method `disabled`.

- **Risks**
  - Binary fixture is opaque; semantic intent depends on `libnvme` struct decoding, so library behavior changes can shift outcomes.
  - Contains richer NVMe/NQN discovery data that current parser mostly ignores (network profile generation may not reflect all table intent).

- **Study notes**
  - Useful as a real-world vendor sample to validate parser robustness beyond synthetic QEMU-style fixtures.


### FILE: `NBFT-dhcp-ipv4`

- **Purpose**
  - Synthetic/virtualized NBFT DHCP IPv4 fixture paired with the Dell sample in the same test directory.
  - Validates baseline DHCP interpretation for one HFI.

- **Important symbols / configuration visible in payload**
  - ACPI signature/header bytes start with `NBFT`; OEM strings include `BOCHS BXPC`.
  - Visible identifiers:
    - `nqn.2014-08.org.nvmexpress:uuid:a1b759e3-...`
    - Hostname-like string `nvmeof-sles`
    - `nqn.2022-12.org.nvmexpress.boot.poc:bremer.vagrant-nvmet.subsys02`
    - `nvme+tcp://192.168.49.10:4420/`
    - `nqn.2014-08.org.nvmexpress.discovery`
  - HFI MAC bytes include `52 54 00 B8 19 B9` (matches test expectation `52:54:00:b8:19:b9`).

- **Dependencies**
  - Same NBFT reader path (`nmi_nbft_reader_parse`) and `libnvme` dynamic loading.
  - Test target is built/run only with NBFT enabled.

- **Integration role**
  - Consumed by `test_read_nbft_ipv4_dhcp()`, which expects:
    - Connection for `52:54:00:b8:19:b9`.
    - IPv4 `auto`, IPv6 `disabled`.
  - Also helps satisfy `hostname != NULL` assertion for this directory run (string `nvmeof-sles` is present).

- **Risks**
  - Payload includes concrete IPv4 fields (e.g., `192.168.49.x`) while test still expects DHCP; parser behavior depends on DHCP indicators (`dhcp_override`, `ip_origin==3`, DHCP server field) rather than only address presence.
  - Directory iteration order is not explicitly sorted in parser; hostname assignment can be “last non-empty host_name seen.”

- **Study notes**
  - Good fixture for understanding `hfi_is_dhcp()` precedence over static-looking address fields in NBFT HFIs.

