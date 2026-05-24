# Research: sources/virtualization-containers/qemu/tests/qtest/sifive-e-aon-watchdog-test.c

Source group: `group-036894-f05543b9a0cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qtest/qom-test.c`
- Purpose: Validates QOM introspection APIs (`qom-list`, `qom-get`, `qom-list-get`, `qom-list-properties`) across machine types.
- Important symbols/configuration: `RAM_NAME`, `RAM_SIZE`; recursive walkers `test_list_get()` and `test_properties()`; verbosity via `V` env.
- Dependencies: `libqtest`, QMP helpers, `QDict/QList/QString`, machine enumeration callback.
- Integration role: Per-machine smoke/regression test that checks object tree traversal and property fetch behavior.
- Risks: Recursive traversal can become slow/fragile on large object graphs; some asserts assume specific object/property presence (`/objects/node0`).
- Study notes: Compare behavior between quick vs slow mode (`g_test_slow()`) and ensure new QOM properties keep schema compatibility.

## `sources/virtualization-containers/qemu/tests/qtest/qos-test.c`
- Purpose: Core libqos/qgraph test runner that discovers graph paths, builds command lines, starts/reuses QEMU, and executes node tests.
- Important symbols/configuration: `qos_set_machines_devices_available()`, `walk_path()`, `run_one_test()`, `old_path` reuse logic, subprocess handling.
- Dependencies: QMP `query-machines`, `qom-list-types`; QAPI visitors; `libqos` graph APIs; module init hooks.
- Integration role: Harness glue for graph-based device tests; many qgraph tests depend on this executable behavior.
- Risks: Complex command-line assembly/ordering; path vector lifecycle and global state (`current_path`, `old_path`) can cause subtle bugs.
- Study notes: Trace `before_cmd/after_cmd/after_device` merging in `walk_path()` when debugging unexpected test invocations.

## `sources/virtualization-containers/qemu/tests/qtest/qtest_aspeed.c`
- Purpose: Provides helper routines for Aspeed I2C register-level read/write sequences in qtests.
- Important symbols/configuration: `aspeed_i2c_startup()`, `aspeed_i2c_read_n()`, `aspeed_i2c_write_n()`, one-time master enable via static `once`.
- Dependencies: `libqtest` MMIO accessors; Aspeed register constants from `hw/i2c/aspeed_i2c.h`.
- Integration role: Shared utility used by Aspeed-related tests instead of duplicating I2C bus transaction sequences.
- Risks: Static `once` is process-global and assumes uniform controller init expectations across callers.
- Study notes: Verify endianness/byte order assumptions (`v & 0xff` shifting) against device model semantics.

## `sources/virtualization-containers/qemu/tests/qtest/qtest_aspeed.h`
- Purpose: Public helper header for Aspeed qtest I2C operations.
- Important symbols/configuration: `AST2600_ASPEED_I2C_BASE_ADDR`, `ast2600_i2c_calc_bus_addr()`, read/write API declarations.
- Dependencies: `libqtest` type `QTestState`.
- Integration role: Contract surface for tests using Aspeed I2C helper implementation.
- Risks: Hardcoded to AST2600 layout; comment explicitly notes limited controller coverage.
- Study notes: If adding AST2500/other variants, keep bus-address helper versioned by SoC.

## `sources/virtualization-containers/qemu/tests/qtest/readconfig-test.c`
- Purpose: Validates `-readconfig` parsing and resulting machine/object state via QMP.
- Important symbols/configuration: temp config creation (`qtest_init_with_config()`), checks for memdev/spice/object/device graphs, docs config fixtures.
- Dependencies: QAPI visitors (`MachineInfo`, `SpiceInfo`, `ObjectPropertyInfoList`), `mkimg`, host tools (`sed`, `system()`), compile guards (`CONFIG_SPICE`, `CONFIG_SLIRP`).
- Integration role: Regression coverage for config-file examples and config-to-device instantiation behavior.
- Risks: Host/tool dependence (`sed`, image creation), conditional skips, platform exceptions (FreeBSD spice broken).
- Study notes: This file doubles as docs validation; keep sample cfg files and expected devices synchronized.

