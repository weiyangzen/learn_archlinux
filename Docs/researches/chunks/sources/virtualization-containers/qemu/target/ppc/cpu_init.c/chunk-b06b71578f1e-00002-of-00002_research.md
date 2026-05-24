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
