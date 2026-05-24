# Research: sources/virtualization-containers/qemu/target/ppc/cpu_init.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/target/ppc/cpu_init.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/ppc/cpu_init.c/chunk-b06b71578f1e-00001-of-00002_research.md` |
| 2 | 262144-283089 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/ppc/cpu_init.c/chunk-b06b71578f1e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b06b71578f1e-00001-of-00002`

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

### Chunk 2: `chunk-b06b71578f1e-00002-of-00002`

### CHUNK Notes: [sources/virtualization-containers/qemu/target/ppc/cpu_init.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/target/ppc/cpu_init.c)

**Purpose (this chunk)**
- Implements core PowerPC CPU object behavior in QEMU: CPU listing, PC getters/setters, reset path, class/type registration, TCG/sysemu operation wiring, and detailed CPU state dump formatting.
- Defines how PPC CPU instances are initialized from class defaults and how runtime hooks are exposed to QEMU core.

**Important symbols and configuration**
- CPU discovery/listing: `ppc_cpu_list`, `ppc_cpu_list_entry`, `object_class_get_list(TYPE_POWERPC_CPU, ...)`.
- PC/state hooks: `ppc_cpu_set_pc`, `ppc_cpu_get_pc`, `ppc_restore_state_to_opc`.
- Reset path: `ppc_cpu_reset_hold` is central. It sets MSR defaults, NIP/reset vector, clears pending state, resets IRQ/debug/watchpoints/TLB (TCG/system-mode), initializes FP/NaN behavior, restores SPR defaults.
- Instance/class lifecycle: `ppc_cpu_instance_init`, `ppc_cpu_instance_finalize`, `ppc_cpu_class_init`, `ppc_cpu_register_types`.
- Execution ops tables:
  - `ppc_sysemu_ops` under `!CONFIG_USER_ONLY`.
  - `ppc_tcg_ops` under `CONFIG_TCG`.
- Debug/state export: `ppc_cpu_dump_state` prints registers/SPR/MMU/exception-model-specific state.
- Type system: `ppc_cpu_type_info` (abstract `TYPE_POWERPC_CPU`), optional `ppc_vhyp_type_info` interface.

**Build-time/target conditionals with major behavior impact**
- `CONFIG_USER_ONLY`: user-mode MSR bits, no sysemu hooks, different interrupt/reset behavior and dump output.
- `CONFIG_TCG`: translation/exec hooks, TLB invalidation, pointer wrap behavior, TB restore.
- `TARGET_PPC64`: 64-bit MSR handling (`MSR_SF`), BHRB reset, extra debug fields, 64-bit disassembly mode.
- `CONFIG_KVM`: exposes `"host"` in CPU list.
- Endianness gate (`!TARGET_BIG_ENDIAN`): user-mode enforces LE support in `msr_mask` or exits.

**Dependencies and coupling**
- QEMU object/type core: `Object`, `CPUClass`, `DeviceClass`, `ResettableClass`, `type_register_static`.
- PPC env/helpers: `CPUPPCState`, `hreg_store_msr`, `hreg_compute_hflags`, `ppc_env_mmu_index`, `ppc_tlb_invalidate_all`, SPR tables.
- TCG and sysemu interfaces: `TCGCPUOps`, `SysemuCPUOps`, interrupt/debug/memory callbacks.
- Floating-point softfloat configuration helpers for PPC-specific NaN/underflow/FTZ semantics.
- Optional virtual hypervisor interface via `cpu->vhyp` callbacks.

**Integration role**
- This chunk is the glue between PPC architectural state and QEMU’s generic CPU framework.
- It establishes runtime contracts for execution, reset, debugging, migration-related CPU state exposure (`legacy_vmsd`), and monitor/GDB observability.
- The ops tables here determine which PPC callbacks the accelerator/core invokes.

**Risks and maintenance concerns**
- Reset correctness is fragile: many conditionals and model-specific paths; small MSR/SPR mistakes can cause silent boot/runtime failures.
- Conditional matrix (`USER_ONLY`/`TCG`/`PPC64`/endianness) increases regression risk and test-surface size.
- Hard `exit(1)` on LE unsupported CPU in user mode is abrupt; behavior depends on accurate `msr_mask`.
- `ppc_cpu_dump_state` is large and model-branch-heavy; drift with evolving SPR/exception/MMU models is likely if not kept synchronized.
- Assumptions enforced by `qemu_build_assert` (MMU/PAGE bit relations) are critical invariants; breaking upstream constants would have broad impact.

**Study notes**
- Read this chunk together with PPC translation/MMU/interrupt code to trace callback flow from `ppc_tcg_ops`.
- For reset behavior, map each `MSR_*`/`POWERPC_*` flag to architecture docs and to per-model class defaults.
- Use `ppc_cpu_dump_state` as a quick index of architecturally relevant state by exception/MMU model.