## `sources/virtualization-containers/qemu/tests/qtest/riscv-csr-test.c`
- Purpose: Checks CSR read/write plumbing for a RISC-V CPU model (`veyron-v1`) on `virt`.
- Important symbols/configuration: CSR IDs `CSR_MVENDORID`, `CSR_MISELECT`; `qtest_csr_call("get_csr"/"set_csr")`.
- Dependencies: `libqtest` CSR helper and machine availability probe.
- Integration role: Simple architectural sanity test for CSR backend wiring.
- Risks: Tied to specific expected vendor ID (`0x61f`) and CPU model availability.
- Study notes: Extend with privilege/error-path CSR cases if CSR emulation changes.

## `sources/virtualization-containers/qemu/tests/qtest/riscv-iommu-test.c`
- Purpose: Exercises RISC-V IOMMU PCI identity, reset values, and queue initialization flow.
- Important symbols/configuration: register read/write helpers, `qtest_wait_for_queue_active()`, `test_iommu_init_queues()` using queue buffer programming.
- Dependencies: `libqos` `QRISCVIOMMU`, PCI config/io helpers, riscv-iommu constants/macros.
- Integration role: Spec-aligned initialization regression for the PCI IOMMU device model.
- Risks: Timing/poll assumptions (`2s` timeout, clock stepping) and fixed vector-bit expectations (`k=2`) may break with model evolution.
- Study notes: Map each assert to spec chapter 6.2 when reviewing future IOMMU feature additions.

## `sources/virtualization-containers/qemu/tests/qtest/rs5c372-test.c`
- Purpose: Verifies RS5C372 RTC date registers via I2C.
- Important symbols/configuration: device address `0x32`, reads block from register `0`, BCD decode checks for day/month/year.
- Dependencies: `libqos/i2c`, `qemu/bcd.h`, wall-clock (`time`, `gmtime`).
- Integration role: Adds libqos graph node/driver (`rs5c372`) and one functional read-date test.
- Risks: Real-time dependency can be flaky around date rollover boundaries.
- Study notes: If failures occur near UTC midnight, add tolerance/window logic.

## `sources/virtualization-containers/qemu/tests/qtest/rtas-test.c`
- Purpose: Tests RTAS `get-time-of-day` for pseries (with and without VOF).
- Important symbols/configuration: `run_test_rtas_get_time_of_day()`, 5-second tolerance check (`t2 - t1 < 5`).
- Dependencies: `libqos-spapr`, RTAS helper API, ppc64-only runtime guard.
- Integration role: Firmware/service-call sanity check for POWER guest interface.
- Risks: Wall-clock drift/timing jitter assumptions; hard exit on wrong architecture.
- Study notes: Consider absolute-difference check for robustness vs one-sided `< 5`.

## `sources/virtualization-containers/qemu/tests/qtest/rtc-test.c`
- Purpose: Comprehensive MC146818 RTC behavioral suite (timekeeping, alarm, update cycle, periodic interrupts, mode transitions).
- Important symbols/configuration: CMOS port `0x70/0x71`, `UIP_HOLD_LENGTH`, many helpers for BCD/DEC and 12h/24h states, extensive test matrix.
- Dependencies: `libqtest-single`, RTC register definitions, qtest clock stepping and IRQ intercept.
- Integration role: Deep regression suite for legacy PC RTC emulation semantics.
- Risks: Large timing-sensitive surface; some tests intentionally long and gated by quick mode.
- Study notes: Good reference for expected RTC edge behavior (`SET`, divider reset, UIP latching, periodic timer accuracy).

## `sources/virtualization-containers/qemu/tests/qtest/rtl8139-test.c`
- Purpose: Minimal RTL8139 init/timer behavior validation.
- Important symbols/configuration: PCI discovery by vendor/device, BAR I/O macros (`PORT(...)`), timer interrupt/status checks using `CLK`.
- Dependencies: `libqos` PCI helpers, qtest clock stepping.
- Integration role: Device-level regression for timer register and IRQ semantics.
- Risks: Floating-point-like constants assigned to unsigned (`0.95 * CLK`) and long loop logic can be brittle; message typo indicates low-maintenance area.
- Study notes: Functional RX/TX tests are TODO; current coverage is mostly timer-state sanity.

