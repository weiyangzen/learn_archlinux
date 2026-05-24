# Research: sources/virtualization-containers/qemu/hw/ppc/pnv_nest_pervasive.c

Source group: `group-036306-cc8ef453fd62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_mpipl.c`
- **Purpose:** Emulates PowerNV MPIPL/fadump flow: preserve selected RAM and CPU register state across guest reset, then write preserved metadata back for next boot.
- **Key symbols/config:** `MDST/MDDT/MDRT/PROC_DUMP_*` relocated offsets, `pnv_mpipl_preserve_mem()`, `do_store_cpu_regs()`, `pnv_mpipl_preserve_cpu_state()`, `pnv_mpipl_write_mdrt()`, `pnv_mpipl_write_cpu_state()`, `do_mpipl_preserve()`, `do_mpipl_write()`.
- **Dependencies:** Global memory `address_space_memory`, big-endian conversions, CPU iteration (`CPU_FOREACH`), runstate reset API, `PnvMachineState.mpipl_state`.
- **Integration role:** Called from SBE MPIPL trigger path; stages data for skiboot/firmware to consume after reset.
- **Risks:** Partial-copy failures are silently skipped from MDRT; code stores MDRT src/dst after chunk loop increments; assumes guest reset does not clear RAM; endian/HRMOR handling must match firmware tables exactly.
- **Study notes:** Cross-check `NUM_REGS_PER_CPU` vs register list assertions; validate proc-dump write address semantics; stress-test large region copy and allocation failure paths.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_n1_chiplet.c`
- **Purpose:** Models POWER10 N1 chiplet subset: nest pervasive child + a few PB EQ/ES SCOM registers.
- **Key symbols/config:** `PB_SCOM_EQ0_HP_MODE2_CURR`, `PB_SCOM_ES3_MODE`, `pnv_n1_chiplet_pb_scom_{eq,es}_{read,write}` and ops tables.
- **Dependencies:** `pnv_xscom_region_init()`, `TYPE_PNV_NEST_CHIPLET_PERVASIVE`, QOM realize/type registration.
- **Integration role:** Exposes chiplet SCOM windows to the chip XSCOM fabric.
- **Risks:** Very limited register coverage; unknown accesses log `LOG_UNIMP` and return all-ones.
- **Study notes:** Compare modeled offsets with hardware/firmware usage to prioritize missing registers.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_nest_pervasive.c`
- **Purpose:** Common nest-chiplet pervasive control register model (control/config/status/mask/protect/atomic).
- **Key symbols/config:** `CPLT_CONF*`, `CPLT_STAT0`, `CPLT_MASK0`, `CPLT_PROTECT_MODE`, `CPLT_ATOMIC_CLOCK`, OR/CLEAR register semantics in read/write handlers.
- **Dependencies:** `PnvNestChipletPervasive` state, XSCOM memory-region ops.
- **Integration role:** Reusable child device for nest chiplets (e.g., N1), providing shared SCOM behavior.
- **Risks:** Mostly storage-only semantics; write-only reads and unknown accesses are soft-failed/logged.
- **Study notes:** Confirm expected side effects for control bits currently treated as plain registers.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_nmmu.c`
- **Purpose:** Minimal nest MMU model with one PTCR register and DT publication.
- **Key symbols/config:** `NMMU_XLAT_CTL_PTCR`, `ptcr` field, `pnv_nmmu_dt_xscom()` (`compatible = "ibm,power9-nest-mmu"`), properties `nmmu_id` + `chip`.
- **Dependencies:** XSCOM interface, FDT/libfdt helpers.
- **Integration role:** Adds nMMU node/register block to chip topology and firmware device tree.
- **Risks:** Functionality is register-level only; no deeper MMU behavior here.
- **Study notes:** Trace where `ptcr` is consumed elsewhere to assess behavioral completeness.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_occ.c`
- **Purpose:** OCC emulation: P8/P9/P10 OCC SCOM registers, sensor SRAM facade, OCC-OPAL HOMER shared-memory protocol, and timer-driven command handling.
- **Key symbols/config:** OCCMISC/OCCFLG register sets, `pnv_occ_sram_ops`, packed structs (`occ_pstate_table`, `occ_dynamic_data`, command/response buffers), `OCC_POLL_MS`, command `0xD1` (set power cap).
- **Dependencies:** XSCOM regions, HOMER link (`PnvHomer`), global memory read/write, timer API, PSI IRQ GPIO.
- **Integration role:** Per-chip power-management/control endpoint that firmware/OPAL polls and commands via HOMER shared memory.
- **Risks:** Many commands/registers unimplemented; simplified IRQ and OCC behavior; static synthetic pstate tables; some error paths suppress detailed reporting (`errp == NULL`).
- **Study notes:** Validate endian correctness in packed shared structs and compare supported command set to skiboot expectations.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_pnor.c`
- **Purpose:** Simple PNOR flash model backed by RAM buffer, optionally persisted to a block backend.
- **Key symbols/config:** `pnv_pnor_read/write/update`, sector-aligned `blk_pwrite`, properties `size` (default `128 * MiB`) and `drive`.
- **Dependencies:** QEMU block layer (`blk_*`), memory-region MMIO callbacks.
- **Integration role:** Provides firmware flash storage window for PowerNV machines.
- **Risks:** Endianness is marked TODO; writes are byte-level with post-write sector flush; full flash image resident in memory.
- **Study notes:** Check bounds and write-frequency behavior under guest flash workloads.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_psi.c`
- **Purpose:** PSI host-bridge emulation across P8/P9/P10, including MMIO/XSCOM register banks, interrupt routing, BAR mapping, DT generation, and migration state.
- **Key symbols/config:** `PSIHB_*` register map, `pnv_psi_set_bar()`, `pnv_psi_set_xivr()`, P8 ICS path, P9 XIVE source/ESB path, `vmstate_pnv_psi`.
- **Dependencies:** ICS/XIVE frameworks, system memory subregion mapping, XSCOM interface, reset and VMState machinery.
- **Integration role:** Central interrupt bridge between OCC/SBE/FSI/etc. and CPU interrupt controllers; exposes firmware-visible PSI nodes.
- **Risks:** Known approximations (pending-bit/EOI behavior, IRSN masking semantics, FSP MMIO TODO); multiple generation-specific code paths increase regression surface.
- **Study notes:** Review P8 vs P9/P10 behavioral differences and migration post-load ESB remap logic.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_sbe.c`
- **Purpose:** Partial SBE model for P9/P10: control + mailbox/doorbell protocol, timer command, and MPIPL-related commands/hooks.
- **Key symbols/config:** mailbox regs `PSU_HOST_SBE_MBOX_REG0..7`, doorbell bits, commands (`SBE_CMD_CONTROL_TIMER`, `SBE_CMD_STASH_MPIPL_CONFIG`), control bits `S0/S1`.
- **Dependencies:** `pnv_mpipl` APIs, timers, PSI IRQ line, machine state access.
- **Integration role:** Firmware-facing mailbox endpoint; can stash `skiboot_base` and trigger MPIPL preserve/reset flow.
- **Risks:** Narrow command coverage; many unimplemented responses; S0 path may reboot immediately after side effects.
- **Study notes:** Verify protocol sequencing (ACK/RESP bits and mailbox response fields) against host firmware behavior.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/pnv_xscom.c`
- **Purpose:** Implements PowerNV XSCOM bus dispatch, default register fallbacks, per-chip subregion plumbing, and XSCOM DT subtree creation.
- **Key symbols/config:** `xscom_read()/xscom_write()`, `pnv_xscom_pcba()`, `pnv_xscom_init()`, `pnv_xscom_add_subregion()`, `pnv_xscom_region_init()`, DT walker `pnv_dt_xscom()`.
- **Dependencies:** `PnvChip` class callbacks, address-space load/store, FDT/libfdt.
- **Integration role:** Core interconnect used by all PowerNV chiplet/controller SCOM models.
- **Risks:** Unhandled accesses often become all-ones or ignored writes; CPU completion TODOs for non-CPU accesses.
- **Study notes:** Track chip-specific PCBA translation rules when debugging register addressing.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc.c`
- **Purpose:** Generic PPC hardware support: IRQ pin adapters per CPU family, TB/DEC/HDEC/PURR timing, migration timebase handling, and DCR registration infrastructure.
- **Key symbols/config:** `ppc_set_irq()`, per-family `*_set_irq`, TB conversion helpers (`ns_to_tb`, `tb_to_ns_round_up`), decrementer store/load paths, `ppc_dcr_*` APIs, `vmstate_ppc_timebase`.
- **Dependencies:** CPU core state, KVM hooks, timers, VM migration/runstate.
- **Integration role:** Foundational runtime used by PPC CPUs/boards/SoCs for interrupts and timing correctness.
- **Risks:** High complexity and architecture-specific edge cases (level vs edge decrementer, KVM vs TCG, replay/migration timing).
- **Study notes:** Focus on DEC/HDEC semantics and reset/migration interactions when diagnosing timer/interrupt bugs.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc440.h`
- **Purpose:** Shared 440 declarations for SoC helper init functions.
- **Key symbols/config:** `ppc4xx_l2sram_init`, `ppc4xx_cpr_init`, `ppc4xx_sdr_init`, `ppc4xx_ahb_init`, `ppc4xx_dma_init`.
- **Dependencies:** `hw/ppc/ppc.h`.
- **Integration role:** Header glue between 440 board/SoC source units.
- **Risks:** None in this file; behavior resides in implementation units.
- **Study notes:** Map each helper to its DCR block in `ppc440_uc.c`.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc440_bamboo.c`
- **Purpose:** Board model for PPC440 Bamboo: CPU bring-up, interrupts, SDRAM/PCI/serial wiring, kernel/initrd/DT boot path.
- **Key symbols/config:** fixed load addresses (`KERNEL_ADDR`, `FDT_ADDR`, `RAMDISK_ADDR`), PCI windows, `bamboo_load_device_tree()`, `main_cpu_reset()`, machine type `"bamboo"`.
- **Dependencies:** PPC4xx devices (UIC, SDRAM DDR, PCI host), DT helpers, image loaders.
- **Integration role:** End-to-end machine assembly for running 440EP guest firmware/kernel.
- **Risks:** Hardcoded frequencies/addresses, no KVM support, minimal TLB setup assumptions.
- **Study notes:** Validate DT mutation and boot register conventions (`r3=FDT_ADDR`, stack pointer setup).

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc440_uc.c`
- **Purpose:** Implements several PPC440/460 embedded controllers: L2SRAM/L2 cache stubs, CPR/SDR/AHB DCR blocks, DMA engine, and partial PCIe host.
- **Key symbols/config:** large DCR enum groups, DMA control bits (`DMA0_CR_*`), `PPC460EXPCIEState` and PEGPL register set.
- **Dependencies:** PPC DCR framework, physical memory map/unmap APIs, PCIe host infra.
- **Integration role:** Supplies SoC-level peripheral behavior used by 440/460 machine models.
- **Risks:** Significant stubbed/no-op register handling; DMA emulation is simplistic and synchronous; PCIe explicitly incomplete.
- **Study notes:** Prioritize DMA data-path correctness and PCIe DCR-to-MMIO mapping when extending functionality.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc4xx_devs.c`
- **Purpose:** Shared PPC4xx DCR-based devices: MAL, PLB arbiter, EBC, plus common DCR-device base helpers.
- **Key symbols/config:** MAL register set (`MAL0_*`), PLB/EBC DCR handlers, `ppc4xx_dcr_register()` / `ppc4xx_dcr_realize()`, type table `ppc4xx_types`.
- **Dependencies:** `Ppc4xxDcrDeviceState`, sysbus IRQ wiring, qdev properties.
- **Integration role:** Reusable building blocks for PPC4xx SoCs and board compositions.
- **Risks:** Mostly register emulation with limited behavioral side effects; several writes are ignored by design.
- **Study notes:** Check per-board IRQ wiring and MAL channel counts to ensure guest-visible consistency.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc4xx_sdram.c`
- **Purpose:** PPC4xx SDRAM controller models (DDR and DDR2) plus common RAM bank-splitting/mapping helpers.
- **Key symbols/config:** `ppc4xx_sdram_banks()`, `sdram_bank_set_bcr()`, DDR/DDR2 BCR encode/decode helpers, DCR handlers, enable helpers (`ppc4xx_sdram_ddr_enable`, `ppc4xx_sdram_ddr2_enable`).
- **Dependencies:** memory-region alias/container mapping, DCR registration, optional ECC IRQ.
- **Integration role:** Mediates how guest firmware enables/configures RAM banks and maps system RAM.
- **Risks:** Strict bank-size constraints; dynamic map/unmap behavior depends on controller enable bits; many controller registers are simplified constants.
- **Study notes:** Test RAM size/bank combinations and controller enable transitions; verify DDR vs DDR2 behavior expected by each 4xx SoC.

