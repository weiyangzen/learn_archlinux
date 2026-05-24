# Research: sources/virtualization-containers/qemu/hw/cpu/realview_mpcore.c

Source group: `group-036232-0c44b57b838d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/cpu/Kconfig`

- **Purpose**: Declares build-time feature toggles for CPU-cluster/peripheral blocks in `hw/cpu`.
- **Important symbols/configuration**:
  - `A9MPCORE` selects `A9_GTIMER`, `A9SCU`, `ARM_GIC`, `ARM_MPTIMER`.
  - `A15MPCORE` selects `ARM_GIC`.
  - `ARM11MPCORE` selects `ARM11SCU`.
  - `CPU_CLUSTER` is a standalone bool.
- **Dependencies/integration**: These symbols drive conditional compilation in `hw/cpu/meson.build`.
- **Risks**: Incorrect `select` graph can silently omit required subdevices and cause runtime realization failures.
- **Study notes**: This file is the top of the feature chain; confirm every `CONFIG_*` used in Meson has a matching Kconfig path.

## `sources/virtualization-containers/qemu/hw/cpu/a15mpcore.c`

- **Purpose**: Emulates Cortex-A15 MPCore private peripheral block, centered on GICv2 and timer IRQ wiring.
- **Important symbols/configuration**:
  - Type: `TYPE_A15MPCORE_PRIV`.
  - Props: `num-cpu` (default 1), `num-irq` (must be 32..256).
  - GIC configured with `revision=2`; optional security/virtualization extensions mirrored from CPU0 (`has_el3`, `has_el2`) when not using in-kernel irqchip.
  - Timer-to-PPI mapping: phys=30, virt=27, hyp=26, sec=29; maintenance IRQ to PPI 25 if EL2.
- **Dependencies**: QOM/qdev/sysbus, ARM GIC class, ARM generic timer outputs from CPU objects, KVM irqchip mode checks.
- **Integration role**: Aggregates GIC MMIO windows into one container region (`0x8000`) and bridges board GPIO IRQ inputs to GIC SPIs/PPIs.
- **Risks**:
  - Assumes homogeneous CPU feature set by sampling only CPU0.
  - Relies on index-based sysbus MMIO/IRQ layout from GIC implementation; fragile if backend interface changes.
  - No vmstate/save support (“no saveable state” comment), so migration behavior depends on child devices.
- **Study notes**: Compare this with `a9mpcore.c` for architectural differences: no SCU/mptimer block, richer EL2 virtual interface mapping.

## `sources/virtualization-containers/qemu/hw/cpu/a9mpcore.c`

- **Purpose**: Emulates Cortex-A9 MPCore private peripheral region (SCU + GIC + global/private timers + watchdog).
- **Important symbols/configuration**:
  - Type: `TYPE_A9MPCORE_PRIV`.
  - Props: `num-cpu` default 1, `num-irq` validated 32..256.
  - Enforces CPU model: only `cortex-a9`.
  - GIC priority bits fixed to `5` (`A9_GIC_NUM_PRIORITY_BITS`).
  - PPI wiring per core: global timer 27, private timer 29, watchdog 30.
- **Dependencies**: `TYPE_A9_SCU`, `TYPE_ARM_GIC`, `TYPE_A9_GTIMER`, `TYPE_ARM_MPTIMER`, CPU QOM type checks.
- **Integration role**: Builds a `0x2000` private container with A9-specific register map and IRQ pass-through to parent bus.
- **Risks**:
  - Strict CPU type gate can reject near-compatible setups.
  - Like A15, assumes trustzone capability uniformity from CPU0.
  - `num-irq` must match board/SoC description or guest IRQ expectations may break.
- **Study notes**: Memory map comments are key for board integration; this model exposes only “current core” timer/watchdog views (not per-core banked windows).

## `sources/virtualization-containers/qemu/hw/cpu/arm11mpcore.c`

- **Purpose**: Emulates ARM11 MPCore private peripherals (SCU, legacy GIC behavior, per-core/current-core timer+watchdog windows).
- **Important symbols/configuration**:
  - Type: `TYPE_ARM11MPCORE_PRIV`.
  - GIC configured with legacy `revision=0`.
  - `num-priority-bits` set to `4`.
  - Default `num-irq=64` (32 internal + 32 external).
  - Map helper `mpcore_priv_map_setup()` lays out CPU-if regions and timer/watchdog banks.
