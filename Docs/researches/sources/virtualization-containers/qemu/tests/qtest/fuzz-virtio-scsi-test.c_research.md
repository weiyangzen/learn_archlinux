# Research: sources/virtualization-containers/qemu/tests/qtest/fuzz-virtio-scsi-test.c

Source group: `group-036891-60d9dde6615e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/drive_del-test.c`
- **Purpose:** Regression coverage for block device lifecycle edge cases: `drive_add/del`, `blockdev-add`, `device_add/del`, reset interactions, and q35 bridge topologies.
- **Important symbols/config:** `look_for_drive0()`, `has_drive()`, `has_blockdev()`, `device_del(and_reset)`, arch-specific `qvirtio_get_dev_type()`, tests under `/drive_del/*` and `/device_del/*`.
- **Dependencies:** qtest/QMP/HMP (`qtest_qmp`, `qtest_hmp`), libqos virtio helpers, machine/device availability checks (`qtest_has_machine`, `qtest_has_device`).
- **Integration role:** Protects block/qdev reference handling and unplug cleanup semantics across CLI and QMP provisioning paths.
- **Risks:** Arch/bus-specific behavior, asynchronous unplug (`DEVICE_DELETED`) timing, and subtle differences between `-drive` and `blockdev-add` persistence can cause flaky or false assumptions.

## `sources/virtualization-containers/qemu/tests/qtest/ds1338-test.c`
- **Purpose:** Basic RTC sanity for DS1338 over I2C by validating date fields against host UTC time.
- **Important symbols/config:** `DS1338_ADDR`, `send_and_receive()`, BCD decode via `from_bcd()`, graph node `ds1338` with `address=0x68`.
- **Dependencies:** libqos I2C graph, `qemu/bcd.h`, host `gmtime()`.
- **Integration role:** Confirms I2C register mapping and time encoding path.
- **Risks:** Time-sensitive checks (day/month/year) can be brittle around date rollover.

## `sources/virtualization-containers/qemu/tests/qtest/e1000-test.c`
- **Purpose:** Registers qgraph driver nodes for multiple e1000 model variants; mostly construction/plumbing.
- **Important symbols/config:** `models[]` (`e1000*` variants), `e1000_create()`, `qos_node_consumes(... "pci-bus")`, fixed `addr=04.0`.
- **Dependencies:** libqos qgraph + PCI abstractions.
- **Integration role:** Provides reusable PCI-device producer node for other tests.
- **Risks:** No functional datapath assertions; mainly catches init/graph wiring regressions.

## `sources/virtualization-containers/qemu/tests/qtest/e1000e-test.c`
- **Purpose:** Functional TX/RX/hotplug tests for e1000e using descriptor rings and a socket backend.
- **Important symbols/config:** `e1000e_send_verify()`, `e1000e_receive_verify()`, `multiple_transfers` loop (4096 iterations), `data_test_init()` socketpair netdev injection.
- **Dependencies:** libqos `e1000e` helpers, PCI MSI checks, unix sockets/iovec.
- **Integration role:** Validates DMA descriptor handling, ISR signaling, backend packet I/O, and ACPI hot-unplug behavior.
- **Risks:** High-iteration test can be slow/flaky; skips buggy MSI platforms (coverage gap).

## `sources/virtualization-containers/qemu/tests/qtest/eepro100-test.c`
- **Purpose:** Registers libqos graph nodes for many eepro100/i8255x model names.
- **Important symbols/config:** `models[]` large set, `eepro100_create()`, PCI `addr=04.0`.
- **Dependencies:** libqos qgraph + PCI.
- **Integration role:** Model-availability/init smoke coverage and graph integration.
- **Risks:** No behavior checks beyond device object creation.

## `sources/virtualization-containers/qemu/tests/qtest/emc141x-test.c`
- **Purpose:** Validates EMC1414 temperature sensor via both QOM (`qom-get/set`) and I2C register reads.
- **Important symbols/config:** `EMC1414_TEST_ID`, `qmp_emc1414_get/set_temperature()`, `EMC141X_TEMP_*` register checks.
- **Dependencies:** libqtest-single QMP helpers, libqos I2C, sensor register header.
- **Integration role:** Ensures QOM property state and register-visible values stay consistent.
- **Risks:** Unit conventions in comments vs values should be interpreted carefully; test focuses only channel 0.

