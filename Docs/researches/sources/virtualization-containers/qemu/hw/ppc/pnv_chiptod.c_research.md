# Research: sources/virtualization-containers/qemu/hw/ppc/pnv_chiptod.c

Source group: `group-036305-69a1f40381b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/ppc/pnv.c`

- **Purpose**: Top-level PowerNV machine/chip implementation for POWER8/9/10/11 in QEMU: boot flow, chip/core creation, DT generation, reset/NMI/powerdown behavior, ISA/LPC wiring, interrupt-fabric integration, and machine/chip type registration.
- **Important symbols/config**: `pnv_init`, `pnv_reset`, `pnv_dt_create`; per-gen hooks (`pnv_chip_power{8,9,10,11}_realize`, `_dt_populate`, `_class_init`); PIR/TIR encoders (`pnv_get_pir_tir_p*`); machine properties `big-core`, `lpar-per-core`, `hb-mode`; constants like `FW_FILE_NAME`, `KERNEL_LOAD_ADDR`, `MAX_CPUS`.
- **Dependencies**: Heavy coupling to `pnv_core`, `pnv_lpc`, `pnv_xscom`, `pnv_chiptod`, `pnv_homer`, `pnv_i2c`, PHB backends, XICS/XIVE, BMC/IPMI/PNOR, FDT/libfdt, CPU/MMU helpers.
- **Integration role**: Orchestrator that instantiates chips, distributes RAM per chip, realizes fabric links, builds `/cpus` and peripheral DT nodes, loads firmware/kernel/initrd, and exposes machine types (`powernv8/9/10/10-rainier/11`).
- **Risks**: Very stateful sequencing (realize order, notifier lifetimes, DT regeneration on reset, MPIPL branches); big-core topology rewriting is subtle; multiple per-generation copy patterns can drift; many unimplemented paths rely on firmware tolerance.
- **Study notes**: Read in order: machine class init -> `pnv_init` -> chip realize path -> DT population -> reset path. Track how `PnvChipClass` vfuncs specialize behavior per generation.

## `sources/virtualization-containers/qemu/hw/ppc/pnv_adu.c`

- **Purpose**: Models ADU-side XSCOM registers used mainly to proxy LPC accesses (command/data/status path) while keeping XSCOM bridge logic in `pnv_xscom.c`.
- **Important symbols/config**: `pnv_adu_xscom_read/write`; command field helpers (`lpc_cmd_read/write/addr/size`); ADU regs `ADU_LPC_*`; `pnv_adu_xscom_ops`; VMState fields `lpc_cmd_reg`, `lpc_data_reg`.
- **Dependencies**: `PnvLpcController` via `pnv_lpc_opb_read/write`, `pnv_xscom_region_init`, migration vmstate.
- **Integration role**: Chip realize links ADU to LPC, then maps ADU XScom window at chip-specific ADU base for POWER9+.
- **Risks**: Partial emulation (`LPC_BASE_REG` and status mutation mostly unimplemented), strict size constraints, alignment/byte-lane shifting behavior easy to mis-handle.
- **Study notes**: Verify read/write data placement logic (`be64` shifts by `lpc_addr & 7`) against firmware expectations.

## `sources/virtualization-containers/qemu/hw/ppc/pnv_bmc.c`

- **Purpose**: PowerNV BMC glue: OEM SEL generation for soft power actions, DT sensor export (simulator only), and HIOMAP OEM IPMI handler to expose PNOR through BMC.
- **Important symbols/config**: `pnv_bmc_powerdown`, `pnv_dt_bmc_sensors`, `pnv_bmc_set_pnor`, `pnv_bmc_create`, `pnv_bmc_find`; HIOMAP commands (`HIOMAP_C_*`), `BLOCK_SHIFT`.
- **Dependencies**: IPMI simulator APIs (`ipmi_sim_register_netfn`, SDR iteration), PNOR memory region dispatch, FDT.
- **Integration role**: Used by machine init/reset/powerdown paths to attach default BMC, populate DT sensor nodes, and provide firmware flash window protocol.
- **Risks**: HIOMAP handler assumes simulator semantics; block-addressing limits can silently disable PNOR path; erase/write behavior directly touches MMIO and depends on region correctness.
- **Study notes**: Follow `pnv_bmc_set_pnor` validation checks first; they gate whether HIOMAP functionality exists at all.

## `sources/virtualization-containers/qemu/hw/ppc/pnv_chiptod.c`

- **Purpose**: Simplified ChipTOD model for multi-chip TOD state and TOD->TB synchronization used by skiboot bring-up on POWER9/10/11.
- **Important symbols/config**: TOD register constants; TOD FSM states (`tod_error`, `tod_not_set`, `tod_stopped`, `tod_running`); `pnv_chiptod_xscom_read/write`; per-gen `broadcast_ttype` and `tx_ttype_target` class hooks; VMState fields including `tx_ttype_ctrl`.
- **Dependencies**: Chip/core lookup (`pnv_chip_find_core`, xscom-base matching), XSCOM interface DT hooks, reset and migration framework.
- **Integration role**: Realized per chip (`chiptod` child), mapped into xscom, and used by firmware to coordinate TOD state and core TB sync sequencing.
- **Risks**: Intentional under-modeling of hardware FSM and target modes; many error/unimplemented logs; core-ID vs SCOM addressing differences across gens can break firmware flows.
- **Study notes**: Focus on write side (`TOD_TX_TTYPE_CTRL_REG`, `TOD_MOVE_TOD_TO_TB_REG`) since that drives most observable behavior.

