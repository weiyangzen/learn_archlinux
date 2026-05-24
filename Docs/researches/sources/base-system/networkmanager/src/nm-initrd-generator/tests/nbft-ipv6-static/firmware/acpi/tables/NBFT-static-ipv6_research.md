# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv6-static/firmware/acpi/tables/NBFT-static-ipv6

Source group: `group-004099-ced0097c991f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv6-static/firmware/acpi/tables/NBFT-static-ipv6`

### Purpose
Binary ACPI **NBFT** test fixture used by `nm-initrd-generator` tests for the **static IPv6** boot-network path.  
It provides a realistic firmware table payload for parser/integration validation rather than a hand-written text fixture.

### Important symbols / configuration (observable in blob)
- Signature prefix: `NBFT` (NVMe Boot Firmware Table format).
- Embedded firmware-volume references:
  - `Fv(7CB8BDC9-F8EB-4F34-AAEA-3EE4AF6516A1)`
  - `FvFile(EB487413-0480-4C92-9F17-D19482D325D5)`
- NVMe/NBFT-related strings:
  - `nqn.2014-08.org.nvmexpress:uuid:70b1e81e-4ceb-4f86-b709-57d1079e201a`
  - `nqn.2022-12.de.suse.mwilck:zeus.vagrant-nvmet.subsys04`
  - Host-ish label: `nvmepoc-sles15-sp5`
  - Port-like string: `4420`
- Payload is raw/binary; field-level meaning is only partially visible from strings.

### Dependencies
- Consumed by NetworkManager test harness under `nm-initrd-generator/tests/...`.
- Implies dependency on NBFT parsing code paths in NetworkManager and expected output assertions in nearby test files.
- Depends on ACPI/NBFT struct layout compatibility (endianness, offsets, lengths).

### Integration role
- Serves as input fixture to verify that initrd network autoconfiguration can be derived from firmware NBFT data for an IPv6 static scenario.
- Likely paired with expected config output in the same test directory (not shown here).

### Risks / fragility
- Opaque binary fixture is hard to review and easy to break silently if parser assumptions change.
- If regenerated with different toolchain/firmware versions, byte-level drift may invalidate tests without obvious semantic change.
- Spec evolution (NBFT revision changes) can make this fixture outdated while still “looking valid.”

### Study notes
- Treat as authoritative sample data, not editable source.
- For deeper analysis: use `strings`, `hexdump -C`, and NBFT spec side-by-side; avoid ad-hoc binary edits.
- When tests fail, compare parsed semantic fields (transport, NQN, addressing) instead of only raw byte diffs.

