# Research: sources/virtualization-containers/qemu/hw/intc/spapr_xive_kvm.c

Source group: `group-036264-d202050f3d2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/intc/sh_intc.c`
- **Purpose**: SuperH interrupt controller core: source assertion/masking, MMIO register semantics (mask/prio set/clear), and vector selection.
- **Key symbols/config**: `sh_intc_toggle_source`, `sh_intc_get_pending_vector`, `sh_intc_locate`, `sh_intc_toggle_mask`, `sh_intc_init`, `sh_intc_set_irl`; mode enum (`INTC_MODE_*`) and `INTC_MODE_IS_PRIO`.
- **Dependencies**: SH CPU interrupt lines (`cpu_interrupt/cpu_reset_interrupt`), `MemoryRegion` APIs, SH address alias helpers (`P4ADDR/A7ADDR`), trace hooks.
- **Integration role**: Bridges board-defined mask/prio/group tables into runtime source states and raises `CPU_INTERRUPT_HARD` when any pending source exists.
- **Risks**: Pending vector selection is linear and explicitly marked “slow/wrong” re priority; `imask==0x0f` path returns `-1` with FIXME; recursive group toggling depends on correct `next_enum_id` chains.
- **Study notes**: Understand `enable_max/enable_count` as multi-register gating, not simple boolean enable.

### `sources/virtualization-containers/qemu/hw/intc/sifive_plic.c`
- **Purpose**: Parameterized SiFive PLIC model for RISC-V with priority/enable/pending/context MMIO layout.
- **Key symbols/config**: `parse_hart_config`, `sifive_plic_claimed`, `sifive_plic_update`, `sifive_plic_read/write`, `sifive_plic_realize`; properties like `hart-config`, `num-sources`, base/stride fields.
- **Dependencies**: SysBus/qdev GPIO, RISC-V CPU interrupt claim (`riscv_cpu_claim_interrupts` on `MIP_SEIP`), migration VMState.
- **Integration role**: Central external interrupt fan-in; drives per-hart M/S external IRQ outputs based on threshold + enabled pending highest-priority source.
- **Risks**: `irq 0` reserved handling; only rising-level input sets pending (`irq_request` ignores deassert); correctness hinges on stride/base config consistency; invalid config exits process in `char_to_mode`.
- **Study notes**: Claim/complete semantics implemented via context register offset `+4`; threshold write filtering supports WARL behavior.

### `sources/virtualization-containers/qemu/hw/intc/slavio_intctl.c`
- **Purpose**: SPARC sun4m SLAVIO master/per-CPU interrupt controller emulation.
- **Key symbols/config**: `slavio_check_interrupts`, `intbit_to_level[]`, per-CPU softint MMIO (`slavio_intctl_mem_*`), master mask/target MMIO (`slavio_intctlm_mem_*`).
- **Dependencies**: SysBus MMIO/IRQ, migration VMState, interrupt stats provider interface.
- **Integration role**: Aggregates system interrupt bits + per-CPU soft/timer/int15 and raises PIL lines (`cpu_irqs[cpu][pil]`).
- **Risks**: Fixed-size arrays (`MAX_CPUS=16`) and hardwired mapping table; masking semantics differ for level 15/timer vs others; target CPU routing is global.
- **Study notes**: `post_load` recomputes outputs from saved state without re-raising immediately (`set_irqs=0`).

### `sources/virtualization-containers/qemu/hw/intc/spapr_xive.c`
- **Purpose**: sPAPR XIVE interrupt controller (PowerPC) including emulated routing tables (EAS/END), TIMA MMIO, DT exposure, and XIVE hypercalls.
- **Key symbols/config**: mapping helpers (`*_to_nvt`, `*_to_end`), lifecycle (`spapr_xive_realize/reset/activate/deactivate`), hypercalls `h_int_*`, reserved priority logic (`hv_prio`), VMState for EAT/ENDT.
- **Dependencies**: XIVE core (`xive_source`, `xive presenter/router`), sPAPR machine interfaces, KVM XIVE hooks, FDT generation.
- **Integration role**: Main interrupt backend for pseries XIVE mode; manages source allocation/config, queue config, ESB access, and CPU thread context setup.
- **Risks**: Several TODO/partial areas (`OS reporting line` unimplemented, sync/state comments); many guest-visible parameter validation paths with distinct `H_P*` errors; behavior diverges in KVM vs pure emulation.
- **Study notes**: Guest-visible contract is hypercall-driven; EAS/END/NVT internals remain abstracted from guest.

