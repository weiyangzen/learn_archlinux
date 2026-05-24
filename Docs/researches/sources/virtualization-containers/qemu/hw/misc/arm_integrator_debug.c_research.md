# Research: sources/virtualization-containers/qemu/hw/misc/arm_integrator_debug.c

Source group: `group-036274-466524ba0c34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/hw/misc/Kconfig](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/Kconfig)
- **Purpose:** Build-time feature gating for `hw/misc` devices.
- **Important symbols/config:** Large set of SoC/peripheral toggles (`A9SCU`, `ARM11SCU`, `ALLWINNER_*`, `ASPEED_*`, `IVSHMEM_*`, `PVPANIC_*`, etc.), with `select` chains for composite devices (`MACIO`, `LASI`, `MAC_VIA`).
- **Dependencies:** Enforces bus/feature prerequisites (`ISA_BUS`, `PCI`, `I2C`, `LINUX`, `TCG`, `MSI_NONBROKEN`, `IVSHMEM`).
- **Integration role:** Controls which device models compile and whether test devices default on (`default y if TEST_DEVICES`).
- **Risks/study notes:** `select` can pull transitive features implicitly; review platform configs to avoid unexpected device inclusion.

### [sources/virtualization-containers/qemu/hw/misc/a9scu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/a9scu.c)
- **Purpose:** Cortex-A9 MPCore SCU MMIO model.
- **Important symbols/config:** `A9_SCU_CPU_MAX=4`; registers at `0x00/0x04/0x08/...`; `num-cpu` property; VMState saves `control` and `status`.
- **Dependencies:** SysBus MMIO, QOM/QDev props, migration (`vmstate`), logging.
- **Integration role:** Provides expected SCU control/config registers for A9-based board boot code.
- **Risks/study notes:** Many registers are RAZ/WI or unimplemented; behavior is minimal (no cache model), so guest software relying on full SCU semantics may diverge.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-a10-ccm.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-a10-ccm.c)
- **Purpose:** Allwinner A10 clock control module register block emulation.
- **Important symbols/config:** Fixed register map and reset constants (`REG_PLL*`, `REG_OSC24M_CFG`, `REG_CPU_AHB_APB0_CFG`); `regs[]` persisted in VMState.
- **Dependencies:** SysBus MMIO, migration, logging.
- **Integration role:** Supplies clock/PLL register read-write behavior expected by A10 firmware/kernel init.
- **Risks/study notes:** Mostly stateful register storage without clock-tree effects; unimplemented offsets logged only.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-a10-dramc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-a10-dramc.c)
- **Purpose:** A10 DRAM controller register emulation.
- **Important symbols/config:** Key regs `REG_SDR_CCR`, `REG_SDR_ZQCR0`, `REG_SDR_ZQSR`; clears init/training bits to simulate completion; sets ZCAL done.
- **Dependencies:** SysBus MMIO, VMState array persistence.
- **Integration role:** Lets boot code observe DRAM init/calibration as “completed.”
- **Risks/study notes:** Simplified completion model; no timing/failure paths.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-cpucfg.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-cpucfg.c)
- **Purpose:** Allwinner CPU configuration/reset control block, including secondary CPU bring-up.
- **Important symbols/config:** `entry_addr`, `gen_ctrl`, `super_standby`; writes to `CPUx_RST_CTRL` call `arm_set_cpu_on(...)` at EL3.
- **Dependencies:** ARM power-control helpers, CPU lookup APIs, tracing, VMState.
- **Integration role:** Critical for SMP boot flow (release/reset secondary cores).
- **Risks/study notes:** Assumes immediate success path; multiple registers are stubs/constant-return; boot correctness depends on CPU IDs and `entry_addr` sequencing.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-h3-ccu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-h3-ccu.c)
- **Purpose:** H3 clock control unit model.
- **Important symbols/config:** `REG_PLL_*`, `REG_DRAM_CFG`; on write, sets PLL lock when enable bit set, clears DRAM update bit.
- **Dependencies:** SysBus, VMState, logging.
- **Integration role:** Emulates enough PLL/clock register semantics for guest init code progression.
- **Risks/study notes:** Largely register-level emulation; no real clock propagation or rate impact.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-h3-dramc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-h3-dramc.c)
- **Purpose:** H3 DRAM controller with bootloader RAM-size autodetect assistance.
- **Important symbols/config:** Three MMIO banks (`dramcom`, `dramctl`, `dramphy`), `ram-addr`/`ram-size` properties, row-mirror alias logic.
- **Dependencies:** System memory mapping APIs (`memory_region_*`, `get_system_memory()`), VMState, tracing.
- **Integration role:** Supports U-Boot-style row/bank/page probing by mirroring behavior.
- **Risks/study notes:** Realize hard-exits on unsupported RAM sizes; emulates detection heuristics, not full DRAM timing/controller internals.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-h3-sysctrl.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-h3-sysctrl.c)
- **Purpose:** Small H3 system-control register block.
- **Important symbols/config:** `REG_VER`, `REG_EMAC_PHY_CLK`; version is read-only by write handler.
- **Dependencies:** SysBus MMIO + VMState.
- **Integration role:** Provides expected control/status registers for board and EMAC PHY clock config.
- **Risks/study notes:** Very thin model; missing side effects beyond register storage.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-r40-ccu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-r40-ccu.c)
- **Purpose:** R40 CCU model with broader PLL set.
- **Important symbols/config:** Handles `REG_DRAM_CFG` update-clearing and PLL enable->lock behavior, including DDR1 special handling.
- **Dependencies:** SysBus MMIO, VMState.
- **Integration role:** Supplies firmware-visible CCU state for R40 boot and driver probing.
- **Risks/study notes:** Unimplemented writes logged; functionality is mostly status emulation, not dynamic clocks.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-r40-dramc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-r40-dramc.c)
- **Purpose:** R40 DRAM controller model with auto-detection and dual-rank detection simulation.
- **Important symbols/config:** Virtual DDR chip table (`256/512/1024 MiB`), `detect_cells` region, `dram_high` timeout region, row/bank/col mapping.
- **Dependencies:** Address-space overlays, bit extraction helpers, VMState, tracing.
- **Integration role:** Emulates U-Boot DRAM geometry/rank probing behavior on R40.
- **Risks/study notes:** Global static `dram_autodetect_cells` could couple instances; unsupported sizes `exit(1)`; only single-rank effectively modeled.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-sid.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-sid.c)
- **Purpose:** Allwinner SID (security ID / eFuse-like ID readout) emulation.
- **Important symbols/config:** `identifier` UUID property; write to `PRCTL` with lock+write selects 32-bit chunk into `RDKEY`.
- **Dependencies:** QOM properties (`UUID`), VMState persists control/rdkey/identifier.
- **Integration role:** Exposes stable board identity words for software expecting SID reads.
- **Risks/study notes:** Simplified command protocol; only narrow subset of SID behavior.

### [sources/virtualization-containers/qemu/hw/misc/allwinner-sramc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/allwinner-sramc.c)
- **Purpose:** Allwinner SRAM controller base + R40-specific subclass.
- **Important symbols/config:** `sram_version_code` class field, gated `REG_SRAM_VER` read via `SRAM_VER_READ_ENABLE`, soft entry register support.
- **Dependencies:** QOM class inheritance and VMState.
- **Integration role:** Provides SoC-specific SRAM controller identity/control for firmware.
- **Risks/study notes:** Minimal behavioral logic; reset behavior keyed only by known version code.

### [sources/virtualization-containers/qemu/hw/misc/applesmc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/applesmc.c)
- **Purpose:** ISA Apple SMC port-IO emulation used by x86 Apple guests.
- **Important symbols/config:** Command/data/error ports, key-value store (`AppleSMCData`), `osk` and `iobase` properties, ACPI AML exposure (`APP0001`).
- **Dependencies:** ISA I/O ports, ACPI AML interface, QLIST key database.
- **Integration role:** Implements minimal SMC command flow for OS key retrieval (`OSK0/OSK1`) and basic status signaling.
- **Risks/study notes:** Only `READ_CMD` path is effectively handled; no IRQ implementation; dummy OSK fallback is insecure/non-functional for real macOS licensing flows.

### [sources/virtualization-containers/qemu/hw/misc/arm11scu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/arm11scu.c)
- **Purpose:** ARM11 MPCore SCU stub.
- **Important symbols/config:** `num-cpu` property, basic control/config register handling.
- **Dependencies:** SysBus MMIO, QDev props.
- **Integration role:** Provides expected SCU MMIO surface for ARM11 MPCore platforms.
- **Risks/study notes:** No VMState/reset-specific state persistence, no cache behavior; several accesses just log guest errors.

### [sources/virtualization-containers/qemu/hw/misc/arm_integrator_debug.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/arm_integrator_debug.c)
- **Purpose:** Stub for Integrator board debug/LED/switch registers.
- **Important symbols/config:** Large MMIO window (`0x1000000`), limited offset decode.
- **Dependencies:** SysBus MMIO + logging.
- **Integration role:** Avoids unassigned-memory behavior for this board region.
- **Risks/study notes:** Mostly returns/ignores values with `LOG_UNIMP`; low functional fidelity.

### [sources/virtualization-containers/qemu/hw/misc/arm_l2x0.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/arm_l2x0.c)
- **Purpose:** Dummy PL310/L2x0 cache controller model.
- **Important symbols/config:** Key regs (`ctrl`, `aux_ctrl`, `tag_ctrl`, `data_ctrl`, filters), fixed `CACHE_ID`, `cache-type` property, VMState.
- **Dependencies:** SysBus MMIO, migration.
- **Integration role:** Satisfies software touching L2 controller registers; cache ops window treated as complete.
- **Risks/study notes:** No real cache implementation; returns synthetic cache type derived from `aux_ctrl`.

### [sources/virtualization-containers/qemu/hw/misc/arm_sysctl.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/arm_sysctl.c)
- **Purpose:** RealView/Versatile/VExpress system control block with board-dependent semantics.
- **Important symbols/config:** `sys_id`-driven board behavior, lock/reset logic, `SYS_CFG*` command handling, clock/voltage arrays, GPIO lines for MMC status.
- **Dependencies:** Runstate APIs (shutdown/reset requests), IRQ/GPIO, VMState (versioned), property arrays.
- **Integration role:** Central board control path for clocks, reset, CLCD mux, VExpress config transactions.
- **Risks/study notes:** Many registers are stubs; behavior is board-ID sensitive and easy to regress if `sys_id`/properties mismatch.

### [sources/virtualization-containers/qemu/hw/misc/armsse-cpu-pwrctrl.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/armsse-cpu-pwrctrl.c)
- **Purpose:** Arm SSE CPU power-control register block.
- **Important symbols/config:** `CPUPWRCFG` RW state; PID/CID identification registers; VMState stores `cpupwrcfg`.
- **Dependencies:** SysBus, registerfields helpers, tracing.
- **Integration role:** Exposes expected peripheral ID and config surface for Corstone/SSE software.
- **Risks/study notes:** `CPUPWRCFG` behavior explicitly unimplemented beyond storing value.

### [sources/virtualization-containers/qemu/hw/misc/armsse-cpuid.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/armsse-cpuid.c)
- **Purpose:** SSE CPU identity register block.
- **Important symbols/config:** Read-only `CPUID` property + fixed PID/CID; accepts 1..4-byte accesses.
- **Dependencies:** SysBus MMIO, registerfields, qdev property plumbing.
- **Integration role:** Supplies firmware/OS-visible CPUID identity source in SSE subsystems.
- **Risks/study notes:** No VMState/reset (by design: immutable to guest); writes always guest-error.

### [sources/virtualization-containers/qemu/hw/misc/armsse-mhu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/armsse-mhu.c)
- **Purpose:** SSE Message Handling Unit emulation with two interrupt channels.
- **Important symbols/config:** `CPU0/1INTR_{STAT,SET,CLR}`, `INTR_MASK=0xf`, dual IRQ outputs, VMState for intr bits.
- **Dependencies:** SysBus MMIO + IRQ wiring, migration, tracing.
- **Integration role:** Models mailbox-style inter-CPU interrupt signaling.
- **Risks/study notes:** Simplified bitmask behavior; no FIFO/message payload semantics.

### [sources/virtualization-containers/qemu/hw/misc/armv7m_ras.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/armv7m_ras.c)
- **Purpose:** Minimal Armv7-M RAS block.
- **Important symbols/config:** Implements `ERRIIDR` and `ERRDEVID`; rejects user-mode MMIO (`attrs.user`).
- **Dependencies:** `read_with_attrs/write_with_attrs` memory ops, logging.
- **Integration role:** Provides architectural presence so software can probe minimal RAS support.
- **Risks/study notes:** Almost all registers unimplemented; no state/migration needed.

### [sources/virtualization-containers/qemu/hw/misc/aspeed_hace.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_hace.c)
- **Purpose:** ASPEED hash/crypto engine with detailed hashing paths (direct and SG, incl. accumulate mode).
- **Important symbols/config:** `R_HASH_*`, `R_STATUS`, algorithm masks/map, SG entry parsing, optional 64-bit DMA on AST2700, per-SoC class masks and quirks.
- **Dependencies:** QEMU crypto hash API, address-space DMA mapping, IRQs, VMState (`total_req_len`), linked DRAM `MemoryRegion`.
- **Integration role:** Offloads guest hashing workflows and IRQ completion behavior across AST24xx/25xx/26xx/10x0/27x0 variants.
- **Risks/study notes:** Crypto command path largely unimplemented; careful unmap/error handling exists but complexity is high (padding detection, SG bounds, overflow checks).

### [sources/virtualization-containers/qemu/hw/misc/aspeed_lpc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_lpc.c)
- **Purpose:** ASPEED LPC controller focusing on KCS channels and IRQ aggregation.
- **Important symbols/config:** HICR/IDR/ODR/STR register map, per-channel enable/IBF interrupt logic, QOM properties (`idrX/odrX/strX`) as host hooks.
- **Dependencies:** SysBus MMIO + multiple IRQ lines + GPIO input, VMState.
- **Integration role:** Bridges BMC-host KCS/IPMI-style mailbox behavior for up to 4 channels.
- **Risks/study notes:** Register side effects are subtle (IBF/OBF flag clear/set timing); incorrect channel enable bits can silently disable IRQ signaling.

### [sources/virtualization-containers/qemu/hw/misc/aspeed_ltpi.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_ltpi.c)
- **Purpose:** ASPEED LTPI controller skeleton with 3 MMIO sub-blocks (`ctrl/phy/top`).
- **Important symbols/config:** Composite container region, default reset values for link management and PHY mode, full register arrays in VMState.
- **Dependencies:** SysBus MMIO subregions, migration.
- **Integration role:** Provides register space required by newer firmware even with minimal behavioral emulation.
- **Risks/study notes:** Nearly all accesses are plain read/write state; no protocol/link-state machine yet.

### [sources/virtualization-containers/qemu/hw/misc/aspeed_peci.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_peci.c)
- **Purpose:** Simplified PECI controller.
- **Important symbols/config:** `PECI_CMD.FIRE`, interrupt status/control, immediate completion writes success completion code (`0x40`) to RX/TX data regs.
- **Dependencies:** SysBus MMIO and IRQ, registerfields macros, tracing.
- **Integration role:** Allows guest PECI drivers to complete command/interrupt flows.
- **Risks/study notes:** No real PECI transaction model; command firing blocked if status uncleared (guest must ACK IRQ correctly).

### [sources/virtualization-containers/qemu/hw/misc/aspeed_pwm.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_pwm.c)
- **Purpose:** Basic ASPEED PWM register block.
- **Important symbols/config:** Flat `regs[]`, out-of-bounds checks, VMState persistence.
- **Dependencies:** SysBus MMIO + IRQ line, migration.
- **Integration role:** Supplies programmable PWM register interface for SoC models.
- **Risks/study notes:** No waveform/timing/fan-control side effects; mostly storage semantics.

### [sources/virtualization-containers/qemu/hw/misc/aspeed_sbc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_sbc.c)
- **Purpose:** ASPEED secure boot controller with OTP command handling.
- **Important symbols/config:** Command opcodes (`READ/WRITE/PROG`), status/QSR bits, optional embedded OTP child device (`has_otp`), properties `emmc-abr` and `signing-settings`.
- **Dependencies:** Address-space access to OTP, child object realization, VMState.
- **Integration role:** Models secure-boot/OTP control path used by firmware provisioning and boot validation flows.
- **Risks/study notes:** Some reset bit handling looks suspicious (`&=` used where bit-setting seems intended); command coverage is narrow and mode handling is limited.

### [sources/virtualization-containers/qemu/hw/misc/aspeed_scu.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/misc/aspeed_scu.c)
- **Purpose:** Major multi-generation ASPEED SCU implementation (AST2400/2500/2600/1030/2700 + 2700 SCUIO).
- **Important symbols/config:** Very large register maps, per-generation reset tables, protection key lock logic, HPLL/APB frequency computation hooks, strap/silicon-rev properties, per-generation `MemoryRegionOps`.
- **Dependencies:** QOM class polymorphism (`AspeedSCUClass`), VMState, random source for RNG regs, board code consuming APB frequency.
- **Integration role:** Core SoC control plane for clocks, resets, straps, IDs, and many firmware-visible side effects; foundational for most ASPEED machines.
- **Risks/study notes:** High complexity and divergent generation behaviors; some AST2700 paths are intentionally unhandled/log-only, so guest expectations may exceed current implementation.

