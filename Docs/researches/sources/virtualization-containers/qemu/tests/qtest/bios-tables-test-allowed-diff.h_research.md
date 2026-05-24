# Research: sources/virtualization-containers/qemu/tests/qtest/bios-tables-test-allowed-diff.h

Source group: `group-036889-fc7f5a7f8c2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/ac97-test.c`
- **Purpose:** Regression qtest for AC97/audio path; specifically verifies QEMU does not abort on extreme sample-rate ratios (44100/1 upsample and 1/44100 downsample scenarios).
- **Important symbols/configuration:** `QAC97`, `ac97_get_driver()`, `ac97_create()`, `ac97_playback_upsample()`, `ac97_record_downsample()`, I/O writes to BAR0 offsets `0x2c` (DAC rate) and `0x32` (ADC rate).
- **Dependencies:** `libqtest`, `libqos/qgraph`, `libqos/pci`, GLib asserts.
- **Integration role:** Registers a qgraph driver node `"AC97"` and two tests via `libqos_init(ac97_register_nodes)`, with machine args including `-audiodev none,id=snd0,...`.
- **Risks:** Test mostly checks “no crash”, not output quality/correctness; fixed PCI address/device options can be brittle if machine defaults change.
- **Study notes:** This is an audio-subsystem stress regression wrapped as AC97 device access.

## `sources/virtualization-containers/qemu/tests/qtest/acpi-utils.c`
- **Purpose:** Shared helpers for ACPI table discovery/reading/checksum validation in qtests.
- **Important symbols/configuration:** `acpi_calc_checksum()`, `acpi_find_rsdp_address()`, `acpi_fetch_rsdp_table()`, `acpi_fetch_table()`, `acpi_find_rsdp_address_uefi()`, `AcpiTestSupportGuid`, `UefiTestSupport`.
- **Dependencies:** `libqtest` memory reads, GLib temp-file APIs, endian helpers (`le32_to_cpu`, `le64_to_cpu`), macros from `acpi-utils.h`.
- **Integration role:** Called by multiple ACPI test files to consistently locate RSDP (legacy/UEFI) and validate signatures/checksums; dumps malformed tables for debugging.
- **Risks:** `g_assert_not_reached()` on unexpected RSDP revision can hard-fail on new/odd firmware behavior; polling loops depend on timing.
- **Study notes:** Understand both discovery paths: BIOS scan (`0xF0000-0x100000`) vs UEFI GUID scan across 1MB blocks.

## `sources/virtualization-containers/qemu/tests/qtest/acpi-utils.h`
- **Purpose:** Public ACPI test utility interface and assertion macros.
- **Important symbols/configuration:** `AcpiSdtTable`, `ACPI_ASSERT_CMP`, `ACPI_ASSERT_CMP64`, `ACPI_FOREACH_RSDT_ENTRY`, function declarations for fetch/find/checksum helpers.
- **Dependencies:** `libqtest.h`, GLib string/assert behavior via macros.
- **Integration role:** Shared header used by ACPI-focused qtests for uniform table parsing/assert patterns.
- **Risks:** Macros assume exact byte layout and lengths; misuse can produce confusing assertion output.
- **Study notes:** `ACPI_FOREACH_RSDT_ENTRY` starts at byte 36 (standard ACPI table header size).

## `sources/virtualization-containers/qemu/tests/qtest/adm1266-test.c`
- **Purpose:** PMBus/I2C qtests for ADM1266 sequencer defaults and writable manufacturer string registers.
- **Important symbols/configuration:** `TEST_ID`, `TEST_ADDR`, default constants (`ADM1266_*_DEFAULT`), helpers `compare_string()`, `write_and_compare_string()`, tests `test_defaults()` and `test_rw_regs()`.
- **Dependencies:** `hw/i2c/pmbus_device.h`, `libqos/i2c`, qgraph node registration.
- **Integration role:** Creates `"adm1266"` i2c device node and runs register-level conformance checks via SMBus block transactions.
- **Risks:** Only covers a narrow subset of registers; string length handling uses `sizeof(TEST_STRING_X)` (includes `\0`), which mirrors current behavior but can hide edge bugs.
- **Study notes:** Good starter pattern for PMBus string-register tests.