## `sources/virtualization-containers/qemu/tests/qtest/sdhci-test.c`
- Purpose: Validates SDHCI register-exposed capabilities/version properties.
- Important symbols/configuration: `SDHC_CAPAB`, `SDHC_HCVER`, field macros for `BASECLKFREQ/SDMA/SDR/DRIVER`, readonly behavior checks.
- Dependencies: `libqos/sdhci`, registerfields macros, qgraph registration.
- Integration role: Generic consistency checks across SDHCI implementations wired into libqos.
- Risks: Assumes props mirror hardware registers exactly; failures likely when model intentionally changes capability exposure.
- Study notes: Pair `s->props.*` provenance with each concrete SDHCI backend.

## `sources/virtualization-containers/qemu/tests/qtest/sifive-e-aon-watchdog-test.c`
- Purpose: Exercises SiFive E AON watchdog registers, key-protected writes, scaling, periodic/enable behavior.
- Important symbols/configuration: WDOG register map, magic key/feed values, `FIELD_EX32/FIELD_DP32` bitfield assertions.
- Dependencies: `libqtest`, timer stepping, `hw/misc/sifive_e_aon.h`.
- Integration role: Broad functional regression for watchdog device model on `-machine sifive_e`.
- Risks: Many repeated sequences and exact counter expectations could break with timing model changes.
- Study notes: `test_init()` is foundational state prep; review it first when triaging cascading failures.

## `sources/virtualization-containers/qemu/tests/qtest/spapr-phb-test.c`
- Purpose: Placeholder qgraph test for SPAPR PHB initialization.
- Important symbols/configuration: registers test node with `.edge.before_cmd_line = "-device spapr-pci-host-bridge,index=30"`.
- Dependencies: `libqos/qgraph`, module init.
- Integration role: Ensures basic creation path for extra PHB on pseries graph.
- Risks: No functional assertions; only crash/smoke coverage.
- Study notes: Candidate for expansion into PCI bus enumeration and config-space checks.

## `sources/virtualization-containers/qemu/tests/qtest/sse-timer-test.c`
- Purpose: Tests SSE system counter and timer behavior on `mps3-an547`, including autoinc and scale changes.
- Important symbols/configuration: timer/counter MMIO maps, PPC non-secure access enable (`PERIPHNSPPC0`), `clock_step_ticks()` with 32MHz tick mapping.
- Dependencies: `libqtest-single`, direct MMIO operations, qtest virtual clock.
- Integration role: Validates ARM SSE timer/counter integration and timing correctness.
- Risks: Relies on exact tick-to-ns conversions and status-bit values; sensitive to model timing adjustments.
- Study notes: Good example of testing secure-access-gated peripherals from qtest’s non-secure side.

## `sources/virtualization-containers/qemu/tests/qtest/stm32l4x5.h`
- Purpose: Shared constants/helpers for STM32L4x5 qtests, mainly clock-period introspection.
- Important symbols/configuration: `SYSCLK_PERIOD`, RCC enable-register addresses, `get_clock_period()` via QMP `qom-get`.
- Dependencies: `libqtest`, QMP dictionary parsing.
- Integration role: Common utility header for STM32 GPIO/SYSCFG/USART tests to avoid duplicated clock logic.
- Risks: Hardcoded reset-clock assumption (MSI 4MHz); if board reset defaults change, derived expectations break.
- Study notes: Central place to adjust if STM32 clock model defaults evolve.

## `sources/virtualization-containers/qemu/tests/qtest/stm32l4x5_exti-test.c`
- Purpose: Validates STM32L4x5 EXTI register masking/reserved bits and interrupt behavior to NVIC.
- Important symbols/configuration: EXTI/NVIC register maps, line-to-IRQ mappings (`EXTI0_IRQ`, `EXTI35_IRQ`, etc.), external IRQ injection via `/machine/soc/exti`.
- Dependencies: `libqtest-single`, IRQ intercept/status helpers.
- Integration role: Functional coverage for EXTI software triggers, edge selection, masking, and ORed IRQ lines.
- Risks: Direct NVIC register assumptions may be board/model specific; tests require careful cleanup between cases.
- Study notes: Distinguishes EXTI pending clear vs NVIC pending clear semantics explicitly.

