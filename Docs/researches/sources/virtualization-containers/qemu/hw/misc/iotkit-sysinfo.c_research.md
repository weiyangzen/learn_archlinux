# Research: sources/virtualization-containers/qemu/hw/misc/iotkit-sysinfo.c

Source group: `group-036276-b12fb38a1ced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx6ul_ccm.c`
- **Purpose:** i.MX6UL CCM+ANALOG emulation focused on clock-tree behavior needed by timer/peripheral models.
- **Important symbols/config:** `ccm_mask[]`/`analog_mask[]` implement writable-bit filtering; many `imx6ul_ccm_get_*_clk()` helpers derive PLL/PFD/AHB/IPG/PER clocks; `imx6ul_ccm_reset()` seeds silicon-like reset values and forces PLL lock bits; `vmstate_imx6ul_ccm` migrates both register arrays.
- **Dependencies:** QEMU registerfield macros (`FIELD_EX32`), memory-region MMIO APIs, migration VMState, tracepoints, `IMXCCMClass::get_clock_frequency`.
- **Integration role:** Exposes one sysbus MMIO container split into CCM (offset `0x0`) and ANALOG (offset `0x4000`), and serves clock frequencies (`CLK_IPG`, `CLK_IPG_HIGH`, `CLK_32k`) to other i.MX devices.
- **Risks:** Partial model (many clocks unimplemented/default-0); potential divide-by-zero if PFD frac fields become 0; assert-based bounds checks can abort under invalid access in debug builds.
- **Study notes:** `_SET/_CLR/_TOG` shadow-register behavior is explicitly emulated by redirecting to base register indices.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx7_ccm.c`
- **Purpose:** Minimal i.MX7 CCM plus separate ANALOG/PMU block emulation.
- **Important symbols/config:** Generic `SET/CLR/TOG` pattern via `CCM_INDEX()` + low nibble opcode; `imx7_digprog_ops` enforces read-only `ANALOG_DIGPROG`; reset initializes many PLL regs and sets lock bits.
- **Dependencies:** SysBus MMIO, VMState for `ccm` and `analog/pmu`, `IMXCCMClass` clock callback, QEMU logging/trace.
- **Integration role:** Provides clock-frequency API, plus two emulated devices (`TYPE_IMX7_CCM`, `TYPE_IMX7_ANALOG`) mapped as machine peripherals.
- **Risks:** IPG/IPG_HIGH clock roots intentionally unimplemented and log guest errors; mostly register-level behavior without full clock-tree semantics.
- **Study notes:** ANALOG container has subregions at nonzero offsets (`0x60`, `0x200`, overlap `0x800` for DIGPROG), matching layout expectations.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx7_gpr.c`
- **Purpose:** Bare-minimum i.MX7 IOMUXC GPR block to satisfy guest shutdown/boot expectations.
- **Important symbols/config:** Register enum for GPR0..GPR22; read returns only `GPR22` PLL lock bit (`BIT(31)`), all else 0; writes are traced but not stateful.
- **Dependencies:** SysBus MMIO, trace/log infra.
- **Integration role:** Compatibility stub peripheral so software probing GPR registers can proceed.
- **Risks:** Highly incomplete behavior; any guest relying on writable GPR side effects will not work.
- **Study notes:** 64 KiB MMIO region is exposed even though only a tiny subset is meaningfully handled.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx7_snvs.c`
- **Purpose:** i.MX7 SNVS low-power RTC + shutdown trigger emulation.
- **Important symbols/config:** `tick_offset` + `qemu_clock_get_ns(rtc_clock)` produce running counter; implements `LPSRTCMR/LPSRTCLR` split counter writes using `deposit64`; `LPCR` write with `TOP|DP_EN` requests guest shutdown.
- **Dependencies:** RTC clock APIs, runstate/system shutdown API, VMState migration.
- **Integration role:** Supplies persistent-ish RTC count semantics and Linux poweroff path.
- **Risks:** Partial register coverage; writes to unhandled offsets are ignored; correctness depends on host RTC/time conversion assumptions.
- **Study notes:** On init, `tick_offset` is seeded from wall-clock (`qemu_get_timedate`) relative to virtual rtc clock.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx7_src.c`
- **Purpose:** i.MX7 System Reset Controller with CPU reset/start-stop control.
- **Important symbols/config:** `regs[SRC_MAX]` VMState; `SRC_A7RCR0` triggers `arm_reset_cpu()` and async reset-bit clear; `SRC_A7RCR1` toggles core1 via `arm_set_cpu_on/off` using `SRC_GPR3/GPR4` as boot address/context.
- **Dependencies:** ARM power-control helpers, async CPU work (`async_run_on_cpu`), registerfields macros, sysbus MMIO.
- **Integration role:** Bridges guest writes to actual QEMU CPU lifecycle actions.
- **Risks:** Asynchronous clear logic can be timing-sensitive; only subset of SRC effects modeled; trace call in write path logs `SRC_A7RCR0` regardless of target register (observability quirk).
- **Study notes:** Device description string says “i.MX6” in class init, likely a labeling typo in i.MX7 file.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx8mp_analog.c`
- **Purpose:** i.MX8MP ANALOG/PLL register block model with reset defaults.
- **Important symbols/config:** Large reset table for PLL controls; property `arm-pll-fdiv-ctl0-reset` customizes ARM PLL reset value; `ANALOG_DIGPROG` is read-only on write path.
- **Dependencies:** SysBus MMIO, VMState, qdev property framework, QEMU logging.
- **Integration role:** Provides ANAMIX register space needed by i.MX8MP machine/firmware/software probing.
- **Risks:** Mostly raw register emulation (no dynamic PLL math/lock behavior beyond forced lock bit at reset).
- **Study notes:** Single MMIO subregion inside a 64 KiB container at offset 0.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx8mp_ccm.c`
- **Purpose:** i.MX8MP CCM register block with basic clock query hook.
- **Important symbols/config:** Generic set/clear/toggle write semantics; `imx8mp_ccm_get_clock_frequency()` only returns fixed `CLK_32k` and `CLK_HIGH` (16 MHz), logs unimplemented for IPG-derived clocks.
- **Dependencies:** IMX CCM base class, VMState, sysbus MMIO, logging/trace.
- **Integration role:** Clock-provider interface for consumers like GPT while exposing CCM register storage.
- **Risks:** IPG/IPG_HIGH unresolved for device-specific roots; may break guests expecting accurate peripheral clocking.
- **Study notes:** Directly patterned after i.MX7 implementation with i.MX8MP constants/types.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx_ccm.c`
- **Purpose:** Abstract base class for i.MX CCM devices and shared PLL math helper.
- **Important symbols/config:** `imx_ccm_get_clock_frequency()` virtual dispatches to subclass; `imx_ccm_calc_pll()` computes frequency from packed PLL fields (`MFN/MFI/MFD/PD`) with signed 10-bit numerator handling.
- **Dependencies:** QOM type system (`TYPE_IMX_CCM` abstract), macros from header for PLL field extraction.
- **Integration role:** Common API surface so SoC-specific CCM models can be queried uniformly.
- **Risks:** Integer arithmetic truncation/rounding in PLL helper is intentional but approximate.
- **Study notes:** Debug logging is compile-time gated by `DEBUG_IMX_CCM`.

## FILE: `sources/virtualization-containers/qemu/hw/misc/imx_rngc.c`
- **Purpose:** Minimal i.MX RNGC/RNGB emulation sufficient for init/seed/self-test and random reads.
- **Important symbols/config:** Emulates key regs (`VER_ID`, `COMMAND`, `CONTROL`, `STATUS`, `FIFO`); async-like completion via bottom halves (`seed_bh`, `self_test_bh`); `qemu_guest_getrandom_nofail()` backs FIFO output.
- **Dependencies:** IRQ framework, BH scheduler, guest-random API, VMState.
- **Integration role:** Hardware RNG endpoint for guests requiring RNG driver bring-up.
- **Risks:** Error paths/statistical failures are not modeled; FIFO behavior is synthetic (“always full” semantics).
- **Study notes:** Interrupt masking follows `MASK_DONE`/`MASK_ERR` bits but error interrupt semantics are simplified.

## FILE: `sources/virtualization-containers/qemu/hw/misc/iommu-testdev.c`
- **Purpose:** PCI test device for exercising IOMMU/DMA translations and memory attributes.
- **Important symbols/config:** BAR0 MMIO control plane for DMA addresses/len/attrs/doorbell/result; `dma_as = pci_device_iommu_address_space()` for translated writes; verifies by reading physical memory and comparing payload pattern.
- **Dependencies:** PCI core, DMA/address-space APIs, MemTx attributes (`secure`, `space`), trace.
- **Integration role:** Test harness peripheral validating DMA path, attrs handling, and expected data observability.
- **Risks:** Readback uses `address_space_memory` at programmed GPA rather than same translated AS, so test assumes specific mapping model; vector of attr inconsistencies is only partially validated.
- **Study notes:** DMA is “armed then consumed once”; trigger is on read from `ITD_REG_DMA_TRIGGERING`.

## FILE: `sources/virtualization-containers/qemu/hw/misc/iosb.c`
- **Purpose:** Simple IOSB sysbus register block model (big-endian), mostly read/write latch behavior.
- **Important symbols/config:** Sparse register map at `0x00,0x100,...,0x600`; `regs[addr >> 8]`; reset sets `CONFIG=1` (BCLK 33MHz).
- **Dependencies:** SysBus MMIO, VMState migration, trace/log.
- **Integration role:** Supplies expected platform glue registers for machines that include IOSB.
- **Risks:** Unimplemented addresses only log and return 0; no functional coupling to downstream devices.
- **Study notes:** Endianness is `DEVICE_BIG_ENDIAN`, important for guest driver expectations.

## FILE: `sources/virtualization-containers/qemu/hw/misc/iotkit-secctl.c`
- **Purpose:** Arm IoTKit/SSE security controller modeling secure/non-secure PPC/MPC/MSC control and interrupt plumbing.
- **Important symbols/config:** Separate S and NS register blocks; extensive `REG32` map; per-PPC structs track `ns/sp/nsp` and drive GPIO outputs (`nonsec`, `ap`, irq control lines); version-dependent ID registers (`sse-version` property).
- **Dependencies:** MemTx attribute-capable MMIO handlers, GPIO in/out fabric, ARM SSE version helpers, VMState with subsections.
- **Integration role:** Central security attribution/permission mux between bus peripherals and security state in IoTKit-based machines.
- **Risks:** Some modeled register effects are simplified (e.g., bridge interrupts always 0); wrong wiring or PPC index assumptions can silently alter access control behavior.
- **Study notes:** Byte/halfword accesses are accepted and extracted; writes smaller than 32-bit are intentionally ignored with guest-error log.

## FILE: `sources/virtualization-containers/qemu/hw/misc/iotkit-sysctl.c`
- **Purpose:** Arm IoTKit/SSE system control block emulation (reset, clock dividers, CPUWAIT, INITSVTOR, power-control-related regs).
- **Important symbols/config:** Heavy `sse-version` branching (IoTKit vs SSE200 vs SSE300); `SWRESET` bit triggers system reset; `CPUWAIT` transitions can power up CPUs via `arm_set_cpu_on_and_reset`; INITSVTOR writes propagate to CPU `init-svtor` property.
- **Dependencies:** ARM power-control APIs, runstate reset API, QOM property access, VMState subsections by SSE variant.
- **Integration role:** Boot/reset orchestration and platform control register source for firmware/OS.
- **Risks:** Many registers are read-as-written with `LOG_UNIMP`; behavior may diverge from hardware side effects; lock semantics on SSE300 registers are partially modeled.
- **Study notes:** Implements both access validation and variant-specific “bad offset” behavior to match differing register layouts.

## FILE: `sources/virtualization-containers/qemu/hw/misc/iotkit-sysinfo.c`
- **Purpose:** Read-only IoTKit/SSE system info and ID register block.
- **Important symbols/config:** Properties seed `SYS_VERSION`, `SYS_CONFIG`, `IIDR`, `sse-version`; ID register arrays differ for SSE300 vs default.
- **Dependencies:** SysBus MMIO, SSE-version validator/property framework.
- **Integration role:** Firmware-visible configuration/version source with no mutable state.
- **Risks:** Invalid offsets only log guest errors; limited dynamic behavior by design.
- **Study notes:** No reset or VMState needed because all values are static properties.

## FILE: `sources/virtualization-containers/qemu/hw/misc/ivshmem-flat.c`
- **Purpose:** SysBus “flat” ivshmem device: shared memory + doorbell vectors via ivshmem server protocol.
- **Important symbols/config:** Synchronous handshake reads protocol/own ID/shmem fd; dynamic peer/vector tracking with `EventNotifier`; MMIO regs include `IVPOSITION` and `DOORBELL`; one output IRQ pulsed on incoming eventfd.
- **Dependencies:** Chardev message-fd channel, eventfd notifiers, shared RAM-from-fd mapping, sysbus MMIO/IRQ.
- **Integration role:** Lightweight inter-VM shared-memory transport endpoint (non-PCI variant).
- **Risks:** Process exits on socket read failure in `ivshmem_flat_recv_msg()` (`exit(1)`), harsh for embedding; vector bounds checks are limited in interrupt path.
- **Study notes:** Read of `ITD_REG_DMA_TRIGGERING` style behavior exists analogously here as read-side trigger only for specific MMIO register (`DMA` note not applicable); here doorbell is write-driven.

## FILE: `sources/virtualization-containers/qemu/hw/misc/ivshmem-pci.c`
- **Purpose:** Full-featured PCI ivshmem (`plain` and `doorbell`) with shared memory, peer eventfds, MSI-X/irqfd integration.
- **Important symbols/config:** Common state `IVShmemState`; server protocol ingest with dynamic peer resize; BAR0 regs + BAR2 shared RAM; feature bits (`IVSHMEM_IOEVENTFD`, `IVSHMEM_MSI`); migration blocked in peer mode (`master` logic).
- **Dependencies:** PCI/MSI-X, KVM irqfd routing, chardev message-fd protocol, hostmem backend or server fd mapping, migration blocker APIs.
- **Integration role:** Production ivshmem transport used for VM-to-VM shared memory and notification.
- **Risks:** Complex lifecycle/error paths; possible bug in cleanup `munmap(addr, memory_region_size(...) == -1)` (length expression looks incorrect); interrupt routing behavior depends on KVM/MSI-X state transitions.
- **Study notes:** Supports two provisioning modes: `memdev` (plain) or `chardev` server (doorbell with vectors).

## FILE: `sources/virtualization-containers/qemu/hw/misc/lasi.c`
- **Purpose:** HP-PARISC LASI chipset emulation: interrupt registers, RTC, and a few control registers.
- **Important symbols/config:** Address whitelist via `lasi_chip_mem_valid`; IRR/IMR/IPR/ICR/IAR state; reading IPR clears it; writing PCR value `0x02` triggers guest shutdown.
- **Dependencies:** SysBus MMIO with access-filter callback, endian-aware phys writes (`stl_be_phys`), runstate shutdown API, VMState.
- **Integration role:** Platform southbridge-like glue for parisc machines, including IRQ forwarding semantics.
- **Risks:** Many device sub-blocks are placeholders returning 0; limited side-effect modeling may hide guest bugs.
- **Study notes:** IRQ delivery writes interrupt vector info into system memory at `IAR`-derived location when enabled.

## FILE: `sources/virtualization-containers/qemu/hw/misc/led.c`
- **Purpose:** Generic single-LED device with GPIO-controlled on/off (intensity).
- **Important symbols/config:** Color-name validation table; `intensity_percent` clamped to 0..100; reset restores polarity-defined default; helper `led_create_simple()` constructs/configures child LED object.
- **Dependencies:** QOM/qdev properties, GPIO input callback, VMState for intensity, tracing.
- **Integration role:** Reusable visual/state indicator primitive for board models.
- **Risks:** Invalid `color` property fails realize; no timing/analog behavior beyond intensity scalar.
- **Study notes:** GPIO semantics include configurable active-high/low via `gpio-active-high`.

## FILE: `sources/virtualization-containers/qemu/hw/misc/mac_via.c`
- **Purpose:** Macintosh Quadra 800 VIA1/VIA2 integration around MOS6522, adding RTC/PRAM, ADB bus protocol handling, timers, and machine-specific quirks.
- **Important symbols/config:** Large bitfield/constants map; VIA1 implements RTC serial command parser and PRAM persistence via optional block backend; ADB state-machine with autopoll, timeout/SRQ signaling, and NetBSD workaround; timer calibration hacks for MacOS/A/UX.
- **Dependencies:** `mos6522` core device, ADB bus APIs, QEMU timers, block backend I/O, runstate shutdown, VMState with many internal fields.
- **Integration role:** Critical legacy chipset behavior for m68k Mac guest boot/input/timekeeping/poweroff correctness.
- **Risks:** Emulation includes heuristic hacks tied to guest behavior; complex state machine may regress with different OS timing; side effects depend on virtual-time cadence.
- **Study notes:** VIA2 power bit (`VIA2B_vPower` low when enabled as output) maps to guest shutdown request.

## FILE: `sources/virtualization-containers/qemu/hw/misc/max78000_aes.c`
- **Purpose:** MAX78000 AES accelerator emulation with FIFO-style data ingress/egress and AES-128/192/256 modes.
- **Important symbols/config:** Registers `CTRL/STATUS/INTFL/INTEN/FIFO/KEY_*`; `max78000_aes_do_crypto()` chooses key size and op type (`encrypt/decrypt/internal-key decrypt`); status bits track input/output FIFO fullness.
- **Dependencies:** QEMU crypto AES API (`AES_set_*`, `AES_encrypt/decrypt`), VMState including serialized `AES_KEY` internal round keys.
- **Integration role:** Hardware crypto peripheral for MAX78000 SoC models and firmware tests.
- **Risks:** IRQ line is initialized but not actively raised/lowered in this file despite `intfl/inten`; limited register coverage (no explicit INTEN write handling); behavior may diverge from real interrupt semantics.
- **Study notes:** Data/key words are stored/read big-endian inside FIFOs/arrays even though MMIO is little-endian.