## `sources/virtualization-containers/qemu/tests/qtest/adm1272-test.c`
- **Purpose:** Comprehensive ADM1272 PMBus qtests for defaults, read/write permissions, QMP property path, direct-mode conversions, and fault status behavior.
- **Important symbols/configuration:** Many `ADM1272_*` register/default constants, `adm1272_coefficients[]`, conversion helpers (`*_to_direct`, `direct_to_*`), endian-specific I2C 16-bit access helpers, tests `test_defaults/test_tx_rx/test_rw_regs/test_ro_regs/test_voltage_faults`.
- **Dependencies:** PMBus headers, `libqos/i2c`, QMP (`qom-get`/`qom-set`), math (`pow`), qgraph.
- **Integration role:** Bridges device model interfaces: verifies consistency between QMP-exposed telemetry (`vin/vout/iout/pin`) and PMBus register reads.
- **Risks:** Float math + integer casts can be lossy and platform-sensitive; read-only tests validate immutability but not full side effects; duplicate macro define `ADM1272_IOUT_OFFSET` appears in file.
- **Study notes:** Pay attention to PMBus little-endian wire format mismatch with generic `i2c_set16`.

## `sources/virtualization-containers/qemu/tests/qtest/ahci-test.c`
- **Purpose:** Large AHCI subsystem test suite: PCI/HBA spec adherence, identify, IO matrix (PIO/DMA/LBA28/LBA48), NCQ, ATAPI/CDROM, flush/error handling, reset behavior, and migration.
- **Important symbols/configuration:** Boot helpers (`ahci_boot*`), state validator `verify_state()`, migration helper `ahci_migrate()`, spec checks (`ahci_test_pci_spec`, `ahci_test_hba_spec`, `ahci_test_port_spec`), matrix enums (`BuffLen`, `AddrMode`, `IOMode`, `OffsetType`), runtime temp artifacts (`tmp_path`, `debug_path`, `mig_socket`).
- **Dependencies:** `libqtest`, `libqos` AHCI/PCI helpers, QMP event APIs, blkdebug scripts, optional `qemu-img`.
- **Integration role:** Core regression coverage for AHCI emulation and lifecycle transitions (normal IO, halted IO, reset, migration resume).
- **Risks:** Environment-dependent timing (halt/retry/sleep), heavy reliance on helper correctness, large surface makes failures expensive to triage; some strict spec assumptions are behind `--pedantic`.
- **Study notes:** This file is effectively the AHCI regression harness; start from `main()` registration tree and helper layering.

## `sources/virtualization-containers/qemu/tests/qtest/am53c974-test.c`
- **Purpose:** Crash-regression tests for AMD 53c974 SCSI controller using crafted MMIO/PIO sequences (underflow/overflow/cancel/reset cases).
- **Important symbols/configuration:** Many `test_*_ok()` functions replay historical crash inputs; comments reference fuzz/issue IDs.
- **Dependencies:** `libqtest` raw port I/O (`qtest_out*`, `qtest_in*`), i386 PCI config mechanism.
- **Integration role:** Protects against regressions in command FIFO/state-machine robustness.
- **Risks:** Highly sequence-specific and architecture-gated (`i386` only); little semantic checking beyond “no crash”.
- **Study notes:** Treat as corpus-style reproducer tests rather than behavior/spec tests.