## `sources/virtualization-containers/qemu/tests/qtest/endianness-test.c`
- **Purpose:** Cross-arch ISA access endianness verification for byte/word/dword IO/MMIO paths.
- **Important symbols/config:** `TestCase` table (arch/machine/isa_base/bswap/superio), wrappers `isa_in*/isa_out*`, three patterns: normal/split/combine.
- **Dependencies:** `pc-testdev`, per-machine availability, `bswap16/32`.
- **Integration role:** Guards ISA bus byte-lane mapping and endian conversion correctness across emulated platforms.
- **Risks:** Coverage depends on current build arch + machine/device presence; skipped cases can hide regressions.

## `sources/virtualization-containers/qemu/tests/qtest/erst-test.c`
- **Purpose:** Validates ACPI ERST PCI device BAR layout and ACTION/VALUE protocol basics.
- **Important symbols/config:** `ACTION`/`VALUE` offsets, `test_acpi_erst_basic()`, expected BAR sizes (`16` and `0x2000`), action codes `0xD/0xE/0xF`.
- **Dependencies:** x86-only path (`qtest_pc_boot`), libqos PCI scanning by Red Hat vendor/device IDs.
- **Integration role:** Ensures ERST log region exposure matches BAR1 and attribute expectations.
- **Risks:** Hard x86 dependency; minimal command set exercised.

## `sources/virtualization-containers/qemu/tests/qtest/es1370-test.c`
- **Purpose:** ES1370 node registration with required audio backend option.
- **Important symbols/config:** `before_cmd_line = "-audiodev driver=none,id=audio0"`, `extra_device_opts = "addr=04.0,audiodev=audio0"`.
- **Dependencies:** libqos qgraph + PCI + QEMU audio configuration.
- **Integration role:** Init-only coverage ensuring device can be instantiated headless.
- **Risks:** No runtime audio functional validation.

## `sources/virtualization-containers/qemu/tests/qtest/fdc-test.c`
- **Purpose:** Extensive floppy controller behavioral + fuzz/regression tests (media change, seeks, read modes, CVE repros).
- **Important symbols/config:** register/command enums (`CMD_READ`, `CMD_SEEK`, `CMD_READ_ID`, etc.), IRQ ack flow, QMP media operations (`blockdev-change-medium`, `eject`), sanitizer-gated CVE test.
- **Dependencies:** `libqtest-single` I/O port/IRQ helpers, temp image lifecycle, qtest clock stepping for timer-driven operations.
- **Integration role:** Deep FDC state-machine coverage, non-DMA/DMA-adjacent behavior, and historical vulnerability guards.
- **Risks:** Timing/poll loops (`sleep`, `clock_step`) may be flaky; CVE test conditional on ASAN reduces default coverage.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-e1000e-test.c`
- **Purpose:** Minimal replay for a specific e1000e fuzz-found crash (Launchpad bug 1879531).
- **Important symbols/config:** hardcoded PCI config/MMIO write sequence in `test_lp1879531_eth_get_rss_ex_dst_addr()`.
- **Dependencies:** q35 machine, low-level qtest port/MMIO ops.
- **Integration role:** Regression lock for one crash-inducing path.
- **Risks:** Narrow coverage; brittle to device register map changes.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-lsi53c895a-test.c`
- **Purpose:** Replays for multiple LSI53C895A bugs (DMA reentrancy, UAF, empty queue assert).
- **Important symbols/config:** three targeted tests, device presence gating, 64-bit host guard for one large-memory case.
- **Dependencies:** q35/scsi setup, direct MMIO/PIO fuzz traces.
- **Integration role:** Security/stability regression protection for known historical issues.
- **Risks:** Generated sequences are opaque and hard to maintain; limited semantic assertions beyond “no crash/assert”.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-megasas-test.c`
- **Purpose:** Reproduce megasas crash/assert issues (zero iov count, SGL overflow).
- **Important symbols/config:** two fuzz tests, raw register writes and `qtest_bufwrite` patterns.
- **Dependencies:** q35 + megasas + null-co block backend.
- **Integration role:** Prevents regressions on previously reported bug paths.
- **Risks:** Opaque testcase intent at instruction level; no positive functional correctness checks.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-sb16-test.c`
- **Purpose:** SB16 fuzz regressions for audio allocation/assert paths (`0x1c`, `0x91`, `0xd4` command flows).
- **Important symbols/config:** per-machine gating (`pc`, `q35`), explicit `-audiodev none`.
- **Dependencies:** legacy ISA audio device initialization and DSP port writes.
- **Integration role:** Protects against known command-sequence crashes.
- **Risks:** Very narrow scenario coverage.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-sdcard-test.c`
- **Purpose:** Replays OSS-Fuzz/GitLab sdcard bugs (assertion/overflow paths).
- **Important symbols/config:** `oss_fuzz_29225`, `oss_fuzz_36217`, `oss_fuzz_36391`, extensive MMIO register pokes.
- **Dependencies:** `sdhci-pci` + `sd-card` with null backend.
- **Integration role:** Hardens SD/MMC emulation against malformed command/register sequences.
- **Risks:** Non-self-documenting traces; portability sensitivity to machine/device defaults.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-virtio-scsi-test.c`
- **Purpose:** Regression for MMIO out-of-bounds via `MemoryRegionCache` mismatch.
- **Important symbols/config:** fixed machine `pc-q35-5.2`, scripted PCI/MMIO writes.
- **Dependencies:** virtio-scsi PCI device behavior and legacy machine type compatibility.
- **Integration role:** Security regression coverage for specific MMIO OOB class.
- **Risks:** Pinned old machine type may diverge from newer defaults.

