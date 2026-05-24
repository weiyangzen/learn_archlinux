# Research: sources/virtualization-containers/qemu/tests/qtest/tpm-tis-device-swtpm-test.c

Source group: `group-036895-ec852a8c9dfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/tmp105-test.c`
- **Purpose:** QTest for TMP105 I2C temperature sensor behavior through both QMP (`qom-get/set temperature`) and I2C register views.
- **Key symbols/config:** `TMP105_TEST_ID`, `TMP105_TEST_ADDR`, `TMP105_PRECISION`, `send_and_receive()`, register constants from `tmp105_regs.h`.
- **Dependencies:** `libqtest-single`, `libqos/qgraph`, `libqos/i2c`, QMP `qom-get/qom-set`.
- **Integration role:** Registers a libqos node (`tmp105`) and a `"tx-rx"` test path validating value quantization, config bits, and threshold register masking.
- **Risks:** Precision checks rely on rounding assumptions (`1000/16` mC); hard-coded expected register encodings may break if device encoding rules change.
- **Study notes:** Good reference for dual-plane validation (property API vs device register protocol).

## `sources/virtualization-containers/qemu/tests/qtest/tpm-crb-swtpm-test.c`
- **Purpose:** Thin wrapper tests for TPM CRB using external `swtpm`, including migration.
- **Key symbols/config:** `TestState` paths/URI, `tpm_crb_swtpm_test()`, `tpm_crb_swtpm_migration_test()`.
- **Dependencies:** `tpm-tests.h` helpers, `tpm_util_crb_transfer`, GLib temp dirs.
- **Integration role:** Binds common swtpm test framework to `ifmodel="tpm-crb"`.
- **Risks:** External binary/runtime dependency (`swtpm`) and filesystem/socket setup.
- **Study notes:** Mostly orchestration; core protocol checks live in shared TPM utility code.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-crb-test.c`
- **Purpose:** Direct CRB MMIO protocol/state-machine test with in-process minimal TPM emulator.
- **Key symbols/config:** `TPM_CMD`, CRB register offsets (`A_CRB_*`), `FIELD_EX32` checks, locality acquire/release flow.
- **Dependencies:** `hw/acpi/tpm.h`, `tpm-emu.h`, `libqtest-single`, GLib thread/sync.
- **Integration role:** Verifies CRB interface identity bits, command buffer flow, start polling, response header, idle transitions.
- **Risks:** Poll loops/timeouts are timing-sensitive; assumes fixed response semantics from emulator; relies on strict CRB bitfield values.
- **Study notes:** Best file for CRB register contract expectations from guest perspective.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-emu.c`
- **Purpose:** Minimal fake TPM backend serving control/data channels for TPM tests.
- **Key symbols/config:** `tpm_emu_ctrl_thread`, `tpm_emu_tpm_thread`, `tpm_emu_test_wait_cond`, protocol cmds (`CMD_*`), endian conversions.
- **Dependencies:** `QIOChannelSocket`, `backends/tpm/tpm_ioctl.h`, `tpm-emu.h`, qtest abort handlers.
- **Integration role:** Emulates just enough of swtpm/PTM control + TPM response to drive CRB/TIS front-end tests deterministically.
- **Risks:** Concurrent thread lifecycle and fd handoff complexity; assert-heavy behavior (hard fail on protocol drift); limited TPM feature coverage.
- **Study notes:** Understand control channel first (`CMD_SET_DATAFD`, `CMD_INIT`, `CMD_SHUTDOWN`) then data thread behavior.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-emu.h`
- **Purpose:** Shared declarations/types for minimal TPM emulator.
- **Key symbols/config:** `struct tpm_hdr`, `TPMTestState`, TPM v1.2/v2 constants, helper prototypes.
- **Dependencies:** sockets/io headers, `system/tpm.h`, `libqtest`.
- **Integration role:** Contract between test binaries and emulator implementation.
- **Risks:** Packed header and endian assumptions are critical.
- **Study notes:** `TPMTestState` fields explain synchronization/ownership model used across TPM tests.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tests.c`
- **Purpose:** Common high-level swtpm test flows (single-run + migration) reused by CRB/TIS wrappers.
- **Key symbols/config:** `tpm_test_swtpm_skip`, `tpm_test_swtpm_test`, `tpm_test_swtpm_migration_test`, static expected PCR read blob.
- **Dependencies:** `tpm-util.*`, qtest lifecycle APIs, GLib process management.
- **Integration role:** Normalizes startup, command sequence (`startup`, `pcrextend`, `pcrread`), migration verification.
- **Risks:** Hard-coded expected digest blob couples tests to deterministic backend state.
- **Study notes:** Central place for shared TPM functional scenario definitions.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tests.h`
- **Purpose:** Public prototypes for shared swtpm test routines.
- **Key symbols/config:** `tpm_test_swtpm_test`, `tpm_test_swtpm_migration_test`.
- **Dependencies:** `tpm-util.h` (`tx_func`).
- **Integration role:** Adapter layer for interface-specific wrappers.
- **Risks:** Minimal; interface stability point.
- **Study notes:** Use to trace who reuses shared TPM flows.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-device-swtpm-test.c`
- **Purpose:** swtpm + migration tests for `tpm-tis-device` (sysbus on ARM virt).
- **Key symbols/config:** `tpm_tis_base_addr = 0xc000000`, `MACHINE_OPTIONS`.
- **Dependencies:** `tpm-tests.h`, `tpm-tis-util.h`.
- **Integration role:** Reuses common swtpm paths with TIS transfer function and machine-specific args.
- **Risks:** Machine/bus config specificity; external swtpm dependency.
- **Study notes:** Compare with ISA TIS swtpm wrapper to see only model/machine differences.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-device-test.c`
- **Purpose:** In-process emulator tests for sysbus `tpm-tis-device` behavior.
- **Key symbols/config:** global `tpm_tis_base_addr=0xc000000`, test registration for locality/access/transmit cases.
- **Dependencies:** `tpm-emu`, `tpm-tis-util`, qtest single.
- **Integration role:** Boots ARM virt machine with `tpm-tis-device` and reuses shared TIS test logic.
- **Risks:** Depends on platform address placement assumptions.
- **Study notes:** Example of reusing one test suite across transport/form factors via base-address indirection.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-i2c-test.c`
- **Purpose:** Comprehensive TPM TIS-over-I2C behavioral tests (locality, access arbitration, checksum, transmit path).
- **Key symbols/config:** `I2C_SLAVE_ADDR 0x2e`, `I2C_DEV_BUS_NUM 10`, locality cache `cur_locty`, many `TPM_I2C_REG_*` assertions.
- **Dependencies:** `qtest_aspeed.h` I2C helpers, `tpm-emu`, ACPI TPM register defs.
- **Integration role:** Extends TIS validation to I2C front-end semantics and register access width quirks.
- **Risks:** Long stateful sequences are brittle; hard-coded checksum (`0x6733`) and timing loops may fail on behavior changes.
- **Study notes:** Mirrors logic in `tpm-tis-util.c` but with I2C locality selection/register indirection.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-swtpm-test.c`
- **Purpose:** swtpm and migration tests for ISA `tpm-tis`.
- **Key symbols/config:** `tpm_tis_base_addr = TPM_TIS_ADDR_BASE`.
- **Dependencies:** `tpm-tests`, `tpm-tis-util`.
- **Integration role:** Interface wrapper binding shared swtpm scenarios to `ifmodel="tpm-tis"`.
- **Risks:** External swtpm and migration socket environment.
- **Study notes:** Complements `tpm-crb-swtpm-test.c` for alternate TPM host interface.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-test.c`
- **Purpose:** ISA TIS direct tests with local TPM emulator.
- **Key symbols/config:** registers `"/tpm-tis/test_*"` paths using shared util functions.
- **Dependencies:** `hw/acpi/tpm.h`, `tpm-emu`, `tpm-tis-util`.
- **Integration role:** Canonical TIS MMIO test entrypoint on default machine/device.
- **Risks:** Same timing and emulator-response assumptions as other TPM direct tests.
- **Study notes:** Baseline TIS harness; compare with sysbus/i2c variants for transport differences.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-util.c`
- **Purpose:** Shared TIS protocol tests/utilities (locality/access arbitration/transmit) used by ISA and sysbus test drivers.
- **Key symbols/config:** `TPM_CMD`, `tpm_tis_test_check_*`, `tpm_tis_transfer`.
- **Dependencies:** ACPI TPM register macros, qtest MMIO helpers, `TPMTestState`.
- **Integration role:** Encodes core TIS conformance checks once; wrappers only set machine/base address.
- **Risks:** Complex nested loops for seize/release logic are fragile; assumes specific status bit transitions.
- **Study notes:** Primary source for expected TIS locality arbitration behavior.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-tis-util.h`
- **Purpose:** Prototypes for shared TIS tests and transfer function.
- **Key symbols/config:** `tpm_tis_test_check_*`, `tpm_tis_transfer`.
- **Dependencies:** Implicit `QTestState` type from includes in users.
- **Integration role:** Interface between wrappers and shared TIS implementation.
- **Risks:** Header doesn’t include explicit type dependencies; relies on include order in C files.
- **Study notes:** Small but central for reuse topology.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-util.c`
- **Purpose:** TPM test utility library: CRB transfer primitive, command helpers, swtpm process control, migration helpers.
- **Key symbols/config:** `tpm_util_crb_transfer`, `tpm_util_startup/pcrextend/pcrread`, `tpm_util_swtpm_*`, `tpm_util_migration_start_qemu`.
- **Dependencies:** qtest/QMP, ACPI TPM regs, GLib process APIs, POSIX `kill`.
- **Integration role:** Common substrate used by CRB/TIS + swtpm test suites.
- **Risks:** Busy-loop wait patterns; forceful `SIGKILL`; cleanup assumes specific swtpm state files.
- **Study notes:** Read this before individual swtpm wrapper tests; it defines expected command-level behavior.

## `sources/virtualization-containers/qemu/tests/qtest/tpm-util.h`
- **Purpose:** TPM utility API and shared macros/types (`TIS_REG`, `tx_func`).
- **Key symbols/config:** extern `tpm_tis_base_addr`, function prototypes for swtpm/migration/transfer helpers.
- **Dependencies:** `io/channel-socket.h`.
- **Integration role:** Cross-file ABI for TPM qtests.
- **Risks:** Global `tpm_tis_base_addr` requires each transport test to set correctly.
- **Study notes:** `tx_func` abstraction is the key polymorphic hook across CRB/TIS paths.

## `sources/virtualization-containers/qemu/tests/qtest/tulip-test.c`
- **Purpose:** Regression-style test for Tulip 21143 large TX descriptor handling.
- **Key symbols/config:** `QTulip_pci`, `tulip_large_tx`, descriptor fields `TDES0_OWN`, `TDES1_BUF*`.
- **Dependencies:** libqos qgraph/pci, `hw/net/tulip.h`.
- **Integration role:** Builds PCI test node and performs memory descriptor setup + CSR writes to trigger transmit.
- **Risks:** Minimal post-condition checking (no explicit result assertion) limits bug-detection depth.
- **Study notes:** Useful template for descriptor-based NIC smoke tests.

## `sources/virtualization-containers/qemu/tests/qtest/ufs-test.c`
- **Purpose:** Large end-to-end qgraph test suite for UFS host controller: init, legacy+MCQ I/O, query ops, descriptors, write booster.
- **Key symbols/config:** `QUfs` state, `ufs_init/ufs_exit`, request builders (`ufs_send_scsi_command`, `ufs_send_query`), MCQ helpers, many constants (queue sizes, PRDT, timeouts).
- **Dependencies:** `block/ufs.h`, SCSI constants, libqos PCI/qgraph, guest allocator, bitmaps/endian helpers.
- **Integration role:** Exercises UFS controller register programming plus protocol transactions; validates both functional and feature-specific behaviors.
- **Risks:** High complexity and timing sensitivity; broad hard-coded expectations (descriptor sizes/values) may need updates with model evolution; many asserts can make triage noisy.
- **Study notes:** Start from `ufs_init()` state machine, then follow test cases by feature area (SCSI I/O, query flag/attr/desc, MCQ, WB).

## `sources/virtualization-containers/qemu/tests/qtest/usb-hcd-ehci-test.c`
- **Purpose:** Validates EHCI/UHCI companion port ownership and USB hotplug behavior on q35/ICH9 controllers.
- **Key symbols/config:** global controller handles (`uhci1..3`, `ehci1`), `pci_ehci_config()` handoff write to `0x60`.
- **Dependencies:** libqtest-single, libqos USB/PCI helpers, UHCI/EHCI register defs.
- **Integration role:** Checks pre/post handoff port status and hotplug visibility.
- **Risks:** Register bit expectations are chipset-specific; device availability-gated.
- **Study notes:** Good reference for companion-controller port routing tests.

## `sources/virtualization-containers/qemu/tests/qtest/usb-hcd-ohci-test.c`
- **Purpose:** Minimal OHCI PCI hotplug smoke test via qgraph node.
- **Key symbols/config:** `QOHCI_PCI`, `test_ohci_hotplug`, node options with `id=ohci`.
- **Dependencies:** libqos USB/qgraph/pci.
- **Integration role:** Adds `pci-ohci` driver node and hotplug test case.
- **Risks:** `ohci_pci_create` does not initialize `QPCIDevice`; relies on framework behavior, worth double-checking for implicit init path.
- **Study notes:** Very small coverage surface; mostly infrastructure plumbing.

## `sources/virtualization-containers/qemu/tests/qtest/usb-hcd-uhci-test.c`
- **Purpose:** UHCI port presence and hotplug tests (plus optional usb-storage add/del).
- **Key symbols/config:** `test_port`, `test_uhci_hotplug`, arch-conditional boot (`pc` or `spapr`).
- **Dependencies:** libqtest-single, libqos USB + machine boot helpers, UHCI regs.
- **Integration role:** Confirms controller/device behavior across supported architectures.
- **Risks:** Architecture gating exits with failure on unsupported arch; potential portability friction in broad CI.
- **Study notes:** Shows mixed functional+QMP device lifecycle checks.

## `sources/virtualization-containers/qemu/tests/qtest/usb-hcd-xhci-test.c`
- **Purpose:** xHCI hotplug smoke tests, including optional `usb-uas` and `usb-ccid`.
- **Key symbols/config:** `test_xhci_hotplug`, `test_usb_uas_hotplug`, `test_usb_ccid_hotplug`.
- **Dependencies:** libqtest-single, libqos USB hotplug helpers.
- **Integration role:** Verifies add/del path stability for representative xHCI child devices.
- **Risks:** No deep functional validation after add; mostly crash/regression guard.
- **Study notes:** Contains explicit TODO for future UAS bus-rescan validation.

## `sources/virtualization-containers/qemu/tests/qtest/vhost-user-blk-test.c`
- **Purpose:** Extensive vhost-user-blk(-pci) virtio data path and feature tests (basic I/O, indirect, event idx, hotplug, multiqueue, invalid commands).
- **Key symbols/config:** `virtio_blk_request`, endian fix helpers, `test_invalid_discard_write_zeroes`, storage-daemon orchestration (`start_vhost_user_blk`), env var `QTEST_QEMU_STORAGE_DAEMON_BINARY`.
- **Dependencies:** libqos virtio/vhost-user-blk, QMP hotplug helpers, external `qemu-storage-daemon`.
- **Integration role:** Couples frontend virtio queue behavior with real vhost-user backend exports and validates protocol-level statuses.
- **Risks:** Heavy environment/process/socket dependence; async timing races; manual fork/kill lifecycle can be brittle.
- **Study notes:** Good blueprint for integration tests that spin external backend daemons from qtests.

## `sources/virtualization-containers/qemu/tests/qtest/vhost-user-test.c`
- **Purpose:** In-process fake vhost-user backend server validating handshake, memory sharing, reconnect, migration logging, and multiqueue for net/gpio/scmi devices.
- **Key symbols/config:** `TestServer`, `VhostUserMsg`, `chr_read()` request dispatcher, setup variants (`memfile`, `memfd`, `shm`, reconnect/failure/mismatch), per-device ops (`g_vu_*_ops`).
- **Dependencies:** qemu chardev internals, qtest/QMP, GLib main loop/threads, virtio/vhost header structs.
- **Integration role:** Acts as protocol stub backend to assert frontend behavior under many session scenarios.
- **Risks:** Very stateful threaded code; subtle synchronization/race hazards; partial protocol emulation may miss real backend edge cases.
- **Study notes:** Central file for understanding QEMU’s expected vhost-user control-plane sequencing.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-9p-test.c`
- **Purpose:** Broad virtio-9p test suite for synthetic and local backends: config, walk/readdir semantics, I/O, flush cancellation, create/unlink/link/symlink behaviors.
- **Key symbols/config:** macro wrappers (`twalk`, `tattach`, etc.), `is_same_qid`, split readdir helpers, local-driver setup/cleanup hooks.
- **Dependencies:** `libqos/virtio-9p-client.h`, host filesystem syscalls/stat, qgraph test registration.
- **Integration role:** Verifies protocol semantics and backend effects, including filesystem-side assertions for `local` driver.
- **Risks:** Local backend tests depend on host FS behavior/permissions; protocol assumptions tied to specific 9p server semantics.
- **Study notes:** Strong semantic coverage; useful as reference for 9p request/response patterns and expected errno cases.

## `sources/virtualization-containers/qemu/tests/qtest/virtio-balloon-test.c`
- **Purpose:** Targeted regression/smoke tests for virtio-balloon: oss-fuzz reproducer and guest-stats QOM shape.
- **Key symbols/config:** `oss_fuzz_71649()`, `query_stats()`, `VIRTIO_BALLOON_S_NR`.
- **Dependencies:** `libqtest`, virtio balloon kernel header constants, QMP QOM access.
- **Integration role:** Guards against known crash and validates stats schema cardinality.
- **Risks:** `assert(qdict_size(stats) == VIRTIO_BALLOON_S_NR)` is strict against schema expansion.
- **Study notes:** Small but high-value regression check style (bug ID anchored).

