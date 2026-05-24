# Research: sources/virtualization-containers/qemu/tests/qtest/xlnx-versal-trng-test.c

Source group: `group-036896-103b325d4d9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-blk-test.c`
- **Purpose**: End-to-end qtest/libqos validation of virtio-blk behavior across request layouts, features, interrupts, resize, and PCI hotplug/error paths.
- **Important symbols/config**: `TEST_IMAGE_SIZE`, `QVIRTIO_BLK_TIMEOUT_US`, `QVirtioBlkReq`; request builders `virtio_blk_request()`, endian fixups `virtio_blk_fix_request()` / `virtio_blk_fix_dwz_hdr()`.
- **Key coverage**: `basic` read/write, `WRITE_ZEROES`, `DISCARD`, `ANY_LAYOUT`; `indirect` descriptors; `config` and `resize` via QMP `block_resize`; MSI-X (`msix`), used-event idx notification behavior (`idx`), nonexistent virtqueue register write (`test_nonexistent_virtqueue`), PCI hotplug.
- **Dependencies**: libqtest singletons, libqos virtio queue APIs, Linux virtio blk/pci headers, QMP device/block commands.
- **Integration role**: Regression guard for virtio-blk dataplane/control-plane interactions and PCI transport edge cases.
- **Risks/notes**: Many tests are feature-gated and platform-sensitive (MSI quirks, hotplug bus support); heavy reliance on descriptor offsets and status-byte layout means structure changes can silently break tests.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-ccw-test.c`
- **Purpose**: Minimal smoke tests for virtio-ccw devices until fuller libqos channel support exists.
- **Important symbols/config**: simple `*_nop` initializers and hotplug helpers; runtime gating with `qtest_has_device()`.
- **Key coverage**: Initialization of `virtio-serial-ccw`, `virtio-rng-ccw`, `virtio-scsi-ccw`; hotplug for serial port and `scsi-hd`.
- **Dependencies**: qtest init/QMP add-del, glib test harness.
- **Integration role**: Ensures ccw devices can be instantiated and basic hotplug lifecycle works.
- **Risks/notes**: Limited functional depth by design; mostly catches startup/hotplug regressions, not I/O correctness.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-iommu-test.c`
- **Purpose**: Protocol-level conformance tests for virtio-iommu config and request queue semantics.
- **Important symbols/config**: `QVIRTIO_IOMMU_TIMEOUT_US`; helpers `send_attach_detach()`, `send_map()`, `send_unmap()`, `read_tail_status()`.
- **Key coverage**: PCI config fields (input/domain ranges, bypass), attach/detach domain transitions, map/unmap validity and overlap/range errors, spec-documented unmap scenarios.
- **Dependencies**: libqos virtio-iommu object (`QVirtioIOMMU` with prebuilt `vq`), virtio-iommu request/response structs/status codes.
- **Integration role**: Verifies device-side state machine and status-code correctness for IOVA management.
- **Risks/notes**: Global allocator pointer (`alloc`) and direct little-endian encoding assumptions; test correctness tied closely to spec semantics.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-net-failover.c`
- **Purpose**: Extensive failover-net behavior testing: pairing rules, visibility switching, hotplug orderings, migration and cancellation flows.
- **Important symbols/config**: `VIRTIO_NET_F_STANDBY`, ACPI PCI hot-unplug I/O ports, `BASE_MACHINE` root-port topology, MAC constants.
- **Key coverage**: Invalid parameter errors (`id`, hotpluggable bus), standby/primary presence checks (`check_one_card`), negotiated event handling (`FAILOVER_NEGOTIATED`), guest feature-on/off behavior, multi-stage hotplug, migration states (`wait-unplug`, `active`, `completed`, `cancelling`, `cancelled`), multi-pair migration.
- **Dependencies**: qtest QMP/event APIs, libqos PCI/virtio init, migration utilities, query-pci tree traversal helpers.
- **Integration role**: High-value integration guard for orchestration between net failover logic, hotplug ACPI signaling, and migration state machine.
- **Risks/notes**: Timing/polling heavy; some tests intentionally document suspected behavior bug (`test_hotplug_2_reverse` comment). Non-Windows gated due to exec migration transport.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-net-test.c`
- **Purpose**: Functional virtio-net queue tests (TX/RX, stop/cont buffering, announce-self) plus large descriptor chain stress and PCI hotplug.
- **Important symbols/config**: `QVIRTIO_NET_TIMEOUT_US`, `VNET_HDR_SIZE`; socketpair-backed backend setup in `virtio_net_test_setup()`.
- **Key coverage**: RX path (`rx_test`), TX path (`tx_test`), packet delivery across VM stop/cont, RARP emission/termination via `announce-self`, oversized TX request composition in `large_tx`.
- **Dependencies**: libqos virtio-net queues, host socket I/O (`recv`, `iov_send`), QMP control commands.
- **Integration role**: Exercises frontend/backend packet path and control-plane packet announcements.
- **Risks/notes**: Unix socket-dependent tests are disabled on Windows; large_tx intentionally uses repeated descriptors to bypass single-buffer limits and may be sensitive to queue semantics changes.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-rng-test.c`
- **Purpose**: Basic PCI hotplug lifecycle test for virtio-rng.
- **Important symbols/config**: `PCI_SLOT_HP`; architecture-conditional unplug via ACPI path.
- **Dependencies**: libqos graph test registration, QMP device add/del helpers.
- **Integration role**: Smoke coverage for rng device hotplug support.
- **Risks/notes**: No entropy/data-path validation; only lifecycle checks.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-scsi-test.c`
- **Purpose**: Virtio-scsi command-path and edge-case tests including SCSI sense validation, block-size behavior, CD-ROM protections, and iothread/error paths.
- **Important symbols/config**: `QVirtioSCSIQueues`, `virtio_scsi_do_command()`, `QVIRTIO_SCSI_TIMEOUT_US`, multiple `virtio_scsi_setup*` command-line builders.
- **Key coverage**: Queue init and TUR unit-attention clearing; unaligned `WRITE SAME`; large-LBA `UNMAP`; write-protect sense on `scsi-cd`; iothread attach via `blockdev-add`; virtqueue corruption triggering `virtio_error()` and reset recovery.
- **Dependencies**: virtio-scsi headers/structures, libqos queues, qemu-img helper (`have_qemu_img`, `mkqcow2`) for overlay test.
- **Integration role**: Validates command transport and storage backend interactions under realistic/scary edge conditions.
- **Risks/notes**: Uses fixed target/lun conventions; some tests depend on external tooling (`qemu-img`) and skip accordingly.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-serial-test.c`
- **Purpose**: Initialization smoke and hotplug for virtio-serial graph node.
- **Important symbols/config**: `virtio_serial_nop`, `serial_hotplug`; `before_cmd_line` variants for console vs serialport.
- **Dependencies**: libqos virtio-serial graph integration, qtest QMP add/del.
- **Integration role**: Ensures basic graph wiring and port hotplug paths remain functional.
- **Risks/notes**: Explicitly non-functional beyond init/hotplug.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-test.c`
- **Purpose**: Minimal “virtio core node exists” sanity test.
- **Important symbols/config**: single `nop` test on graph node `"virtio"`.
- **Dependencies**: libqos qgraph registration.
- **Integration role**: Baseline smoke for generic virtio test graph plumbing.
- **Risks/notes**: No behavioral assertions.

