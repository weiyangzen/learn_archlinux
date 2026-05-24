# Research: sources/virtualization-containers/qemu/hw/ppc/prep_systemio.c

Source group: `group-036307-89c8032cc768`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppc_booke.c`
- **Purpose:** BookE timer/TLB support for embedded PPC CPUs in QEMU, including decrementer, fixed-interval timer (FIT), and watchdog timer (WDT) behavior.
- **Important symbols/config:** `booke_set_tlb()`, `store_booke_tcr()`, `store_booke_tsr()`, `ppc_booke_timers_init()`, TCR/TSR bit macros (`TCR_*`, `TSR_*`), `booke_timer_t`, `PPC_TIMER_E500`, `PPC_TIMER_PPE`.
- **Dependencies:** `CPUPPCState` SPRs, `ppc_tb_t` timebase helpers, QEMU virtual clock/timers, IRQ injection via `ppc_set_irq()`, KVM hooks (`kvmppc_set_tcr`, `kvmppc_clear_tsr_bits`, `kvmppc_booke_watchdog_enable`).
- **Integration role:** Central timing backend for BookE-family machines (`sam460ex`, PPE test machine, e500-style guests), with reset + VM runstate handlers.
- **Risks/limitations:** WDT callback has explicit `TODO` (incomplete watchdog semantics); timer scheduling clamps granularity to ms and saturates on overflow; watchdog state is cleared on runstate transitions, which avoids false exits but may hide edge behaviors.
- **Study notes:** Follow flow `ppc_booke_timers_init -> timer callbacks -> TSR bits -> booke_update_irq`; compare e500 extension field handling in `booke_get_fit_target()` / `booke_get_wdt_target()` vs non-e500 lookup tables.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppce500_spin.c`
- **Purpose:** Implements ePAPR spin-table interface to release secondary e500 CPUs when QEMU acts like firmware.
- **Important symbols/config:** `SpinInfo` table (`addr`, `r3`, `pir`), `MAX_CPUS=32`, MMIO device `TYPE_E500_SPIN`, `spin_write()/spin_read()`, `spin_kick()`.
- **Dependencies:** SysBus MMIO framework, PPC BookE 2.06 TLB helpers (`booke206_get_tlbm`, `booke206_set_tlb`), CPU threading helpers (`run_on_cpu`, `cpu_resume`).
- **Integration role:** Firmware-facing boot coordination primitive for SMP bring-up on e500v2/ePAPR systems.
- **Risks/limitations:** Trigger depends on guest writing `addr` with bit0 cleared; partial MMIO writes can cause sequencing hazards; fixed 64 MiB initial mapping may not match all bootloader expectations.
- **Study notes:** Check how platform code maps this MMIO region and initializes per-CPU spin entries; verify assumptions around endianness (`DEVICE_BIG_ENDIAN`) and packed struct layout.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/ppe42_machine.c`
- **Purpose:** Minimal test machine for IBM PPE42 variants.
- **Important symbols/config:** `TYPE_PPE42_MACHINE`, embedded `PowerPCCPU`, RAM limit `<=512 KiB`, default CPU `PPE42XM`, `ppc_booke_timers_init(cpu, 37500000, PPC_TIMER_PPE)`.
- **Dependencies:** Generic machine framework, PPC CPU realize/reset, BookE timers, system memory map.
- **Integration role:** Small harness machine for PPE42 functional testing and bring-up.
- **Risks/limitations:** No KVM support; hard process exits on invalid config; very constrained memory model and fixed RAM mapping (`0xfff80000`).
- **Study notes:** Useful reference for “smallest viable” BookE machine wiring in QEMU.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/prep.c`
- **Purpose:** Full board init for IBM RS/6000 40p (PReP) machine, including firmware load, bus topology, legacy devices, boot args, and NVRAM/CMOS setup.
- **Important symbols/config:** `DEFINE_MACHINE("40p", ...)`, firmware at `BIOS_ADDR`, kernel/initrd load addresses, `PPC_NVRAM_set_params()`, `fw_cfg` setup (`CFG_ADDR`), default CPU `604`.
- **Dependencies:** PCI host/bridge (`raven-pcihost`, `i82378`), ISA devices (`prep-systemio`, `rs6000-mc`, RTC, super I/O), optional NIC/SCSI/VGA/audio, OpenBIOS/Open Hack’Ware conventions.
- **Integration role:** Legacy PowerPC platform composition point binding multiple PPC-specific subdevices in this directory.
- **Risks/limitations:** KVM unsupported; many `exit()` paths; boot path combines old firmware contracts (fw_cfg + NVRAM params) and can be fragile if one side diverges.
- **Study notes:** Read with `prep_systemio.c` and `rs6000_mc.c` together; NVRAM CRC + structure offsets are critical for firmware interoperability.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/prep_systemio.c`
- **Purpose:** Emulates PReP system I/O port block (reset, equipment, system control, I/O map mode, planar ID, parity register window).
- **Important symbols/config:** `TYPE_PREP_SYSTEMIO`, port handlers for `0x92`, `0x80c`, `0x81c`, `0x850`, `0x852`; `PREP_BIT()` bit ordering; VMState fields (`sreset`, `system_control`, `iomap_type`).
- **Dependencies:** ISA portio, GPIO IRQ lines to CPU/reset logic, runstate stop (`vm_stop`) on unsupported LE mode request.
- **Integration role:** Board-control sideband device used by `prep.c` machine; exposes firmware-visible hardware identity and control bits.
- **Risks/limitations:** Several ports are stubs/no-ops; LE-mode request pauses VM instead of emulating mode switch; parity window is mostly placeholder.
- **Study notes:** Confirm port semantics against PReP spec section references in comments; trace IRQ wiring from realize function to CPU inputs.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/rs6000_mc.c`
- **Purpose:** Emulates RS/6000 memory controller behavior via SIMM slots and ISA control/status ports.
- **Important symbols/config:** `TYPE_RS6000MC`, `simm[6]`, port handlers `0x803/0x804/0x820/0x841`, properties `ram-size`, `auto-configure`.
- **Dependencies:** ISA portio, `MemoryRegion` bank objects, system memory overlap mapping, migration state (`port0820_index`).
- **Integration role:** Converts machine RAM size into emulated SIMM population and exposes firmware-observable slot topology/config registers.
- **Risks/limitations:** RAM must fit paired 8/32 MiB SIMM scheme; incompatible sizes fail realize; runtime bank remap logic relies on guest programming end-address registers correctly.
- **Study notes:** Key for understanding why some `-m` sizes are rejected on PReP 40p; inspect interaction with firmware probing order.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/sam460ex.c`
- **Purpose:** Board model for aCube Sam460ex (PPC460EX), including SoC device graph, firmware/kernel boot, DT fixups, and peripheral wiring.
- **Important symbols/config:** `sam460ex_init()`, `sam460ex_load_uboot()`, `sam460ex_load_device_tree()`, hardcoded clocks (`CPU_FREQ`, `PLB_FREQ`, etc.), load constants (`KERNEL_ADDR`, `FDT_ADDR`, `RAMDISK_ADDR`), `main_cpu_reset()` TLB bootstrap mappings.
- **Dependencies:** PPC4xx DCR devices (UIC, SDRAM, MAL, DMA, EBC, I2C, PCI/PCIe hosts), USB, SATA workaround device, serial, KVM clock/tb freq queries, FDT/libfdt.
- **Integration role:** Complete non-pseries modern embedded PPC board path, reusing BookE timer and TLB helpers.
- **Risks/limitations:** Flash/ROM mapping comments explicitly call design questionable; several firmware assumptions are hardcoded; strict RAM bounds (64 MiB–2 GiB).
- **Study notes:** Good example of direct-kernel boot fallback from uImage to ELF; inspect reset path for why manual TLB setup is needed before U-Boot/kernel runs.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr.c`
- **Purpose:** Core implementation of pSeries/sPAPR machine: boot/machine init, FDT generation, CPU topology, IRQ/RTAS/hypercall plumbing, HPT/radix MMU handling, migration state, and hotplug.
- **Important symbols/config:** `spapr_machine_init/reset`, `spapr_build_fdt`, `spapr_dt_*` family, `spapr_setup_hpt` + `spapr_reallocate_hpt`, hotplug handlers (`spapr_memory_*`, `spapr_core_*`, `spapr_phb_*`), VMState blocks (`vmstate_spapr`, htab save/load), machine version macros `DEFINE_SPAPR_MACHINE(...)`.
- **Dependencies:** Very broad: KVM PPC APIs, FDT/libfdt, NUMA/memory-device framework, PCI/virtio/VIO stacks, migration framework, capability negotiation (`OV5` vectors), interrupt backends (XICS/XIVE/dual).
- **Integration role:** Primary PPC virtualization platform in QEMU; orchestrates most pseries subsystems and compatibility behavior across machine versions.
- **Risks/limitations:** High complexity and many conditional paths (KVM vs TCG, radix vs hash, machine version compatibility, CAS options); hotplug/unplug flows are stateful and sensitive to migration timing; multiple hard `exit()` failure paths during setup.
- **Study notes:**  
  - Start from `spapr_machine_init()` for lifecycle and capability ordering.  
  - Track reset path (`spapr_machine_reset`) to understand MMU mode/HPT and regenerated FDT.  
  - For memory hotplug, read `spapr_memory_pre_plug -> plug -> unplug_request -> spapr_lmb_release`.  
  - For migration, pair `vmstate_spapr` with `savevm_htab_handlers` and post-load MMU/IRQ re-sync logic.