## `sources/virtualization-containers/qemu/tests/qtest/fuzz-xlnx-dp-test.c`
- **Purpose:** Single read testcase for xlnx-dp OOB read bug.
- **Important symbols/config:** `qtest_readl(0xfd4a03ac)` on `xlnx-zcu102`; only for `aarch64`.
- **Dependencies:** ARM board model availability.
- **Integration role:** Minimal regression pin for one display-register bounds bug.
- **Risks:** Very narrow; no broader functional display validation.

## `sources/virtualization-containers/qemu/tests/qtest/fw_cfg-test.c`
- **Purpose:** Verifies fw_cfg entries and files (signature, IDs, UUID, RAM/CPU/NUMA, boot-time options).
- **Important symbols/config:** `pc_fw_cfg_init`, keys like `FW_CFG_SIGNATURE`, file queries (`etc/boot-fail-wait`, `etc/boot-menu-wait`).
- **Dependencies:** libqos fw_cfg helpers, little-endian conversions.
- **Integration role:** Ensures firmware-visible metadata remains correct across CLI options.
- **Risks:** Assumes default machine params (`ram_size`, cpu counts) are stable in test environment.

## `sources/virtualization-containers/qemu/tests/qtest/hd-geo-test.c`
- **Purpose:** Large geometry/BIOS metadata suite for IDE/SATA/SCSI/virtio CHS reporting, override, and hot-unplug behavior.
- **Important symbols/config:** `CHST`, MBR synthesis (`setup_mbr`, `create_qcow2_with_mbr`), `bios-geometry` fw_cfg parsing, many machine/device matrix tests.
- **Dependencies:** temp images + external `qemu-img` (`QTEST_QEMU_IMG`), fw_cfg, qmp hotplug/reset flows.
- **Integration role:** Guards BIOS drive geometry decisions and OpenFirmware-style path mapping after overrides/topology changes.
- **Risks:** Complex setup and external tool reliance; high brittleness from path-string expectations.

## `sources/virtualization-containers/qemu/tests/qtest/hexloader-test.c`
- **Purpose:** Validates Intel HEX loader by reading known byte pattern loaded into RAM.
- **Important symbols/config:** machine `vexpress-a9`, loader device with `tests/data/hex-loader/test.hex`, base `0x10000`.
- **Dependencies:** loader device path and test data file.
- **Integration role:** Ensures loader format parsing and memory placement work.
- **Risks:** Single pattern/file only; no malformed HEX coverage.

## `sources/virtualization-containers/qemu/tests/qtest/i440fx-test.c`
- **Purpose:** i440fx chipset register defaults, PAM memory behavior, and firmware loading tests (`-bios` and pflash).
- **Important symbols/config:** `test_i440fx_defaults`, `pam_set/verify_area`, firmware blob generation and memory checks near 4G + ISA shadow area.
- **Dependencies:** libqos PCI on `pc`, direct guest mem read/write.
- **Integration role:** Regression coverage for host bridge config-space semantics and legacy firmware mapping.
- **Risks:** Several checks masked by `BROKEN`; PAM behavior comments note limited emulation fidelity.

## `sources/virtualization-containers/qemu/tests/qtest/i82801b11-test.c`
- **Purpose:** Initialization smoke test for `i82801b11-bridge` on q35.
- **Important symbols/config:** single `/i82801b11/nop`.
- **Dependencies:** q35 machine + bridge device creation.
- **Integration role:** Compile/runtime instantiation guard.
- **Risks:** No functional assertions beyond boot success.