### `sources/virtualization-containers/qemu/hw/intc/spapr_xive_kvm.c`
- **Purpose**: KVM acceleration layer for sPAPR XIVE (device creation, mmap’d ESB/TIMA, source/queue/state sync, migration hooks).
- **Key symbols/config**: `kvmppc_xive_connect/disconnect`, `kvmppc_xive_set_source_config`, `kvmppc_xive_set/get_queue_config`, VM state transition handler `kvmppc_xive_change_state_handler`.
- **Dependencies**: KVM PPC ioctls/caps, runstate callbacks, CPU run-on-cpu sync, `mmap` of KVM device pages.
- **Integration role**: Overrides MMIO backing and source delivery path when in-kernel XIVE is active; keeps QEMU model state coherent for migration/debug.
- **Risks**: State synchronization is timing-sensitive around stop/resume; hotplug tracking relies on local enabled-CPU list; partial feature parity (END ESB “No KVM support yet”).
- **Study notes**: Pre-save/post-load ordering matters: ENDT restored before EAT; source PQ restoration deferred to run transition.

### `sources/virtualization-containers/qemu/hw/intc/trace-events`
- **Purpose**: Central tracepoint declarations for interrupt-controller subsystem.
- **Key symbols/config**: Event groups for `sh_intc`, `slavio_intctl`, `xics`, `spapr_xive`, `spapr_xive_kvm`, many ARM/GIC and other controllers.
- **Dependencies**: QEMU tracing framework generates `trace/trace-hw_intc.h`.
- **Integration role**: Provides low-overhead observability across IRQ state transitions, MMIO accesses, and routing decisions.
- **Risks**: Trace format drift can hinder debugging scripts; no runtime effect unless tracing enabled.
- **Study notes**: Use these events to correlate guest operations with internal IRQ pipeline decisions.

### `sources/virtualization-containers/qemu/hw/intc/trace.h`
- **Purpose**: Local include shim for generated hw/intc trace header.
- **Key symbols/config**: `#include "trace/trace-hw_intc.h"`.
- **Dependencies**: Build-time trace generation from `trace-events`.
- **Integration role**: Uniform trace macro availability across hw/intc source files.
- **Risks**: Build breaks if trace generation path misconfigured.
- **Study notes**: No logic; purely trace plumbing.

### `sources/virtualization-containers/qemu/hw/intc/vgic_common.h`
- **Purpose**: Shared declaration for KVM ARM vGIC IRQ injection helper.
- **Key symbols/config**: `kvm_arm_gic_set_irq(uint32_t num_irq, int irq, int level)` and mapping semantics in doc comment.
- **Dependencies**: KVM ARM GIC backend implementation elsewhere.
- **Integration role**: Cross-file API boundary for routing QEMU IRQ lines to in-kernel vGIC.
- **Risks**: Caller must follow encoded IRQ numbering scheme for PPIs.
- **Study notes**: Header is minimal but important for line-numbering conventions.

### `sources/virtualization-containers/qemu/hw/intc/xics.c`
- **Purpose**: Core software emulation for XICS (ICP presentation + ICS source layers) used by pseries/PowerPC.
- **Key symbols/config**: ICP flow (`icp_set_cppr/mfrr`, `icp_accept/eoi`, `icp_irq`), ICS flow (`ics_set_irq`, `ics_write_xive`, resend/reject/eoi), VMState handlers, resettable hooks.
- **Dependencies**: XICS fabric interface, KVM conditional sync/set state hooks, qdev/object model, migration.
- **Integration role**: Central interrupt semantics for legacy sPAPR XICS mode and basis for subclasses.
- **Risks**: Dual-mode complexity (pure emu vs KVM); status bit transitions (`MASKED_PENDING`, `REJECTED`, `SENT`) are subtle and easy to regress.
- **Study notes**: Distinguish ICP arbitration (priority/presentation) from ICS source bookkeeping/config.