## `sources/virtualization-containers/qemu/hw/ppc/pnv_core.c`

- **Purpose**: PowerNV core object model: thread CPU creation/reset, per-core xscom register emulation, interrupt presenter attach/detach, and quad/QME helper models.
- **Important symbols/config**: `pnv_core_realize/unrealize/reset`, `pnv_core_cpu_realize/reset`; per-gen xscom ops (`power8/9/10`); POWER10 direct controls (`start/stop/sreset` bits); quad types and QME special wakeup state; vmstate for `scratch` and quad wakeup flags.
- **Dependencies**: PPC CPU internals (`SPR_PIR/TIR`, TB init, HVB mode), chip class vfuncs (`get_pir_tir`, `intc_create/reset/destroy`), XSCOM region API.
- **Integration role**: Instantiated by chip realize based on core mask; supplies CPU threads and core xscom endpoints consumed by firmware and machine control paths.
- **Risks**: Thread lifecycle and interrupt presenter ownership must stay consistent; partial xscom register coverage can expose firmware compatibility gaps; stop/start/sreset semantics are approximated.
- **Study notes**: Track default SPR values assignment path and how big-core remaps `core_index`/PIR semantics.

## `sources/virtualization-containers/qemu/hw/ppc/pnv_homer.c`

- **Purpose**: Minimal HOMER/PBA modeling: exposes HOMER RAM region and a few generation-specific PBA BAR/BARMASK registers used by firmware/OCC flows.
- **Important symbols/config**: per-gen PBA read handlers (`pnv_homer_power8/9/10_pba_read`), `get_base` hooks, common realize creating `pba_regs` xscom window + RAM MR.
- **Dependencies**: Chip link for base computation macros (`PNV*_HOMER_BASE`), XSCOM region init, memory region RAM setup.
- **Integration role**: Realized before OCC in chip realize paths; chip then maps Homer xscom regs and RAM into system memory.
- **Risks**: Most registers are unimplemented; mask math and base constants must match firmware assumptions; no explicit migration state for RAM contents here (handled by RAM infra).
- **Study notes**: Compare BAR index differences across generations (e.g., P8 uses BAR3 for OCC area; P9/P10 use BAR2).

## `sources/virtualization-containers/qemu/hw/ppc/pnv_i2c.c`

- **Purpose**: Processor I2C controller model with register file, FIFO, command engine, interrupt generation, DT exposure, reset behavior, and multi-port bus instantiation.
- **Important symbols/config**: core handlers `pnv_i2c_xscom_read/write`, `pnv_i2c_handle_cmd`, FIFO helpers, `pnv_i2c_update_irq`; DT emitters `pnv_i2c_dt_xscom` + per-bus nodes; vmstate stores full register array.
- **Dependencies**: Generic QEMU I2C bus APIs (`i2c_start_transfer/send/recv/end_transfer`), PSI IRQ output, xscom interface, FIFO8.
- **Integration role**: Chip realize sets engine count/ports, wires IRQ to PSI (`PSIHB9_IRQ_SBE_I2C`), and exposes xscom blocks firmware enumerates.
- **Risks**: Many guest-error paths for invalid sequencing/ports; command progress and residual counters are subtle; interrupt condition logic can regress easily under corner pacing/watermark cases.
- **Study notes**: Validate state transitions around `I2C_STAT_CMD_COMP`, residual front/back fields, and FIFO under/overrun behavior.

## `sources/virtualization-containers/qemu/hw/ppc/pnv_lpc.c`

- **Purpose**: LPC controller model for PowerNV, including OPB bridge/address spaces, ISA IO/MEM/FW windows, ECCB/XSCOM path (P8), MMIO path (P9+), and LPC/OPB interrupt routing.
- **Important symbols/config**: `pnv_lpc_opb_read/write`, `pnv_lpc_do_eccb`, `pnv_lpc_eval_irqs`, `pnv_lpc_eval_serirq_routes`; DT emitters `pnv_lpc_dt_xscom` and `pnv_dt_lpc`; ISA creation and IRQ handlers (`pnv_lpc_isa_create`, CPLD vs SERIRQ modes).
- **Dependencies**: Address space/memory region APIs, ISA bus, chip PSI IRQ lines, xscom interface, migration post-load re-evaluation.
- **Integration role**: Central low-speed bridge used by serial/RTC/IPMI/PNOR mappings; wired differently per generation (single LPCHC on P8, SERIRQ fanout on P9+).
- **Risks**: Interrupt model complexity (mask/status/input/auto-clear/routing) is high; mixed access paths (ECCB vs direct MMIO) can diverge; many registers are partially modeled.
- **Study notes**: Start from `pnv_lpc_realize` memory map, then read IRQ evaluation functions, then generation-specific realize wrappers to understand behavioral differences.

