# Research: sources/virtualization-containers/qemu/rust/hw/core/src/prelude.rs

Source group: `group-036597-562c2e3268d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/hw/core/src/irq.rs`

- **Purpose**: Rust-side wrapper for QEMU IRQ plumbing, exposing typed interrupt sources (`InterruptSource<T>`) and QOM type binding for `IRQState`.
- **Important symbols/config**:
  - `IRQState`: opaque wrapper over `bindings::IRQState`.
  - `InterruptSource<T>`: stores `*mut IRQState` in `BqlCell`, generic over value type where `c_int: From<T>`.
  - `InterruptSource<bool>` convenience methods: `raise`, `lower`, `pulse`.
  - `set(level)` calls `qemu_set_irq`.
  - `as_ptr` / `slice_as_ptr`: pointer export for C APIs (`qdev_init_gpio_out` style).
  - `Default`: starts disconnected (`NULL` IRQ sink).
  - `ObjectType for IRQState`: binds `TYPE_IRQ`; `qom_isa!(IRQState: Object)`.
- **Dependencies**: `bql` (lock discipline), `common::Opaque`, `qom`, raw `bindings`, `qemu_set_irq`.
- **Integration role**: Core bridge between Rust device models and QEMU C interrupt graph; used by `qdev.rs` GPIO output initialization.
- **Risks**:
  - Safety relies on BQL correctness and pointer lifetime guarantees across FFI.
  - `slice_as_ptr` asserts non-empty slice; caller must avoid empty arrays.
  - `Sync` is manually `unsafe impl`; misuse outside BQL rules can race.
- **Study notes**: This file encodes a key rule: device IRQs are modeled active-high in Rust, polarity adaptation is external (board/wiring).

## `sources/virtualization-containers/qemu/rust/hw/core/src/lib.rs`

- **Purpose**: Crate entry point/re-export hub for Rust hardware core helpers.
- **Important symbols/config**:
  - Re-exports: `hwcore_sys as bindings`, `qemu_macros::Device`, `qom`.
  - Modules: `irq`, `qdev`, and `prelude`.
  - Public surface: `pub use irq::*; pub use qdev::*;`.
- **Dependencies**: Generated/sys bindings crate (`hwcore_sys`), macro crate (`qemu_macros`), `qom`.
- **Integration role**: Defines the ergonomic API boundary consumed by Rust device implementations.
- **Risks**:
  - Broad wildcard re-exports can couple downstream code to internal symbol layout.
- **Study notes**: `prelude` is intentionally one-item-per-use for readability; this crate is designed as a “device authoring” facade.

## `sources/virtualization-containers/qemu/rust/hw/core/src/prelude.rs`

- **Purpose**: Blanket-import module for common device-development traits/types.
- **Important symbols/config**:
  - Re-exports `Clock`, `DeviceState`, `DeviceImpl`, `DeviceMethods`, `DeviceClassExt`, `ResettablePhasesImpl`, `ResetType`, `InterruptSource`.
- **Dependencies**: Internal `qdev` and `irq` modules.
- **Integration role**: Reduces import friction for Rust QEMU device code (`use hw::core::prelude::*` pattern).
- **Risks**:
  - Prelude growth can hide where symbols originate, increasing implicit coupling.
- **Study notes**: Good index of what the crate considers “essential” for typical device implementations.

## `sources/virtualization-containers/qemu/rust/hw/core/src/qdev.rs`

- **Purpose**: Main Rust binding layer for QEMU device model mechanics: device class init, reset phases, properties, clocks, GPIO in/out, and migration linkage.
- **Important symbols/config**:
  - Wrappers: `Clock`, `DeviceState` (`Opaque<bindings::...>`), both `Send + Sync` unsafe impls.
  - Reset traits/callbacks:
    - `ResettablePhasesImpl` (`ENTER`, `HOLD`, `EXIT` function constants).
    - FFI trampolines: `rust_resettable_{enter,hold,exit}_fn`.
    - `ResettableClass::class_init` installs callbacks conditionally.
  - Property system:
    - `unsafe trait QDevProp` with `BASE_INFO`/`BIT_INFO`.
    - `impl_qdev_prop!` macro maps Rust primitives and `CharFrontend` to QEMU property descriptors.
    - `unsafe trait DevicePropertiesImpl` with static `PROPERTIES`.
  - Device trait and realize path:
    - `DeviceImpl` combines object/reset/property traits and `IsA<DeviceState>`.
    - Optional `REALIZE` and `VMSTATE`.
    - `rust_realize_fn` propagates Rust `Result` via QEMU `Error`.
    - `DeviceClassExt::class_init` wires realize, vmstate, props, resettable, then parent init.
  - Device methods:
    - `prop_set_chr`, `init_gpio_in`, `init_gpio_out`.
    - `init_gpio_in` enforces callback presence at compile time (`const assert!(F::IS_SOME)`).
  - Clock init/utilities:
    - `init_clock_in/out` and callback trampoline.
    - period/hz conversion helpers; `PERIOD_1SEC`.
  - QOM type bindings:
    - `ObjectType` for `DeviceState` (`TYPE_DEVICE`) and `Clock` (`TYPE_CLOCK`), plus `qom_isa!`.
    - `impl_vmstate_c_struct!(Clock, bindings::vmstate_clock)`.
- **Dependencies**: `qom`, `common`, `migration`, `util`, `chardev`, `bql`, raw `bindings`, and IRQ module (`InterruptSource`).
- **Integration role**: Central adapter layer allowing Rust types/traits to participate in QEMU’s C-based QOM/qdev lifecycle and callback ABI.
- **Risks**:
  - Multiple `unsafe extern "C"` trampolines depend on correct object downcasts and lifetime assumptions.
  - `unwrap()` on `NonNull::new` assumes non-null pointers from QEMU; violation crashes.
  - BQL expectations are explicit in some methods but not universally asserted.
  - CString conversion (`CString::new`) panics on interior NUL in names/property strings.
  - `period_from_hz`/`period_to_hz` return `0` on divide-by-zero path; callers must interpret `0` carefully.
- **Study notes**:
  - This file is the core trait-contract surface for writing Rust devices in QEMU.
  - Read alongside derive macro behavior (`qemu_macros::Device`) and C-side qdev/resettable APIs for full lifecycle understanding.