### `sources/virtualization-containers/qemu/hw/intc/xics_kvm.c`
- **Purpose**: KVM backend integration for XICS (kernel device lifecycle + ICP/ICS state synchronization and irq injection).
- **Key symbols/config**: `xics_kvm_connect/disconnect`, `icp_get/set_kvm_state`, `ics_get/set_kvm_state(_one)`, `ics_kvm_set_irq`, kernel RTAS token registration.
- **Dependencies**: KVM device APIs (`KVM_DEV_TYPE_XICS`), PPC one-reg interface, sPAPR RTAS kernel token APIs.
- **Integration role**: Enables in-kernel interrupt controller operation while preserving migration-visible QEMU state.
- **Risks**: Hotplug/parked-vCPU handling via enabled-ICP list; disconnect behavior heuristic for older KVMs (`xics_kvm_has_broken_disconnect`).
- **Study notes**: State mapping intentionally splits masked vs saved priority to mirror software model behavior.

### `sources/virtualization-containers/qemu/hw/intc/xics_pnv.c`
- **Purpose**: PowerNV-specific ICP MMIO frontend over generic ICP core behavior.
- **Key symbols/config**: `pnv_icp_read/write`, offsets (`ICP_XIRR_POLL`, `ICP_XIRR`, `ICP_MFRR`, link regs), `pnv_icp_ops`.
- **Dependencies**: Generic ICP APIs (`icp_ipoll/accept/eoi/set_cppr/set_mfrr`), PowerNV type hierarchy.
- **Integration role**: Exposes hardware-like register interface for bare-metal PowerNV machines.
- **Risks**: Strict width/address rules; invalid accesses only logged (guest-visible undefined behavior tolerance).
- **Study notes**: Byte-vs-word accesses change semantics at same register offsets.

### `sources/virtualization-containers/qemu/hw/intc/xics_spapr.c`
- **Purpose**: sPAPR binding of XICS: hypercalls, RTAS services, DT node export, CPU presenter lifecycle, IRQ claim/free/set hooks.
- **Key symbols/config**: hcalls (`h_cppr/h_ipi/h_xirr/h_eoi/h_ipoll`), RTAS (`rtas_set/get_xive`, `rtas_int_on/off`), class hooks (`activate/deactivate/post_load`).
- **Dependencies**: `ICS_SPAPR`/`SpaprInterruptController` interfaces, CPU state (`spapr_cpu_state`), FDT helpers.
- **Integration role**: Guest ABI surface for emulated XICS and policy gating vs XIVE/KVM modes (`check_emulated_xics`).
- **Risks**: Calls are invalid in XIVE or in-kernel irqchip modes; correctness depends on strict mode checks and IRQ validity checks.
- **Study notes**: `int-off/int-on` implemented by priority save/mask (`0xff`) semantics via `ics_write_xive`.

### `sources/virtualization-containers/qemu/hw/intc/xilinx_intc.c`
- **Purpose**: Xilinx XPS/OPB interrupt controller model with configurable edge/level behavior and endian mode.
- **Key symbols/config**: register set (`ISR/IPR/IER/IAR/SIE/CIE/IVR/MER`), `c_kind_of_intr`, `update_irq`, `irq_handler`, `pic_ops` endian variants.
- **Dependencies**: SysBus MMIO/IRQ/qdev properties.
- **Integration role**: Generic soft IP interrupt controller for MicroBlaze/SoC board models.
- **Risks**: Behavior depends heavily on synthesis-time `kind-of-intr`; `MER` gating affects whether writes to `ISR` are honored; vector picks first set bit only.
- **Study notes**: `MER[1]` enables hardware interrupt capture path; `MER[0]` gates output assertion to parent IRQ.

