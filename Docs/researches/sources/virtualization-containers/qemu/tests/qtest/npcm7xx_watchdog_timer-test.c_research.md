# Research: sources/virtualization-containers/qemu/tests/qtest/npcm7xx_watchdog_timer-test.c

Source group: `group-036893-f8bedce87dde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_pwm-test.c`
- **Purpose:** Exhaustive qtests for NPCM7xx PWM blocks, including frequency/duty computation and PWM-to-fan(MFT) interaction.
- **Important symbols/config:** PWM register maps (`PPR/CSR/PCR`, per-channel `CNR/CMR`), clock decode (`CLKSEL/CLKDIV/PLLCON*`), MFT register map, `MAX_DUTY=1000000`, per-module/per-channel tables.
- **Dependencies:** `libqtest` MMIO/QMP access, QOM properties (`/machine/soc/pwm[]` `freq[]`/`duty[]`, `/machine/soc/mft[]` `max_rpm[]`), IRQ interception through GIC path.
- **Integration role:** Validates NPCM750 EVB SoC modeling across two PWM modules x four channels, including one-shot/toggle/invert modes and downstream RPM capture behavior.
- **Risks & study notes:** Large combinational space; quick mode reduces coverage. Frequency assertion guard checks `expected_duty != 0 && != 100` while duty scale is ppm (`0..1000000`), worth reviewing for intent.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_rng-test.c`
- **Purpose:** Verify NPCM7xx RNG control semantics and basic randomness quality checks.
- **Important symbols/config:** `RNGCS/RNGD/RNGMODE`, `RNGE`, `DVALID`, `ROSEL_NORMAL`, NIST-style monobit/runs p-value helpers, `TEST_INPUT_BITS=128`.
- **Dependencies:** `libqtest-single` (`readb/writeb`), math (`erfc/sqrt`), bit helpers (`ctpop8`, `test_bit`).
- **Integration role:** Confirms enable/disable and mode gating; optional statistical smoke tests for regression detection.
- **Risks & study notes:** Randomness tests are explicitly flaky and gated by `QEMU_TEST_FLAKY_RNG_TESTS`; small sample size means weak statistical power.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_sdhci-test.c`
- **Purpose:** Test NPCM7xx SDHCI reset defaults and read/write data path with an attached SD image.
- **Important symbols/config:** `NPCM7XX_MMC_BA`, SDHC reset/clock/cmd sequence (`sdhci_cmd_regs`), temp raw image (`1 MiB`), block size `512`.
- **Dependencies:** `libqtest` + `libqtest-single`, `libqos/sdhci-cmd.h`, host file I/O to verify backing store contents.
- **Integration role:** End-to-end device-init + transfer correctness on `kudo-bmc` machine.
- **Risks & study notes:** Only simple payloads and LBA-start behavior are covered; no multi-block/error/timeout scenarios.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_smbus-test.c`
- **Purpose:** Validate NPCM7xx SMBus controller state transitions, IRQ behavior, addressing, and FIFO/single-byte modes.
- **Important symbols/config:** Full register/bit definitions for status/control/banks/FIFO, `NR_SMBUS_DEVICES=16`, EVB device addr `0x48`, bus list `{0,1,2,6}`.
- **Dependencies:** `libqtest` MMIO + IRQ interception, TMP105 register constants for a real emulated target.
- **Integration role:** Tests all controllers for basic disable/invalid-address behavior, and EVB-connected buses for actual transfer paths.
- **Risks & study notes:** Heavily checks specific status bit patterns; tightly coupled to device model behavior and register side effects.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_timer-test.c`
- **Purpose:** Comprehensive timer behavior tests for NPCM7xx timer blocks (oneshot, periodic, interrupts, pause/resume, prescaler changes).
- **Important symbols/config:** `TCSR/TICR/TDR/TISR/WTCR`, mode/control bits (`CEN/IE/CRST/CACT`), 3 blocks × 5 timers, clock-step math from `TIM_REF_HZ`.
- **Dependencies:** `libqtest-single` global clock stepping (`clock_step`, `clock_step_next`) and IRQ checking.
- **Integration role:** Provides deterministic timing semantics checks across all timer instances on `npcm750-evb`.
- **Risks & study notes:** Very model-specific temporal assertions; useful as executable spec for edge cases (disable at expiration, live prescaler updates).

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm7xx_watchdog_timer-test.c`
- **Purpose:** Validate NPCM watchdog WTCR semantics, interrupt generation, reset action, prescaler/interval combinations, and pause/resume.
- **Important symbols/config:** WTCR bitfields (`WTE/WTIE/WTIS/WTRE/WTRF/WTIF`), prescaler decode, expected cycle math from `REF_HZ`, `WATCHDOG`/`RESET` events.
- **Dependencies:** `libqtest` MMIO + IRQ + QMP event wait; machine `quanta-gsj`.
- **Integration role:** Confirms watchdog behavior for three watchdog instances (different base/IRQ).
- **Risks & study notes:** Creates many fresh QEMU instances in loops; event timing correctness depends on clock stepping assumptions.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/npcm_gmac-test.c`
- **Purpose:** Reset-value conformance test for NPCM8xx GMAC DMA/MAC/PCS registers.
- **Important symbols/config:** 4 GMAC modules (irq/base list), large enum of register offsets, PCS indirect access through `PCS_BASE_ADDRESS + NPCM_PCS_IND_AC_BA`.
- **Dependencies:** `libqtest`, `npcm845-evb` machine, direct MMIO plus PCS indirection.
- **Integration role:** Ensures power-on register defaults remain stable; especially useful for migration/regression on new GMAC model.
- **Risks & study notes:** Pure reset-value testing; PCS checks only for first module (`base 0xf0802000`), no packet/descriptor runtime coverage.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/numa-test.c`
- **Purpose:** Validate NUMA CPU-node mapping via CLI and QMP, including dynamic preconfig and HMAT configuration validation.
- **Important symbols/config:** `query-cpus-fast`, `query-hotpluggable-cpus`, `set-numa-node`, HMAT `hmat-lb`/`hmat-cache` negative and positive cases.
- **Dependencies:** `libqtest` QMP/HMP, schema-dependent command availability, arch-dependent machine behavior.
- **Integration role:** Cross-architecture NUMA correctness checks (`x86`, `ppc64`, `aarch64`, `loongarch64`) with arch-gated test registration.
- **Risks & study notes:** Assertions depend on exact CPU topology mapping policies and command validation messages/states.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/nvme-test.c`
- **Purpose:** Libqos graph-based NVMe PCI tests for CMB bounds, capability registers, and PMR enable/disable behavior.
- **Important symbols/config:** QOS node `"nvme"` at `04.0`, backing `null-co`, optional `cmb_size_mb=2`, PMR backend `memory-backend-ram`.
- **Dependencies:** `libqos/qgraph`, `libqos/pci`, NVMe bit macros (`block/nvme.h`), PCI BAR mapping helpers.
- **Integration role:** Regression coverage for MMIO access safety and key feature register semantics.
- **Risks & study notes:** No queue/IO command path testing; focused on config/register-level correctness.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pca9552-test.c`
- **Purpose:** I2C functional tests for PCA9552 LED blinker register access and autoincrement behavior.
- **Important symbols/config:** I2C address `0x60`, writes to `LS0..LS3`, reads `INPUT0/INPUT1`, `PCA9552_AUTOINC`.
- **Dependencies:** `libqos` I2C qgraph device creation, PCA9552 register definitions.
- **Integration role:** Verifies simple peripheral behavior in generic I2C device test graph.
- **Risks & study notes:** Narrow functional slice; no timing/blink PWM cadence verification.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pci-test.c`
- **Purpose:** Minimal smoke test ensuring generic `pci-device` node can initialize in qgraph.
- **Important symbols/config:** Single `nop` callback registered as `"pci/nop"`.
- **Dependencies:** `libqos/qgraph`, `libqos/pci`.
- **Integration role:** Infrastructure sanity test more than device functionality.
- **Risks & study notes:** Intentionally low coverage.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pcnet-test.c`
- **Purpose:** Register PCNet as a qgraph PCI driver node.
- **Important symbols/config:** Driver `"pcnet"` at fixed `04.0`, exposes `"pci-device"` interface.
- **Dependencies:** `libqos/qgraph` and `libqos/pci`.
- **Integration role:** Enables reuse by other tests; this file itself adds no assertions.
- **Risks & study notes:** Discovery/registration only; no behavior checks.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pflash-cfi02-test.c`
- **Purpose:** Extensive command-set validation for AMD-style CFI02 parallel flash on `musicpal`.
- **Important symbols/config:** Flash command protocol (`unlock`, `autoselect`, `CFI`, `program`, `sector/chip erase`, `erase suspend/resume`, `unlock bypass`), geometry tables (`nb_blocs[]`, `sector_len[]`), temp image setup.
- **Dependencies:** `libqtest` MMIO access with bank-width aware read/write helpers, qtest clock stepping for status-bit toggling (`DQ6/DQ3/DQ2`).
- **Integration role:** Acts as deep behavioral spec for flash state machine across uniform and nonuniform layouts.
- **Risks & study notes:** Very detailed but constrained to test harness assumptions (`bank_width==2` in practice); long/complex test can be fragile to model timing changes.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-host-i2c-test.c`
- **Purpose:** PowerNV host-I2C engine tests using XSCOM register-level command sequences and attached PCA9552/PCA9554 devices.
- **Important symbols/config:** Controller/device structs (`PnvI2cCtlr`, `PnvI2cDev`), direct ops on `I2C_MODE/CMD/FIFO/STAT`, chip matrix from `pnv_chips`.
- **Dependencies:** `pnv-xscom.h`, `hw/i2c/pnv_i2c_regs.h`, PCA9552/9554 reg headers, qtest XSCOM read/write.
- **Integration role:** Validates low-level host-controller behavior across POWER8/9/10, with functional peripheral interaction on POWER10 paths.
- **Risks & study notes:** P9 path intentionally skips attached-device checks; controller status polling is immediate (no retry loops), so model latency changes may affect robustness.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-spi-seeprom-test.c`
- **Purpose:** Exercise POWER10 SPI controller XSCOM transactions against an attached SEEPROM image.
- **Important symbols/config:** Hard-coded transmit/counter/sequencer encodings for READ and WRITE op flows, temporary 512 KiB file, `25csm04` on `chip0.spi.2`.
- **Dependencies:** `hw/ssi/pnv_spi_regs.h`, `pnv-xscom.h`, qtest readq/writeq.
- **Integration role:** Basic integration smoke between XSCOM SPI engine and serial EEPROM backend.
- **Risks & study notes:** Limited assertions on data correctness (mostly transaction execution and debug prints); could miss silent data-path regressions.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xive2-common.c`
- **Purpose:** Shared helper implementation for POWER10 XIVE2 qtests.
- **Important symbols/config:** XSCOM helpers, ESB access helpers, in-memory structure copy for EAS/END/NVP/NVG, queue/report address computations.
- **Dependencies:** `pnv-xive2-common.h`, XIVE register macros/struct layouts, qtest byte/word MMIO primitives.
- **Integration role:** Provides reusable setup primitives used by multiple XIVE2 test files.
- **Risks & study notes:** Encodes endianness and field packing assumptions; central place to inspect when XIVE2 tests fail broadly.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xive2-common.h`
- **Purpose:** Common constants, memory map, BAR addresses, helper prototypes for POWER10 XIVE2 tests.
- **Important symbols/config:** Table sizing (`MAX_IRQS/MAX_ENDS/MAX_VPS`), emulated memory regions (`XIVE_*_MEM`), ESB op constants, XSCOM base definitions.
- **Dependencies:** `pnv_xive2_regs.h`, `xive_regs.h`, `xive2_regs.h`.
- **Integration role:** Contract layer between test modules and helper implementation.
- **Risks & study notes:** Hard-coded layout parameters are foundational; mismatches with device model sizing ripple through all XIVE2 tests.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xive2-flush-sync.c`
- **Purpose:** Verify cache-flush and queue-sync inject operations update expected sync-memory status bytes.
- **Important symbols/config:** Operation type enums, sync offset mapping, inject via XSCOM flush registers or IC VST_SYNC MMIO writes.
- **Dependencies:** `pnv-xive2-common.h`, XIVE register constants, qtest MMIO.
- **Integration role:** Targeted validation of side-effect path (`pnv_xive2_inject_notify`) behavior.
- **Risks & study notes:** Assumes writes originate with synthetic PIR=0 context in qtest; this is called out explicitly and is key to interpreting results.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xive2-nvpg_bar.c`
- **Purpose:** Test NVPG/NVG/NVC BAR backlog increment/decrement/read operations.
- **Important symbols/config:** Backlog op encoding (`INCR/DECR/READ_x/READ_y`), address selection by target type, per-priority counters.
- **Dependencies:** `pnv-xive2-common.h`, helper setup (`set_nvp/set_nvg/set_eas/set_end`) and ESB triggers.
- **Integration role:** Validates per-priority backlog accounting APIs used in group/VP interrupt flow control.
- **Risks & study notes:** Mixes direct backlog ops with real interrupt injection to seed counters; good study case for backlog semantics.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xive2-test.c`
- **Purpose:** Main POWER10 XIVE2 integration suite: IRQ delivery to hardware thread/group/pool, backlog behavior, pull-context operation, plus shared subtests.
- **Important symbols/config:** Table/BAR setup (`set_table`, `init_xive`), TIMA register reads/writes, ESB trigger/EOI flow, state reset helpers.
- **Dependencies:** `pnv-xive2-common.*`, XIVE register headers, qtest with `powernv10` and `SMT=4`.
- **Integration role:** End-to-end functional validation tying together all XIVE2 helper paths and specialized subtests (`flush-sync`, `nvpg_bar`).
- **Risks & study notes:** Strongly tied to specific topology (`SMT >= 4`) and firmware-like BAR/table assumptions.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xscom-test.c`
- **Purpose:** Basic PowerNV XSCOM bus verification across chip variants.
- **Important symbols/config:** Reads CFAM ID register and per-chip core register probes (POWER8/9 DTS, POWER10 thread-state).
- **Dependencies:** `pnv-xscom.h` chip descriptors and address translation helper.
- **Integration role:** Sanity check that XSCOM mapping and chip model IDs are wired correctly on `powernv8/9/10`.
- **Risks & study notes:** Small set of fixed expected values; useful first-fail signal before deeper PowerNV tests.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pnv-xscom.h`
- **Purpose:** Shared PowerNV chip metadata and XSCOM address translation helper.
- **Important symbols/config:** `PnvChipType`, `PnvChip` table (`cpu_model`, `xscom_base`, `cfam_id`, `num_i2c`), `pnv_xscom_addr()` generation rules per chip generation.
- **Dependencies:** None beyond standard headers in users.
- **Integration role:** Central lookup/config used by PowerNV qtests.
- **Risks & study notes:** Any incorrect table constant affects many tests; good baseline file to review when cross-chip failures appear.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/ppc-util.h`
- **Purpose:** Utility macro for default pseries capability flags used to suppress TCG warnings.
- **Important symbols/config:** `PSERIES_DEFAULT_CAPABILITIES` string of `cap-*` settings.
- **Dependencies:** Included by PPC tests needing stable/no-warning startup flags.
- **Integration role:** Small but shared configuration fragment.
- **Risks & study notes:** Capability defaults may age as machine options evolve.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/prom-env-test.c`
- **Purpose:** Validate OpenFirmware/OpenBIOS/SLOF machine boot by executing `nvramrc` Forth that writes a magic value to guest memory.
- **Important symbols/config:** `MAGIC 0xcafec0de`, `ADDRESS 0x4000`, poll loop up to 600s, optional pseries extra args.
- **Dependencies:** `libqtest`, architecture/machine availability checks, `ppc-util.h`.
- **Integration role:** Firmware boot liveness test for OF-based machines across PPC/SPARC variants.
- **Risks & study notes:** Long polling window can hide slowness; depends on firmware behavior and TCG boot timing.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pvpanic-pci-test.c`
- **Purpose:** Verify PCI pvpanic device event signaling for panic and pvshutdown.
- **Important symbols/config:** Device at `04.0`, BAR0 event register, event constants (`PVPANIC_EVENTS`, `PVPANIC_SHUTDOWN`), `-action panic=...`.
- **Dependencies:** `libqtest`, `libqos/pci[-pc]`, QMP event waiting (`GUEST_PANICKED`, `GUEST_PVSHUTDOWN`, `SHUTDOWN`).
- **Integration role:** Confirms PCI variant behavior and QMP event payloads.
- **Risks & study notes:** Event-order and payload string checks are strict; good canary for management interface regressions.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pvpanic-test.c`
- **Purpose:** Same behavioral checks as PCI variant, for legacy I/O-port pvpanic device.
- **Important symbols/config:** I/O port `0x505`, panic and shutdown event values.
- **Dependencies:** `libqtest` inb/outb and QMP event wait.
- **Integration role:** Covers non-PCI pvpanic path.
- **Risks & study notes:** Duplicated logic with PCI test; useful for parity checks between transports.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/pxe-test.c`
- **Purpose:** PXE boot smoke tests across NIC models/machines/architectures using a generated boot sector image and user-mode netboot.
- **Important symbols/config:** Test matrix (`x86`, `ppc64`, `s390x`), `boot order=n`, `-netdev user,tftp=...,bootfile=...`, IPv4/IPv6 variants.
- **Dependencies:** `boot-sector.h` helpers, accelerator availability (`tcg`/`kvm`), device presence checks.
- **Integration role:** End-to-end NIC PXE ROM/boot path validation.
- **Risks & study notes:** Slow/arch-gated subsets; network boot behavior can be timing-sensitive.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/q35-test.c`
- **Purpose:** Validate Q35 host bridge SMRAM/TSEG behavior and lock semantics.
- **Important symbols/config:** Host bridge config regs (`SMRAM`, `ESMRAMC`, `F_SMBASE`), TSEG test vectors (1/2/8/extended 16MB), RAM accessibility probes around TSEG.
- **Dependencies:** `libqtest`, `libqos/pci-pc`, q35 register definitions (`hw/pci-host/q35.h`).
- **Integration role:** Guards security/firmware-relevant memory-protection behavior under chipset emulation.
- **Risks & study notes:** Tests rely on exact config-register side effects and reset behavior; strong regression detector for chipset refactors.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/qmp-cmd-test.c`
- **Purpose:** Schema-driven smoke tests for QMP command execution plus targeted `object-add/object-del` failure-mode checks.
- **Important symbols/config:** `query-qmp-schema` introspection, ignore/error-class allowlists, automatic command test generation, `common_args="-nodefaults -machine none"`.
- **Dependencies:** QAPI visitor machinery (`SchemaInfoList` parsing), `libqtest` QMP helpers.
- **Integration role:** Broad QMP surface regression coverage with build-config-aware expectations.
- **Risks & study notes:** Expected-error tables can drift when command availability/semantics change; failures often indicate interface contract updates.

## FILE: `sources/virtualization-containers/qemu/tests/qtest/qmp-test.c`
- **Purpose:** QMP protocol-level tests: handshake, malformed input recovery, OOB command behavior, preconfig state transitions, argument validation.
- **Important symbols/config:** Raw QMP send/receive, OOB capability negotiation, FIFO-based blocking command orchestration, `x-exit-preconfig`, `query-status`.
- **Dependencies:** `libqtest`, QAPI visitors, platform-specific FIFO APIs (OOB test excluded on Windows).
- **Integration role:** Validates monitor protocol robustness and state machine semantics independent of specific devices.
- **Risks & study notes:** OOB ordering tests are concurrency-sensitive; malformed-input recovery checks are especially useful when parser code changes.