## `sources/virtualization-containers/qemu/tests/qtest/arm-cpu-features.c`
- **Purpose:** QMP `query-cpu-model-expansion` validation for Arm CPU feature properties across TCG/KVM, especially SVE vector-length constraints and pointer-auth controls.
- **Important symbols/configuration:** Query helpers (`do_query*`), response parsers (`resp_get_error`, `resp_get_props`, `resp_get_sve_vls`), assertion macros (`assert_error`, `assert_set_feature`, etc.), SVE max constant `SVE_MAX_VQ`.
- **Dependencies:** `libqtest`, QMP/QObject APIs, bit operations, machine/accel availability checks (`virt`, `tcg`, `kvm`).
- **Integration role:** Ensures model-expansion API consistency and host-conditional behavior for `max`/`host` CPU types.
- **Risks:** Strict string matching on error messages is brittle to wording changes; host feature variability makes KVM paths conditional.
- **Study notes:** The SVE rules encoded here are nuanced and valuable for understanding QEMU’s CPU feature dependency logic.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed-hace-utils.c`
- **Purpose:** Shared helper implementations for ASPEED HACE hashing tests (MD5/SHA256/384/512), including scatter-gather and accumulative mode, plus register mask validation.
- **Important symbols/configuration:** Known vectors/results (`test_vector*`, `test_result*`), `write_regs()`, `aspeed_test_*` function family, SG list format (`AspeedSgList`) usage.
- **Dependencies:** `libqtest` memory/register IO, endian helpers, bitops; constants from `aspeed-hace-utils.h`.
- **Integration role:** Backend reusable by SoC-specific test drivers (`aspeed_hace-test.c`, `ast2700-hace-test.c`).
- **Risks:** Assumes synchronous completion via status bit read; vectors fixed to small messages; address-layout assumptions delegated to caller.
- **Study notes:** Clear example of reusable qtest utility layer separating generic engine behavior from SoC addressing.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed-hace-utils.h`
- **Purpose:** Register map, bit definitions, data structures, and prototypes for HACE qtest helpers.
- **Important symbols/configuration:** `HACE_*` offsets/flags, algorithm selection bits, `SG_LIST_LEN_LAST`, `AspeedSgList`, `AspeedMasks`.
- **Dependencies:** `libqtest.h`, bit macros.
- **Integration role:** Contract between SoC-specific HACE test files and shared utility implementations.
- **Risks:** Bitfield constants must track hardware model changes exactly; mask expectations vary by SoC generation.
- **Study notes:** `AspeedMasks` is central for per-SoC address-bit masking tests.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed-smc-utils.c`
- **Purpose:** Shared SPI flash/SMC test operations for ASPEED platforms (JEDEC read, page read/write, erase, status/WP/block-protect, QPI behavior).
- **Important symbols/configuration:** Low-level helpers (`spi_conf`, `spi_ctrl_*`, `flash_*`), reset flow `flash_reset()`, functional tests `aspeed_smc_test_*`.
- **Dependencies:** `libqtest-single`, endian conversion (`make_be32`), SMC constants from header, QOM/IRQ input for WP pin checks.
- **Integration role:** Reused by multiple board-level SMC tests to validate both command-mode and memory-mapped access semantics.
- **Risks:** Stateful flash mode transitions (USER/read/write/QPI/4-byte) can leak if reset path fails; long nested loops in block-protect tests increase runtime.
- **Study notes:** Important distinction between controller mode and flash internal mode; both must be set for 4-byte paths.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed-smc-utils.h`
- **Purpose:** Common register/command definitions and shared test context struct for ASPEED SMC tests.
- **Important symbols/configuration:** Controller regs (`R_CONF`, `R_CTRL0`, etc.), IO mode bits, flash opcodes enum (`WREN`, `PP`, `ERASE_SECTOR`, ...), `AspeedSMCTestData`.
- **Dependencies:** `libqtest-single`, bitops, bswap.
- **Integration role:** Shared API/ABI for SMC utility and per-machine test driver files.
- **Risks:** Encodes assumptions about controller register layout and flash command set used by modeled devices.
- **Study notes:** `AspeedSMCTestData` carries all per-board parameters (bases, JEDEC, node path, page address).

