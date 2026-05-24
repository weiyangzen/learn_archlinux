# Research: sources/virtualization-containers/qemu/include/hw/cpu/arm11mpcore.h

Source group: `group-036378-57b263b565b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/cpu/a15mpcore.h`
- Purpose: Declares QOM/SysBus state for Cortex-A15 MPCore private peripheral emulation (`TYPE_A15MPCORE_PRIV`).
- Important symbols/config: `A15MPPrivState` with `num_cpu`, `num_irq`, `MemoryRegion container`, embedded `GICState gic`.
- Dependencies: `sysbus.h` (device base), `arm_gic.h` (interrupt controller), `qom/object.h` (type system/macros).
- Integration role: Acts as a composite private-peripheral device wrapper; exposes CPU/IRQ sizing knobs and owns the mapped private region plus GIC instance.
- Risks: Header only shows GIC (no SCU/timers), so behavior parity vs other MPCore variants depends on implementation files; wrong `num_cpu/num_irq` wiring could misroute interrupts.
- Study notes: Compare with A9/ARM11 variants to understand which blocks are intentionally omitted for A15.

## `sources/virtualization-containers/qemu/include/hw/cpu/a9mpcore.h`
- Purpose: Declares state for Cortex-A9 MPCore internal peripheral block (`TYPE_A9MPCORE_PRIV`).
- Important symbols/config: `A9MPPrivState` includes `num_cpu`, `num_irq`, `container`, plus `A9SCUState scu`, `GICState gic`, `A9GTimerState gtimer`, `ARMMPTimerState mptimer`, `ARMMPTimerState wdt`.
- Dependencies: SCU (`a9scu.h`), GIC, global timer (`a9gtimer.h`), private timer/watchdog (`arm_mptimer.h`), SysBus/QOM.
- Integration role: Central per-cluster private peripheral aggregate for A9 machines; bundles coherency control, interrupt distribution, and per-core timing/watchdog blocks.
- Risks: Multiple embedded timer blocks increase reset/migration/state-sync complexity; `num_cpu` must stay consistent across SCU/GIC/timer fanout.
- Study notes: Follow realize/reset code to confirm MMIO subregion layout order and IRQ line wiring between gtimer/mptimer/wdt and GIC.

## `sources/virtualization-containers/qemu/include/hw/cpu/arm11mpcore.h`
- Purpose: Declares ARM11 MPCore private peripheral emulation state (`TYPE_ARM11MPCORE_PRIV`).
- Important symbols/config: `ARM11MPCorePriveState` with `num_cpu`, `num_irq`, `container`, `ARM11SCUState scu`, `GICState gic`, `ARMMPTimerState mptimer`, `ARMMPTimerState wdtimer`.
- Dependencies: ARM11 SCU, ARM GIC, ARM MP timer, SysBus/QOM.
- Integration role: ARM11-era equivalent of MPCore private block aggregation for board models.
- Risks: Type name `ARM11MPCorePriveState` appears to use “Prive” spelling; potential confusion when grepping/refactoring. As with A9, incorrect CPU-count propagation can break per-core interrupt/timer behavior.
- Study notes: Check implementation for naming consistency and whether the spelling is historical ABI/API surface that must remain unchanged.

## `sources/virtualization-containers/qemu/include/hw/cpu/cluster.h`
- Purpose: Defines generic QEMU CPU cluster object model (`TYPE_CPU_CLUSTER`) and semantics.
- Important symbols/config: `CPUClusterState` with `cluster_id`; `MAX_CLUSTERS 255` due to TCG 8-bit storage and `0xFF` reserved for default “no explicit cluster”.
- Dependencies: `qdev.h` (`DeviceState`), `qom/object.h`.
- Integration role: Topology grouping abstraction for “identical CPUs with same system view”; used by machine/CPU composition via QOM child relationships.
- Risks: Contract (“add all CPUs before realize”) is documented but not enforced by QOM hooks; misordered construction can produce subtle incorrect behavior. Cluster ID is internal-only and should not leak to guest/user interfaces.
- Study notes: Review realize path assertions and TCG code paths consuming cluster IDs to understand failure modes when limits/ordering are violated.

## `sources/virtualization-containers/qemu/include/hw/cpu/core.h`
- Purpose: Declares abstract CPU-core device type (`TYPE_CPU_CORE`) for topology representation.
- Important symbols/config: `CPUCore` fields `core_id`, `nr_threads`; property name macro `CPU_CORE_PROP_CORE_ID`.
- Dependencies: `qdev.h`, `qom/object.h`.
- Integration role: Provides a reusable core-level container/metadata node in QOM device trees; ties into CPU topology/property plumbing.
- Risks: Comment requires topology field names to stay synced with `CpuInstanceProperties`; drift can cause property mapping bugs across CLI/machine code paths.
- Study notes: Trace where `CPU_CORE_PROP_CORE_ID` is registered/read and where `nr_threads` is consumed to verify topology consistency end-to-end.