## `sources/virtualization-containers/qemu/tests/qtest/ide-test.c`
- **Purpose:** Broad IDE/ATAPI functional suite: identify/specify/diagnostic, DMA/PRDT behavior, TRIM, flush semantics, ATAPI PIO/DMA, and edge-case regressions.
- **Important symbols/config:** PCI IDE constants, DMA helper pipeline (`send_dma_request*`, `wait_dma_completion`), PRDT model, blockdebug-assisted flush tests, ATAPI READ(10) packet path.
- **Dependencies:** libqos PCI + guest allocator, temp images, blkdebug scripts, IRQ interception.
- **Integration role:** Core regression surface for IDE controller + block layer interactions, including error handling and command-phase transitions.
- **Risks:** Complex timing/IRQ waits can flake; large matrix loops (`various_prdts`) increase runtime.

## `sources/virtualization-containers/qemu/tests/qtest/igb-test.c`
- **Purpose:** igb NIC functional TX/RX/multiple transfer tests (non-Windows) and hotplug test (all platforms).
- **Important symbols/config:** e1000e-derived ring helpers with igb regs, dual `before` setup (`socketpair` vs `hubport`), `test_igb_hotplug`.
- **Dependencies:** libqos e1000e framework, sockets/iovec, PCI hotplug support.
- **Integration role:** Validates igb datapath behavior and ACPI unplug workflow.
- **Risks:** Platform-conditional coverage (`#ifndef _WIN32`); skips MSI-buggy buses.

## `sources/virtualization-containers/qemu/tests/qtest/intel-hda-test.c`
- **Purpose:** Init smoke for Intel HDA (ICH6/ICH9) plus fuzz regression for issue 542.
- **Important symbols/config:** shared audio device args/macros, `test_issue542_ich6()` crafted I/O sequence.
- **Dependencies:** pc/q35 machine availability, `audiodev none`.
- **Integration role:** Ensures codec graph instantiation and protects against known stack-overflow crash path.
- **Risks:** Minimal functional audio behavior coverage.

## `sources/virtualization-containers/qemu/tests/qtest/intel-iommu-test.c`
- **Purpose:** Stage-1 scalable-mode capability and reset-consistency checks for Intel IOMMU MMIO registers.
- **Important symbols/config:** CAP/ECAP fixed-bit masks, `vtd_reg_readq()`, `system_reset` + full register snapshot compare.
- **Dependencies:** q35 + `intel-iommu,x-scalable-mode=on,x-flts=on`, internal VT-d header constants.
- **Integration role:** Verifies advertised hardware capability bits and hard-reset determinism.
- **Risks:** Tight coupling to internal capability bit definitions.

## `sources/virtualization-containers/qemu/tests/qtest/ioh3420-test.c`
- **Purpose:** IOH3420 root-port initialization smoke test on q35.
- **Important symbols/config:** `/ioh3420/nop` with specific root-port args.
- **Dependencies:** q35 PCIe topology support.
- **Integration role:** Basic creation regression guard.
- **Risks:** No functional PCIe hotplug/routing assertions.

## `sources/virtualization-containers/qemu/tests/qtest/iommu-intel-test.c`
- **Purpose:** End-to-end VT-d translation tests using `iommu-testdev` across legacy/scalable modes.
- **Important symbols/config:** `QVTDTestConfig`, `qvtd_iommu_args`, `qvtd_check_caps`, expected GPA calc via `QVTD_PT_VAL`.
- **Dependencies:** q35, libqos PCI, `libqos/qos-intel-iommu.h` translation harness.
- **Integration role:** Functional DMA translation validation without guest OS, with mode-specific capability gating.
- **Risks:** Depends on helper library semantics; skips when CAP/ECAP bits absent, reducing execution breadth.

## `sources/virtualization-containers/qemu/tests/qtest/iommu-riscv-test.c`
- **Purpose:** RISC-V IOMMU translation tests with `iommu-testdev` over bare/S-stage/G-stage/nested modes.
- **Important symbols/config:** `RiscvIommuTestState`, `riscv_config_qpci_bus()`, `riscv_iommu_check()` (capability/FCTL checks), `QRIOMMUTestConfig`.
- **Dependencies:** `virt` machine, generic PCI host setup, riscv-iommu libs/bit headers.
- **Integration role:** Validates IOMMU programming model and translation correctness in a minimal synthetic environment.
- **Risks:** Strong reliance on platform-specific PCI mapping constants and helper-layer assumptions.