## `sources/virtualization-containers/qemu/tests/qtest/stm32l4x5_gpio-test.c`
- Purpose: Tests STM32 GPIO reset state, input/output behavior, pull modes, push-pull/open-drain, BSRR/BRR semantics, clock gating.
- Important symbols/configuration: GPIO bank/register maps, reset expectation arrays, QOM `disconnected-pins` property, SysCfg IRQ forwarding.
- Dependencies: `libqtest-single`, shared `stm32l4x5.h`, QMP for property get/set.
- Integration role: Detailed behavioral regression for GPIO model and GPIO-to-SYSCFG signaling.
- Risks: Tests encode board-specific reset high pins and quirks; can fail if AF/analog modeling changes.
- Study notes: `test_data()` packing trick drives many parameterized pin/bank cases.

## `sources/virtualization-containers/qemu/tests/qtest/stm32l4x5_rcc-test.c`
- Purpose: Validates RCC clock-source control, PLL/LSE readiness, sysclk switching, and RCC-ready interrupts.
- Important symbols/configuration: RCC/NVIC helpers, ready-bit polling, dependent test ordering comments.
- Dependencies: `stm32l4x5_rcc_internals.h`, `libqtest-single`, registerfields macros.
- Integration role: Core clock-tree and interrupt signaling sanity for STM32L4x5 model.
- Risks: Tests depend on prior tests mutating state; assumes instantaneous effects for operations that are hardware-latent.
- Study notes: If ordering changes, refactor with explicit setup/reset per case.

## `sources/virtualization-containers/qemu/tests/qtest/stm32l4x5_syscfg-test.c`
- Purpose: Tests SYSCFG register reset/access constraints, set-only/clear-only behavior, EXTI source muxing, clock enable.
- Important symbols/configuration: SYSCFG register map, IRQ routing through `/machine/soc` to EXTI, `get_clock_period()` check.
- Dependencies: `libqtest-single`, shared `stm32l4x5.h`.
- Integration role: Verifies SYSCFG’s configuration and interrupt-multiplexer role in STM32 SoC tests.
- Risks: Some assumptions rely on reset pin levels (e.g., GPIOA15 high) and can create false positives if defaults shift.
- Study notes: Good companion to EXTI/GPIO suites for end-to-end line routing validation.

## `sources/virtualization-containers/qemu/tests/qtest/stm32l4x5_usart-test.c`
- Purpose: Tests USART register behavior, RX/TX data path via serial socket, IRQ generation, ACK bits, and clock gating.
- Important symbols/configuration: RCC/USART registerfield macros, UART init routines (`init_clocks`, `init_uart`), `usart_wait_for_flag()` polling loop.
- Dependencies: `libqtest` with serial socket support, STM32 RCC internals, shared clock helper.
- Integration role: End-to-end USART functional coverage on `b-l475e-iot01a`.
- Risks: Infinite wait helper relies on external harness timeout; long/slow CI can mask hangs.
- Study notes: Clock-init path mirrors RCC tests; keep shared assumptions aligned.

## `sources/virtualization-containers/qemu/tests/qtest/tco-test.c`
- Purpose: Exercises ICH9 TCO watchdog defaults, timeout stages, status/control bits, and watchdog-action integration.
- Important symbols/configuration: ACPI/RCBA setup, TCO register helpers (`start_tco`, `load_tco`, etc.), action-event verification via `WATCHDOG` QMP event.
- Dependencies: `libqtest`, `libqos` PCI, ICH9/TCO register definitions.
- Integration role: Regression suite for chipset watchdog logic and user-visible watchdog actions.
- Risks: Timing math and two-stage timeout handling are sensitive; manual device setup sequence is nontrivial.
- Study notes: `TestData` lifecycle (`test_init`/`test_end`) is central for reproducibility.

## `sources/virtualization-containers/qemu/tests/qtest/test-arm-mptimer.c`
- Purpose: Large ARM MPTimer conformance suite across oneshot/periodic modes, prescaler dynamics, zero-load corner cases, and mode switches.
- Important symbols/configuration: timer MMIO offsets, `TIMER_BLOCK_STEP`, scaled/nonscaled parameterization via `add_scaler_test()`.
- Dependencies: `libqtest-single`, qtest virtual clock.
- Integration role: Deep regression coverage of device timing and interrupt semantics for `vexpress-a9`.
- Risks: Extremely dense edge-case suite; subtle semantic changes can trigger many failures.
- Study notes: Start with helper semantics (`timer_load`, `timer_set_counter`, interrupt clear) before debugging individual scenario failures.

