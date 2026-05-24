# Research: sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/device.rs

Source group: `group-036601-5c7d847a39e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/device.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/device.rs)

- **Purpose**: Full Rust HPET device model for QEMU SysBus, including MMIO register emulation, timer scheduling, IRQ delivery (legacy/IOAPIC-like/FSB), reset/realize lifecycle, and migration state handling.
- **Important symbols/configuration**:
  - Core structs: `HPETState`, `HPETRegisters`, `HPETTimer`, `HPETTimerRegisters`.
  - Register decode enums: `GlobalRegister`, `TimerRegister`, `DecodedRegister`.
  - Key constants define HPET register layout and bitfields (capability/config/int routing), timer count bounds (`HPET_MIN_TIMERS=3`, `HPET_MAX_TIMERS=24`), timing base (`HPET_CLK_PERIOD=10ns`), and IRQ routing dimensions.
  - Device properties: `msi` flag, `hpet-intcap`, `timers` count.
  - Migration: `VMSTATE_HPET`, timer migration struct `HPETTimerMigration`, optional subsections for RTC level and offset.
- **Dependencies**:
  - QEMU Rust subsystems: `qom`, `hwcore`, `system`, `util`, `bql`, `migration`, `common`.
  - C bindings used for memory/interrupt side effects (`address_space_stl_le`, `address_space_memory`).
  - Local module: `HPETFwConfig` for firmware-facing HPET block registration.
- **Integration role**:
  - Exposes type `hpet` (`TYPE_HPET`) as a SysBus device with MMIO region and IRQ lines.
  - Bridges guest MMIO register accesses to QEMU timer backend (`CLOCK_VIRTUAL`) and interrupt outputs.
  - Coordinates compatibility-critical state transfer through migration hooks (`pre_save`, `post_load`, validation of `num_timers`).
- **Risks / sharp edges**:
  - Multiple `unsafe` paths (`NonNull`, global C bindings, object init pinning) rely on strict lifecycle/BQL assumptions.
  - Timing arithmetic and 32-bit mode wrap behavior are subtle; periodic and one-shot semantics can regress with small logic changes.
  - Legacy routing behavior includes explicit FIXME around IOAPIC case; current behavior may intentionally simplify spec paths.
  - Global config/state coupling (`hpet_offset`, timer `last`, int status) can cause hard-to-debug storms if rearm/clear ordering changes.
- **Study notes**:
  - Tracepoints are rich; use them to validate register writes and timer expirations before modifying logic.
  - Read paths in order: `decode` -> `read/write` -> per-register handlers -> `set_timer/arm_timer/callback`.
  - Migration correctness depends on matching timer count and restoring hidden timer fields (`cmp64` recomputed in `post_load`).

## [sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/fw_cfg.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/fw_cfg.rs)

- **Purpose**: Maintains firmware-visible HPET table (`hpet_fw_cfg`) and per-instance registration metadata (HPET ID assignment + MMIO address/block ID publication).
- **Important symbols/configuration**:
  - Packed structs: `HPETFwEntry`, `HPETFwConfig`.
  - Global mutable static: `hpet_fw_cfg` initialized with `count = u8::MAX` sentinel.
  - Limits: maximum 8 event timer blocks per spec (`HPET_MAX_NUM_EVENT_TIMER_BLOCK`).
  - APIs: `assign_hpet_id()` and `update_hpet_cfg(...)`.
- **Dependencies**:
  - `common::Zeroable` for zero-init constants.
  - `util::ensure!` for bounds enforcement.
  - `bql::is_locked()` assertion to gate all mutable global access.
- **Integration role**:
  - Called from device realize/reset flow to allocate stable HPET instance IDs and publish capability/address into firmware-consumable structure.
- **Risks / sharp edges**:
  - Global `static mut` is inherently unsafe; correctness depends entirely on BQL discipline.
  - Sentinel-based init (`u8::MAX`) is simple but easy to misuse if external code mutates state unexpectedly.
  - Hard cap of 8 is enforced; multi-instance platforms must handle allocation failure.
- **Study notes**:
  - Any future concurrency refactor must replace or strictly encapsulate `static mut`.
  - Validate firmware consumer expectations for packed layout/alignment before changing struct fields.

## [sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/lib.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/hw/timer/hpet/src/lib.rs)

- **Purpose**: Crate entrypoint for the HPET device model.
- **Important symbols/configuration**:
  - Re-exports modules: `device`, `fw_cfg`.
  - Defines QOM type name constant: `TYPE_HPET = c"hpet"`.
- **Dependencies**:
  - Standard `CStr` literal support and sibling modules only.
- **Integration role**:
  - Provides canonical type identifier consumed by `ObjectType` impl in `device.rs`.
- **Risks / sharp edges**:
  - Minimal file; main risk is accidental type-name mismatch breaking QOM registration/discovery.
- **Study notes**:
  - Keep `TYPE_HPET` synchronized with any machine/device registration logic outside this module.