## `sources/virtualization-containers/qemu/tests/qtest/vmcoreinfo-test.c`
- **Purpose**: Validate fw_cfg vmcoreinfo file read/write semantics with `-device vmcoreinfo`.
- **Important symbols/config**: `FWCfgVMCoreInfo`, `FW_CFG_VMCOREINFO_FILENAME`, endian conversions (`le16_to_cpu`, etc.), x86-only gating.
- **Key coverage**: Reads host format, writes guest format/size/paddr, re-reads and asserts round-trip integrity.
- **Dependencies**: pc boot/fw_cfg libqos helpers, vmcoreinfo header constants.
- **Integration role**: Guards crashdump metadata plumbing between guest-visible fw_cfg and device implementation.
- **Risks/notes**: Architecture-limited; verifies basic fields only, not downstream crash consumer behavior.

## `sources/virtualization-containers/qemu/tests/qtest/vmgenid-test.c`
- **Purpose**: Validate VM Generation ID propagation in ACPI memory and QMP monitor API.
- **Important symbols/config**: `VGID_GUID`, `VMGENID_GUID_OFFSET`, ACPI table parsing (`acpi_find_vgia`), `GUID_CMD(...)` VM args.
- **Key coverage**: Fixed GUID set/read from guest memory; `guid=auto` non-null generation; `query-vm-generation-id` consistency.
- **Dependencies**: boot-sector/acpi-utils helpers, qemu UUID parsing/endianness swap, monitor QMP.
- **Integration role**: Cross-checks firmware table generation and management interface visibility.
- **Risks/notes**: Relies on ACPI AML/table layout assumptions and boot-sector harness; accel availability gated (KVM/TCG).

## `sources/virtualization-containers/qemu/tests/qtest/vmxnet3-test.c`
- **Purpose**: Registers a libqos driver node for vmxnet3 PCI device (graph infrastructure, not functional packet tests).
- **Important symbols/config**: `QVmxnet3` object with `pci-device` interface; node consumes `"pci-bus"` and produces `"pci-device"` at addr `04.0`.
- **Dependencies**: libqos graph/node APIs, PCI device init.
- **Integration role**: Enables other qgraph-based tests to instantiate vmxnet3 device through standardized interfaces.
- **Risks/notes**: No runtime behavior assertions; mostly plumbing.