## `sources/virtualization-containers/qemu/tests/qtest/iommu-smmuv3-test.c`
- **Purpose:** SMMUv3 translation-mode tests (S1/S2/nested, non-secure SID) via `iommu-testdev`.
- **Important symbols/config:** `QSMMUTestConfig`, `smmuv3_expected_gpa()`, machine args `virt,...,iommu=smmuv3,gic-version=3`.
- **Dependencies:** `virt` machine + `arm-gicv3` device, libqos generic PCI host and qsmmu helpers.
- **Integration role:** Exercises ARM IOMMU DMA translation pipeline independent of guest software.
- **Risks:** Skips on KVM-only style builds lacking TCG gicv3; only non-secure SID covered.

## `sources/virtualization-containers/qemu/tests/qtest/ipmi-bt-test.c`
- **Purpose:** External IPMI-BT interface protocol/state tests with a local TCP-based BMC emulator.
- **Important symbols/config:** BT register bit helpers, emulator framing/checksum logic, command/response fixtures (`get_dev_id`, `set_bmc_globals`), IRQ enable path.
- **Dependencies:** sockets/select loop, `ipmi-bmc-extern` + `isa-ipmi-bt`, qtest IRQ interception.
- **Integration role:** Validates BT host-BMC transaction framing, control/status flags, and interrupt signaling.
- **Risks:** Timing/network synchronization sensitivity; custom emulator logic is nontrivial and fragile.

## `sources/virtualization-containers/qemu/tests/qtest/ipmi-kcs-test.c`
- **Purpose:** Local IPMI-KCS state-machine tests: normal command flow, abort flow, IRQ behavior, channel/LAN parameter operations.
- **Important symbols/config:** KCS state/flag helpers, `kcs_cmd()`, `kcs_abort()`, multiple command fixtures for LAN set/get.
- **Dependencies:** `ipmi-bmc-sim` + `isa-ipmi-kcs`, port I/O polling, IRQ intercept.
- **Integration role:** Covers host interface sequencing and simulated BMC command semantics.
- **Risks:** Busy-wait loops can be brittle; command tables encode expected simulator behavior tightly.

## `sources/virtualization-containers/qemu/tests/qtest/ipoctal232-test.c`
- **Purpose:** qgraph registration + nop test for ipoctal232 IndustryPack device.
- **Important symbols/config:** driver consumes `"ipack"` bus with `bus=ipack0.0`.
- **Dependencies:** libqos qgraph ipack integration.
- **Integration role:** Initialization/plumbing coverage for IndustryPack attachment path.
- **Risks:** No device-level functional validation.

## `sources/virtualization-containers/qemu/tests/qtest/isl_pmbus_vr-test.c`
- **Purpose:** Comprehensive PMBus VR tests for ISL/RAA models: defaults, QOM↔I2C coherence, RW/RO register behavior, paging, voltage fault reporting.
- **Important symbols/config:** `qmp_isl_pmbus_vr_get/set`, little-endian PMBus helpers, tests bound to `address=0x43` and `id=isl_pmbus_vr-test`, multiple model nodes (`isl69260`, `raa229004`, `raa228000`).
- **Dependencies:** PMBus register/model headers, libqos I2C + qgraph, QMP property access.
- **Integration role:** Ensures PMBus command map and sensor/property model consistency across supported regulator variants.
- **Risks:** Large surface with model-specific behavior; some tests assume default constants remain stable.

## `sources/virtualization-containers/qemu/tests/qtest/ivshmem-test.c`
- **Purpose:** ivshmem functional suite: register behavior, shared-memory coherence (single/pair VMs), ivshmem-server doorbell/MSI-X signaling, hotplug, memdev path.
- **Important symbols/config:** `IVState` with BAR0/BAR2 mapping, server thread around `ivshmem-server`, shared shm setup/cleanup, q35 and cross-arch hotplug variants.
- **Dependencies:** `contrib/ivshmem-server`, libqos pc/spapr boot helpers, POSIX shm + mmap + unix socket path.
- **Integration role:** Validates both plain shared-memory and doorbell/server modes, including multi-VM interaction and interrupt delivery.
- **Risks:** Slow/timing-sensitive multi-process tests; resource cleanup complexity (shm/socket/thread) can cause intermittent failures if disrupted.

