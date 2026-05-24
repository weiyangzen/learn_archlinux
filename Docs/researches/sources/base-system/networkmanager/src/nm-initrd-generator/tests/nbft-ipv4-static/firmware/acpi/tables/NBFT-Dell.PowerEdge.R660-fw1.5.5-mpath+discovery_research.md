# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/nbft-ipv4-static/firmware/acpi/tables/NBFT-Dell.PowerEdge.R660-fw1.5.5-mpath+discovery

Source group: `group-004097-18f8bb7cc6ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `NBFT-Dell.PowerEdge.R660-fw1.5.5-mpath+discovery`
- **Purpose**: Binary ACPI `NBFT` fixture representing a Dell PowerEdge R660 firmware table with complex NVMe-oF boot metadata (multipath + discovery). Used to validate `nm-initrd-generator` parsing for static IPv4 scenarios.
- **Important symbols/config**:
  - ACPI signature `NBFT`, OEM-like markers `DELL`, `PE_SC3`.
  - Firmware path string: `Fv(...)/FvFile(EB487413-...)`.
  - Host NQN: `nqn.2014-08.org.nvmexpress:uuid:4c4c4544-0044-4410-8030-b8c04f445833`.
  - Multiple subsystem NQNs including Dell PowerStore and NetApp-style identifiers.
  - Discovery endpoints include `nvme+tcp://172.18.240.70:8009/` and `nvme+tcp://172.18.230.70:8009/`.
  - Repeated records suggest many namespace/path descriptors across at least two controller groups.
- **Dependencies**:
  - NBFT binary layout support in NetworkManager initrd generator tests.
  - NVMe/TCP URI + NQN parsing logic.
  - Multipath grouping logic in the parser/test expectations.
- **Integration role**: High-coverage fixture for enterprise-style topologies (multiple targets, discovery controllers, repeated path entries) to prevent regressions in boot-time network/storage config synthesis.
- **Risks**:
  - Opaque binary fixture is hard to review/maintain.
  - Small parser changes can break tests if they depend on byte-exact offsets.
  - Vendor-specific combinations may mask generic parser assumptions.
- **Study notes**:
  - Best inspected with `strings`, `hexdump`, and NBFT structure decoder side-by-side with expected test outputs.
  - Map repeated `09 01 xx`-style entry blocks to parsed controller/namespace objects to verify multipath semantics.

### `NBFT-multi`
- **Purpose**: Synthetic multi-path/multi-controller NBFT fixture (`BOCHS BXPC` OEM markers), likely designed to test multi-endpoint parsing without vendor-specific Dell payload complexity.
- **Important symbols/config**:
  - Host NQN: `nqn.2014-08.org.nvmexpress:uuid:12345678-abcd-abcd-abcd-123456789012`.
  - Target NQN repeated across entries: `nqn.2014-08.org.nvmexpress.boot.poc:test-target`.
  - Two discovery URIs: `nvme+tcp://192.168.122.1:4420/` and `nvme+tcp://192.168.123.1:4420/`.
  - Multiple repeated target descriptors under different group IDs indicate path fan-out.
- **Dependencies**:
  - Parser support for multiple discovery controllers and multiple target references.
  - IPv4 static addressing interpretation in NBFT-related test harness.
- **Integration role**: Canonical “multi” fixture to verify deterministic handling of repeated targets across multiple transports/paths.
- **Risks**:
  - Repetition-heavy binary can hide subtle index/order dependencies.
  - If tests assert strict ordering, parser normalization changes may fail otherwise-correct behavior.
- **Study notes**:
  - Compare parsed output ordering against fixture record order.
  - Validate dedup vs. preserve behavior for repeated target NQN entries.

### `NBFT-rhpoc`
- **Purpose**: Minimal NBFT fixture for a Red Hat PoC-like scenario (name suggests RH proof-of-concept), likely single-path static IPv4 NVMe/TCP boot.
- **Important symbols/config**:
  - Host NQN: `nqn.2014-08.org.nvmexpress:uuid:f8131bac-cdef-4165-866b-5998c1e67890`.
  - Host label string: `host-vm`.
  - Single target NQN: `nqn.2014-08.org.nvmexpress:uuid:0c468c4d-a385-47e0-8299-6e95051277db`.
  - Port marker `4420` appears with one target record.
- **Dependencies**:
  - Base NBFT parser path (single host, single target, minimal records).
- **Integration role**: Smoke-level fixture ensuring simple NBFT records are parsed correctly before complex multipath cases.
- **Risks**:
  - Minimal coverage may not catch ordering/multipath bugs.
  - Truncated-looking excerpt means full binary context must be verified in-file.
- **Study notes**:
  - Use as baseline in differential debugging against `NBFT-multi` and Dell fixture to isolate complexity-induced failures.

### `NBFT-static-ipv4`
- **Purpose**: Static IPv4-focused NBFT fixture for a single NVMe/TCP boot target.
- **Important symbols/config**:
  - Host NQN: `nqn.2014-08.org.nvmexpress:uuid:a1b759e3-035d-4777-b3cc-1754b8b819b9`.
  - Host name string: `nvmeof-sles`.
  - Target NQN: `nqn.2022-12.org.nvmexpress.boot.poc:bremer.vagrant-nvmet.subsys02`.
  - Port `4420`, single target record pattern.
- **Dependencies**:
  - NBFT static IPv4 extraction path in initrd generator tests.
  - NVMe-oF boot target mapping into generated early-boot network config.
- **Integration role**: Core fixture for the `nbft-ipv4-static` test set; likely validates that static host/target details are emitted correctly with minimal topology complexity.
- **Risks**:
  - If parser assumes discovery-only workflows, direct static target entries may regress.
  - Binary fixture readability and maintainability remain low.
- **Study notes**:
  - Pair with expected test output to confirm how static IP metadata is translated.
  - Track differences from `NBFT-rhpoc` to understand distro/profile-specific naming and NQN conventions.

