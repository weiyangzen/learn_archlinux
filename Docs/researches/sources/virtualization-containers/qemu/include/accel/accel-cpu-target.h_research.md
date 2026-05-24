# Research: sources/virtualization-containers/qemu/include/accel/accel-cpu-target.h

Source group: `group-036359-400123574f40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/accel/accel-cpu-ops.h`

- **Purpose**
  - Defines `AccelOpsClass`, the per-vCPU accelerator operations interface that decouples core CPU flow from backend-specific implementations (e.g., thread handling, register sync, debug hooks, timing hooks).
- **Important symbols / configuration**
  - Type macros: `ACCEL_OPS_SUFFIX`, `TYPE_ACCEL_OPS`, `ACCEL_OPS_NAME(name)`.
  - QOM checker: `DECLARE_CLASS_CHECKERS(AccelOpsClass, ACCEL_OPS, TYPE_ACCEL_OPS)`.
  - Mandatory callbacks called out in comments:
    - `create_vcpu_thread` must be non-null.
    - `handle_interrupt` is mandatory.
  - Sync direction is explicitly documented:
    - `synchronize_post_reset/init`: QEMU -> accelerator.
    - `synchronize_state/pre_loadvm`: accelerator -> QEMU.
  - Exported helper: `generic_handle_interrupt(CPUState *cpu, int mask)`.
- **Dependencies**
  - `qemu/accel.h`, `exec/vaddr.h`, `qom/object.h`.
  - Uses `CPUState`, `AccelClass`, `Error`, `GString`, `vaddr`, QOM `ObjectClass`.
- **Integration role**
  - Acts as the vCPU-facing method table used by accelerator classes; likely wired from `AccelClass.ops` (seen in `accel-ops.h`) into CPU lifecycle, interrupt dispatch, migration/loadvm sync, gdbstub, and virtual time integration.
- **Risks / gotchas**
  - Null or partial callback implementations can cause runtime failure if call sites assume availability beyond the documented mandatory ones.
  - Incorrect sync direction (`QEMU->HW` vs `HW->QEMU`) risks state corruption, especially around reset/migration/loadvm.
  - Time hooks (`get_virtual_clock`/`set_virtual_clock`) can drift guest timing if inconsistent with timer warp semantics.
  - Breakpoint API misuse (`insert/remove`) can desync debugging state.
- **Study notes**
  - Trace where `AccelOpsClass` is instantiated and where each callback is invoked (CPU loop, reset path, migration path, gdbstub path).
  - Confirm fallback behavior when optional hooks are absent.

## `sources/virtualization-containers/qemu/include/accel/accel-cpu-target.h`

- **Purpose**
  - Target-only header for defining accelerator-specific CPU subclasses specialized by `CPU_RESOLVING_TYPE`.
- **Important symbols / configuration**
  - `TYPE_ACCEL_CPU` = `"accel-" CPU_RESOLVING_TYPE`.
  - `ACCEL_CPU_NAME(name)` for concrete type naming.
  - `DECLARE_CLASS_CHECKERS(AccelCPUClass, ACCEL_CPU, TYPE_ACCEL_CPU)`.
  - Strong scope warning in comments: only for new subclasses in `target/` or accelerator implementation in `accel/`.
- **Dependencies**
  - `qom/object.h`, `accel/accel-cpu.h`, `cpu.h`.
- **Integration role**
  - Bridges generic accelerator CPU-class extension (`AccelCPUClass`) with target-specific type resolution and QOM type registration conventions.
- **Risks / gotchas**
  - Misuse outside target/accel implementation could couple generic code to target-resolving machinery.
  - Depends on `CPU_RESOLVING_TYPE`; incorrect target context likely breaks type naming/registration.
- **Study notes**
  - Review how each target defines `CPU_RESOLVING_TYPE` and registers its `ACCEL_CPU_NAME(...)` types.

## `sources/virtualization-containers/qemu/include/accel/accel-cpu.h`

- **Purpose**
  - Defines `AccelCPUClass`, a CPUClass-specialization surface for accelerator-aware CPU class/instance setup and target realize handling.
- **Important symbols / configuration**
  - `struct AccelCPUClass` fields:
    - `cpu_class_init(CPUClass *cc)`
    - `cpu_instance_init(CPUState *cpu)`
    - `cpu_target_realize(CPUState *cpu, Error **errp)`
- **Dependencies**
  - `qom/object.h`, `hw/core/cpu.h`.
- **Integration role**
  - Provides class-level extension points that accelerator-specific CPU subclasses can use to alter CPU class behavior and realize flow.
  - Overlaps conceptually with `AccelOpsClass.cpu_target_realize`; likely one is class/subclass-oriented and the other runtime ops dispatch-oriented.
- **Risks / gotchas**
  - Potential duplication/confusion between realize hooks in this header and `accel-cpu-ops.h`; ordering/precedence must be understood to avoid double-init or missing init.
- **Study notes**
  - Map call graph for realize/init to distinguish when `AccelCPUClass` hooks vs `AccelOpsClass` hooks execute.

## `sources/virtualization-containers/qemu/include/accel/accel-ops.h`

- **Purpose**
  - Defines top-level accelerator object/class abstractions (`AccelState`, `AccelClass`) for machine-wide and system-wide accelerator behavior.
- **Important symbols / configuration**
  - `AccelClass` includes:
    - Identity and cached ops: `name`, `AccelOpsClass *ops`.
    - Machine/cpu lifecycle: `init_machine`, `rebuild_guest`, `cpu_common_realize`, `cpu_common_unrealize`.
    - Stats: `get_stats`.
    - System hooks: `setup_post`, `pre_resume_vm`, `has_memory`.
    - gdbstub hook: `gdbstub_supported_sstep_flags`.
    - Policy/config surfaces: `bool *allowed`, `GPtrArray *compat_props`.
  - Comment clarifies `compat_props` precedence: accelerator props can be overridden by machine compat props or user globals.
- **Dependencies**
  - `exec/hwaddr.h`, `qemu/accel.h`, `qom/object.h`.
  - Uses `MachineState`, `CPUState`, `AddressSpace`, `hwaddr`, `GString`, `GPtrArray`.
- **Integration role**
  - Core class contract for accelerator backends at machine scope; provides shared hooks consumed by VM setup/resume, CPU common realize paths, and property compatibility plumbing.
  - `ops` pointer links this class to per-vCPU operations in `accel-cpu-ops.h`.
- **Risks / gotchas**
  - `ops` is “cached by `accel_init_ops_interfaces()`”; stale/uninitialized caching would break backend dispatch.
  - Property precedence (`compat_props`) can create subtle behavior differences across machine types and user overrides.
  - `allowed` pointer semantics are not described here; misuse could affect backend availability gating.
- **Study notes**
  - Inspect `accel_init_ops_interfaces()` and accelerator selection path.
  - Track where `allowed` is allocated/populated and how `compat_props` are merged/applied.