- **Dependencies**: `TYPE_ARM11_SCU`, `TYPE_ARM_GIC`, `TYPE_ARM_MPTIMER`, RealView-era GIC semantics.
- **Integration role**: Provides ARM11-era MPCore private address space and PPI routing (timer 29, watchdog 30) for board models.
- **Risks**:
  - No explicit `num-irq` bounds check here (unlike A9/A15), so invalid values rely on downstream component validation.
  - Naming typo in state type (`Prive`) is consistent but easy to misread during maintenance.
- **Study notes**: Distinguish this from A9: ARM11 exposes both “current CPU” and per-specific-CPU timer/watchdog windows in map loops.

## `sources/virtualization-containers/qemu/hw/cpu/cluster.c`

- **Purpose**: Implements generic `CPU_CLUSTER` device that assigns `cluster_index` to child CPU objects.
- **Important symbols/configuration**:
  - Type: `TYPE_CPU_CLUSTER`.
  - Prop: `cluster-id` (must be `< MAX_CLUSTERS`).
  - Realize path recursively scans children and sets `CPUState.cluster_index`.
  - `user_creatable=false`.
- **Dependencies**: QOM object tree traversal, `TYPE_CPU`, `MAX_CLUSTERS` contract from CPU/core headers.
- **Integration role**: Board/SoC code creates cluster container and parents CPUs under it before realize, enabling topology metadata in CPUs.
- **Risks**:
  - Empty cluster triggers assert (developer error, hard failure).
  - Recursive child walk may include unexpected descendants if object tree parenting is sloppy.
- **Study notes**: This is topology metadata plumbing, not interrupt/MMIO logic.

## `sources/virtualization-containers/qemu/hw/cpu/core.c`

- **Purpose**: Defines abstract CPU-core device class (`TYPE_CPU_CORE`) with shared core identity/thread-count properties.
- **Important symbols/configuration**:
  - Properties: `core-id` (validated non-negative), `nr-threads` (no range check here).
  - `instance_init` seeds `nr_threads` from `current_machine->smp.threads` when machine exists.
  - Marks device category as CPU.
- **Dependencies**: Machine global (`current_machine`), QAPI visitor-based property get/set.
- **Integration role**: Common base for concrete core devices; standardizes topology-related properties.
- **Risks**:
  - `nr-threads` setter lacks validation, allowing inconsistent values if callers misuse it.
  - Initialization behavior depends on machine lifecycle timing.
- **Study notes**: Important for understanding how topology surfaces via QOM properties before CPU instantiation finalizes.

## `sources/virtualization-containers/qemu/hw/cpu/meson.build`

- **Purpose**: Build integration for `hw/cpu` sources.
- **Important symbols/configuration**:
  - Always builds `core.c`.
  - Conditionally builds `cluster.c` via `CONFIG_CPU_CLUSTER`.
  - Conditionally includes ARM MPCore files via `CONFIG_ARM11MPCORE`, `CONFIG_REALVIEW`, `CONFIG_A9MPCORE`, `CONFIG_A15MPCORE`.
- **Dependencies**: Consumes Kconfig-generated `CONFIG_*`.
- **Integration role**: Concrete bridge from configuration to compiled objects.
- **Risks**: Config drift between Kconfig and Meson condition names can create missing-type link/runtime failures.
- **Study notes**: Use this file to quickly determine which models are present in a given build.

## `sources/virtualization-containers/qemu/hw/cpu/realview_mpcore.c`

- **Purpose**: RealView-specific wrapper/routing device combining ARM11 MPCore private block with four baseboard GICs and IRQ fanout.
- **Important symbols/configuration**:
  - Type: `realview_mpcore` (`TYPE_REALVIEW_MPCORE_RIRQ`).
  - Internal state includes `ARM11MPCorePriveState priv` and `RealViewGICState gic[4]`.
  - `mpcore_irq_map[32]` remaps selected low IRQs into CPU interrupt controller lines.
  - Exposes `num-cpu` as alias to inner `priv` device.
- **Dependencies**: ARM11 MPCore private device, RealView GIC device, sysbus MMIO/IRQ wiring, GPIO routing callbacks.
- **Integration role**: Board glue logic translating shared/raw IRQ inputs to both baseboard controllers and SMP-aware CPU interrupt inputs.
- **Risks**:
  - Hardcoded IRQ routing and “normal mode” assumption (`???` comment) reduce configurability and may mismatch hardware variants.
  - Fixed MMIO base pattern for 4 GICs is board-specific and brittle outside RealView assumptions.
- **Study notes**: This is integration glue rather than reusable core IP emulation; read alongside RealView board code for full interrupt path.