## `sources/virtualization-containers/qemu/tests/qtest/vnc-display-test.c`
- **Purpose**: Validate VNC handshake/session metadata exposure through GTK-VNC client integration.
- **Important symbols/config**: `Test` struct with `QTestState`, `VncConnection`, `GMainLoop`; signal handlers for error/auth failure and `vnc-initialized`.
- **Key coverage**: Creates VNC client socket via `qtest_qmp_add_client`, checks VNC name equals `QEMU (vnc-test)`.
- **Dependencies**: gio/glib mainloop, `gvnc` library, qemu socketpair helper.
- **Integration role**: End-to-end display stack sanity from QEMU VNC server to external VNC client.
- **Risks/notes**: Skipped on Darwin (`Broken on Darwin`); async signal/mainloop sequencing can be environment-sensitive.

## `sources/virtualization-containers/qemu/tests/qtest/wdt_ib700-test.c`
- **Purpose**: Emulated IB700 watchdog behavior tests across configured watchdog actions.
- **Important symbols/config**: `ib700_program_and_wait()` programs/pings/disables/re-enables via I/O ports `0x443`/`0x441`; virtual time via `qtest_clock_step`.
- **Key coverage**: Validates emitted `WATCHDOG` event action for `pause/reset/none`; checks resulting VM events (`STOP`, `RESET`, `SHUTDOWN` with `-no-reboot`).
- **Dependencies**: qtest clock/event/QMP status APIs, IOAPIC irq intercept.
- **Integration role**: Verifies watchdog timer model and action routing into VM lifecycle events.
- **Risks/notes**: Timing logic depends on virtual clock stepping assumptions; small changes in watchdog model timing may require updates.

## `sources/virtualization-containers/qemu/tests/qtest/xlnx-can-test.c`
- **Purpose**: Register-level functional tests for Xilinx ZynqMP CAN controller in bus/loopback/filter/sleep/snoop modes.
- **Important symbols/config**: CAN0/1 base addresses and register offsets, mode/status/ISR bit masks; helper flow `send_data`/`read_data`/`match_rx_tx_data`.
- **Key coverage**: Inter-controller bus transfer, internal loopback, acceptance filters, sleep wake-up on bus traffic, snoop reception.
- **Dependencies**: `-machine xlnx-zcu102`, `-object can-bus` wiring, direct MMIO via qtest read/write.
- **Integration role**: Device-model regression coverage for mode transitions and RX/TX datapath correctness.
- **Risks/notes**: Tests assume exact register semantics and fixed timestamp behavior in RX DLC path.

## `sources/virtualization-containers/qemu/tests/qtest/xlnx-canfd-test.c`
- **Purpose**: Functional MMIO tests for Xilinx Versal CANFD controller with CAN and CAN-FD frames.
- **Important symbols/config**: Extensive CANFD register map, filter programming arrays (`arr_afmr`, `arr_afir`), FIFO status decoding, frame sizes (`CAN_FRAME_SIZE`, `CANFD_FRAME_SIZE`).
- **Key coverage**: Normal-mode CAN transfer, CANFD 64-byte transfer, loopback on both controllers; validates interrupt, FIFO state, and data match (with DLC mask handling).
- **Dependencies**: `-machine xlnx-versal-virt`, can-bus object, direct register IO.
- **Integration role**: Regression safety net for CANFD datapath, filtering, and mode setup.
- **Risks/notes**: Hard-coded random payload + deterministic register expectations; brittle if FIFO/index semantics evolve.

## `sources/virtualization-containers/qemu/tests/qtest/xlnx-versal-trng-test.c`
- **Purpose**: Comprehensive TRNG/PRNG model tests for Versal TRNG device: reseed/generate modes, personalization, deterministic forced PRNG, and injected fault events.
- **Important symbols/config**: TRNG register map/macros, `TRNG_FAILED` helper, fixed seeds/personalization arrays, test helpers (`trng_reseed`, `trng_generate`, `trng_collect`, status clear/check routines).
- **Key coverage**: Auto-gen vs one-shot behavior, PRNG reproducibility, TRNG non-reproducibility, personalization effect, `forced-prng` qom property determinism, `fips-fault-events` status signaling.
- **Dependencies**: single-qtest lifecycle (`qtest_start/end`), QMP `qom-set`, MMIO reads/writes.
- **Integration role**: Strong behavioral validation for entropy device control/status contract and internal state transitions.
- **Risks/notes**: Sensitive to queue depth/status semantics and event clear logic; global-start test pattern means failures can cascade within one VM instance.