## `sources/virtualization-containers/qemu/tests/qtest/aspeed_fsi-test.c`
- **Purpose:** AST2600 OPB/FSI register and simple CFAM read-path tests for both FSI masters.
- **Important symbols/configuration:** FSI register offsets, base addresses (`AST2600_OPB_FSI0_BASE_ADDR`, `...FSI1...`), setup helper `test_fsi_setup()`, read-data expectation `0x152d02c0`.
- **Dependencies:** `libqtest-single`, module/test registration APIs.
- **Integration role:** Verifies basic master select logic and OPB transaction signaling in AST2600 machine model.
- **Risks:** Uses hardcoded expected readback/status values; mainly smoke-level, not full protocol coverage.
- **Study notes:** Two mirrored test tracks (FSI0/FSI1) validate bus-select exclusivity behavior.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed_gpio-test.c`
- **Purpose:** AST2600 GPIO qtests for QOM property mapping, grouped `gpio-set[n]` behavior, invalid-property errors, and input-direction semantics.
- **Important symbols/configuration:** `AST2600_GPIO_BASE`, register offsets for data/direction, QOM helpers (`qtest_qom_get/set_uint32`, error parser).
- **Dependencies:** `libqtest-single`, QMP/QOM dictionary handling.
- **Integration role:** Confirms synchronization between MMIO registers and QOM-exposed per-pin/group properties.
- **Risks:** Error checks rely on specific `"GenericError"` class; limited to selected banks and patterns.
- **Study notes:** Good reference for mixed QOM + MMIO verification style.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed_hace-test.c`
- **Purpose:** SoC-level driver that instantiates HACE utility tests across AST1030/2400/2500/2600 with per-platform base addresses and masks.
- **Important symbols/configuration:** `AspeedMasks` instances per SoC, wrappers `test_*_<soc>()`, coverage sets differ by SoC (e.g., SG/accum mostly on newer ones).
- **Dependencies:** `aspeed-hace-utils.*`, `libqtest`.
- **Integration role:** Binds generic hash tests to concrete machine models and expected addressing constraints.
- **Risks:** Coverage asymmetry across SoCs can hide regressions on older models; mask constants must stay aligned with model updates.
- **Study notes:** Compare with `ast2700-hace-test.c` for 64-bit-address-era extensions.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed_scu-test.c`
- **Purpose:** Tests SCU protection lock/unlock and write-permission gating on AST2500/AST2600.
- **Important symbols/configuration:** SCU base/protection constants, helper asserts (`assert_register_eq/neq`), generic routines `test_protection_register()` and `test_write_permission_lock_state()`.
- **Dependencies:** `libqtest-single`.
- **Integration role:** Validates security-critical register protection behavior, including AST2600 dual-protection-register interaction.
- **Risks:** Assumes chosen “test register” is representative; lock semantics may differ for special registers not covered.
- **Study notes:** Useful template for testing lock-keyed register banks.

## `sources/virtualization-containers/qemu/tests/qtest/aspeed_smc-test.c`
- **Purpose:** Per-machine setup/orchestration for SMC utility tests on palmetto(AST2400), AST2500, AST2600, AST1030.
- **Important symbols/configuration:** Per-board temp flash backend size, machine string, base addresses, JEDEC IDs, QOM child path, `page_addr` beyond legacy boundary.
- **Dependencies:** `aspeed-smc-utils.*`, `libqtest-single`, temp-file APIs.
- **Integration role:** Converts generic SMC test routines into multi-platform regression suite and handles resource lifecycle.
- **Risks:** Multiple long-lived `QTestState`s and temp files increase cleanup sensitivity; any board init change can break path assumptions.
- **Study notes:** Demonstrates data-driven board parameterization without duplicating test logic.

## `sources/virtualization-containers/qemu/tests/qtest/ast2700-gpio-test.c`
- **Purpose:** AST2700 GPIO controller tests for per-pin control register behavior in input/output modes.
- **Important symbols/configuration:** `AST2700_GPIO_BASE`, `GPIOA0_CONTROL`, helpers `test_output_pins()` and `test_input_pins()`.
- **Dependencies:** `libqtest-single`, QOM pin setters/getters.
- **Integration role:** Basic MMIO/QOM coherence check for new AST2700 GPIO model.
- **Risks:** Only tests banks A-D and simple states; no interrupt/debounce/edge logic.
- **Study notes:** AST2700 model uses per-pin control register layout (offset increments by 4 per pin).

## `sources/virtualization-containers/qemu/tests/qtest/ast2700-hace-test.c`
- **Purpose:** AST2700-specific HACE test driver using shared HACE utilities, including high-address masks.
- **Important symbols/configuration:** `as2700_masks` includes `_hi` masks (`0x00000003`), base `0x12070000`, source address `0x400000000`.
- **Dependencies:** `aspeed-hace-utils.*`, `libqtest`.
- **Integration role:** Extends HACE regression to AST2700’s 64-bit address handling path.
- **Risks:** Correctness depends on high-address register mask definitions; otherwise same coverage limits as utility tests.
- **Study notes:** Key delta vs older SoCs is explicit testing of high address registers.

## `sources/virtualization-containers/qemu/tests/qtest/ast2700-sgpio-test.c`
- **Purpose:** AST2700 SGPIO tests for input/output pin mapping and level-high interrupt behavior on both SGPIO controllers.
- **Important symbols/configuration:** Bases `AST2700_SGPIO0_BASE/1_BASE`, registerfield helpers (`SHARED_FIELD_*`), `ASPEED_SGPIO_MAX_PIN_PAIR`, QOM path `/machine/soc/sgpio[%d]`.
- **Dependencies:** `libqtest-single`, `hw/core/registerfields.h`, `hw/gpio/aspeed_sgpio.h`.
- **Integration role:** Validates SGPIO serial in/out bit propagation and interrupt status generation/clear paths.
- **Risks:** `test_ast_2700_sgpio_output()` also runs IRQ tests (overlap with dedicated IRQ test), increasing duplicate runtime and coupling.
- **Study notes:** Even indices are input ports, odd indices output ports; tests encode this contract directly.

## `sources/virtualization-containers/qemu/tests/qtest/ast2700-smc-test.c`
- **Purpose:** AST2700-only machine wrapper for shared SMC flash tests.
- **Important symbols/configuration:** 128MB temp backend, machine `ast2700-evb`, flash base `0x100000000`, SPI base `0x14000000`, JEDEC `0xef4021`, high `page_addr`.
- **Dependencies:** `aspeed-smc-utils.*`, `libqtest-single`.
- **Integration role:** Reuses common SMC behavior tests on AST2700 memory map/capacity.
- **Risks:** Single-board scope; regressions specific to other AST2700 flash configs may be missed.
- **Study notes:** Minimal harness mirroring patterns from multi-board `aspeed_smc-test.c`.

## `sources/virtualization-containers/qemu/tests/qtest/bcm2835-dma-test.c`
- **Purpose:** Raspberry Pi 3 BCM283x DMA functional + interrupt-routing test into interrupt controller.
- **Important symbols/configuration:** DMA/IC base addresses, CS/INT bits, control block layout at fixed memory addresses (`SCB_ADDR`, `S_ADDR`, `D_ADDR`), per-channel IRQ expectations.
- **Dependencies:** `libqtest-single` global `readl/writel` helpers.
- **Integration role:** Confirms DMA copy correctness and IRQ pending bits for channels with unique/shared IRQ lines.
- **Risks:** Uses fixed guest RAM addresses and assumes clean environment; limited to one transfer shape.
- **Study notes:** Nice end-to-end test spanning DMA engine and interrupt controller integration.

## `sources/virtualization-containers/qemu/tests/qtest/bcm2835-i2c-test.c`
- **Purpose:** BCM2835 BSC/I2C read-write test against TMP105 device on all 3 raspi3b I2C buses.
- **Important symbols/configuration:** `bsc_base_addrs[]`, transfer init helper `bcm2835_i2c_init_transfer()`, TMP105 target register `TMP105_REG_T_HIGH`, control/status bits from `bcm2835_i2c.h`.
- **Dependencies:** `libqtest-single`, hardware headers for BCM2835 I2C and TMP105 registers.
- **Integration role:** Validates controller transfer sequencing (write pointer then readback) and per-bus plumbing.
- **Risks:** Checks specific returned low byte (`0xa0`) reflecting TMP105 encoding; may be sensitive to device-model behavior changes.
- **Study notes:** Reuses same slave address on each bus to test independent controller instances.

## `sources/virtualization-containers/qemu/tests/qtest/bios-tables-test-allowed-diff.h`
- **Purpose:** Placeholder header documenting allowed AML diff list for BIOS table tests.
- **Important symbols/configuration:** No symbols; only comment.
- **Dependencies:** None in this snippet.
- **Integration role:** Likely included by BIOS table comparison logic as a configurable allowlist file.
- **Risks:** Empty list means no explicit allowances from this header alone.
- **Study notes:** Track repository history to see how/when entries are added for known benign AML changes.

