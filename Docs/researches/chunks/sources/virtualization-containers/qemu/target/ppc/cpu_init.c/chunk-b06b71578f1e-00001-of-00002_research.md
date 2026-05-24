## `sources/virtualization-containers/qemu/target/ppc/cpu_init.c` (Chunk `00001/00002`)

### Purpose
Defines a large part of PowerPC CPU model bring-up in QEMU: SPR registration, exception-vector layout, MMU/TLB shape, and per-family/class initialization (`PowerPCCPUClass` setup) across many PPC generations (4xx/5xx/6xx/7xx/74xx/e500/e5500/e6500/970/POWER7/8/9/10/11).

### Important symbols and configuration
- `POWERPC_FAMILY(...)` blocks: class descriptors for each CPU model, wiring:
  - `init_proc`
  - instruction feature masks (`insns_flags`, `insns_flags2`)
  - `msr_mask`, `mmu_model`, `excp_model`, `bus_model`, `flags`
- `init_proc_*()` functions: per-model runtime env setup (`CPUPPCState`), including cache-line sizes and IRQ controller init.
- `register_*_sprs()` functions: bulk registration of special-purpose registers with access handlers (`spr_read_*`, `spr_write_*`) and KVM one-reg IDs where applicable.
- Exception init families (`init_excp_*()`): fill `env->excp_vectors[]`, `ivor_mask`, `ivpr_mask`, `hreset_vector`.
- `init_ppc_proc()`: generic post-class init path, consistency checks for MSR bits vs feature flags, and TLB buffer allocation by `tlb_type`.
- Realize path:
  - `ppc_cpu_realize()` does TCG fixup, opcode creation, `init_ppc_proc`, gdb/vCPU init.
  - `ppc_cpu_unrealize()` cleanup path.
- CPU lookup/list infra:
  - `ppc_cpu_class_by_pvr`, `ppc_cpu_class_by_pvr_mask`, `ppc_cpu_class_by_name`, alias lookup.

### Dependencies
- Core QEMU subsystems: object model (`ObjectClass`, `DeviceClass`), CPU lifecycle (`cpu_exec_realizefn`, `qemu_init_vcpu`), error/QAPI infra, machine class lookup.
- PPC internals:
  - SPR helpers (`spr_common.h`, `helper_regs.h`)
  - MMU backends (`mmu-hash32.h`, `mmu-hash64.h`, `mmu-book3s-v3.h`)
  - model/feature constants (`cpu-models.h`, `internal.h`)
- Accel split:
  - TCG-specific PMU init (`init_tcg_pmu_power8`)
  - KVM SPR registration variants (`spr_register_kvm*`, `KVM_REG_PPC_*`)
- Conditional compile behavior via `TARGET_PPC64` and `CONFIG_USER_ONLY`.

### Integration role
This file is the central binding layer between:
1. Architectural model metadata (per-CPU class flags/masks),
2. Runtime CPU state (`CPUPPCState`),
3. Accelerator-specific register exposure (TCG/KVM),
4. Machine-facing CPU selection (`-cpu` name/PVR/alias resolution).

It effectively determines what each PPC CPU model “is” in QEMU.

### Risks / sharp edges
- High duplication across CPU families increases drift risk (small mismatches in MSR/flags/SPR sets).
- Hard exits (`exit(1)`, `cpu_abort`) on certain inconsistencies can turn config mistakes into process termination.
- Mixed privilege/access semantics in SPR registration are subtle; bugs here can cause incorrect trap behavior or privilege leaks.
- Some comments indicate incomplete emulation or TODOs (e.g., unimplemented instructions, cache behavior placeholders).
- File is heavily conditionalized; behavior differs materially between system mode and `CONFIG_USER_ONLY`.

### Study notes
- Read in layers:
  1. `init_ppc_proc()` and realize/unrealize flow.
  2. One representative family each from embedded (`e500`) and Book3S (`POWER8/POWER9`).
  3. Shared register groups (`register_book3s_*`, `register_BookE*`).
- Track invariants:
  - `msr_mask` bits must match `POWERPC_FLAG_*` checks in `init_ppc_proc()`.
  - TLB type/size must align with allocated table type.
- For chunk 2, expect remaining CPU list-printing/registration tail and possibly class registration boilerplate; verify no additional global init contracts are introduced there.