## `sources/virtualization-containers/qemu/tests/qtest/test-filter-buffer.c`
- Purpose: Verifies runtime `interval` change on `filter-buffer` immediately reschedules release timer.
- Important symbols/configuration: topology combining `filter-buffer` and `filter-redirector`; initial long interval then `qom-set` to short interval; virtual clock stepping.
- Dependencies: `libqtest`, Unix sockets, `qemu/iov`, `qemu/sockets`.
- Integration role: Regression for dynamic netfilter property update behavior.
- Risks: Socket setup/order and timing assumptions can race if connection handshake not stabilized.
- Study notes: Uses deliberate non-blocking recv (`EAGAIN`) to assert packet still buffered before interval change.

## `sources/virtualization-containers/qemu/tests/qtest/test-filter-mirror.c`
- Purpose: Basic validation that `filter-mirror` duplicates outgoing packet stream to chardev.
- Important symbols/configuration: socketpair backend/chardev, framed packet send (`len + payload`), query-status sync step.
- Dependencies: `libqtest`, socket/iov helpers.
- Integration role: Functional smoke test for mirror filter data path.
- Risks: Minimal coverage (single packet/path), limited error-path checking.
- Study notes: Good baseline for extending to bidirectional or multiple-packet sequencing tests.

## `sources/virtualization-containers/qemu/tests/qtest/test-filter-redirector.c`
- Purpose: Tests `filter-redirector` in TX/RX chains, runtime status toggling, startup `status=off`, and reconnect behavior.
- Important symbols/configuration: multi-filter topologies, QOM `status` property (`on/off`), select-timeout assertions for blocked path.
- Dependencies: `libqtest`, Unix sockets, iov send/recv, QMP.
- Integration role: Main behavioral coverage for redirector forwarding and control-plane state transitions.
- Risks: Uses filesystem socket-path templates and connection timing; can be flaky if not cleaned up.
- Study notes: Contains the richest redirector scenarios; use it to understand queue directionality (`queue=tx` vs `queue=rx`).

## `sources/virtualization-containers/qemu/tests/qtest/test-hmp.c`
- Purpose: Fuzz-like smoke test invoking many HMP commands on every machine type to catch crashes.
- Important symbols/configuration: static `hmp_cmds[]`, dynamic `help info` enumeration, verbose mode from `V`.
- Dependencies: `libqtest` HMP API, per-machine enumeration callback.
- Integration role: Broad CLI-surface stability test rather than strict functional validation.
- Risks: Blind command execution may hide semantic regressions (it only checks non-crash/termination).
- Study notes: Useful early warning for monitor command breakage after refactors.

## `sources/virtualization-containers/qemu/tests/qtest/test-netfilter.c`
- Purpose: QMP lifecycle tests for adding/removing filter objects and netdev removal interactions.
- Important symbols/configuration: `object-add/object-del` for `filter-buffer`; `netdev_del/netdev_add` with shared id.
- Dependencies: `libqtest-single`, QMP dictionary checks.
- Integration role: Control-plane regression for netfilter object management on a live netdev.
- Risks: Pure management-plane test; no data-path assertions.
- Study notes: Pair with filter-buffer/mirror/redirector functional tests for full coverage.

## `sources/virtualization-containers/qemu/tests/qtest/test-x86-cpuid-compat.c`
- Purpose: Validates x86 CPU model compatibility behavior for CPUID levels/features and CPU feature string parsing rules.
- Important symbols/configuration: `CpuidTestArgs`, `FeatureTestArgs`, `qom-get` of CPU properties (`level/xlevel/xlevel2`, `feature-words`, `filtered-features`), plus/minus parsing subprocess warnings.
- Dependencies: `libqtest-single`, QMP (`query-cpus-fast`, `qom-get`), QObject casting utilities.
- Integration role: Compatibility guardrail for legacy CPU model behavior and command-line feature semantics.
- Risks: Highly tied to model-specific expected constants and warning strings; can break with deliberate CPU model updates.
- Study notes: Distinguishes present vs filtered feature words; both are merged to evaluate effective feature visibility.

