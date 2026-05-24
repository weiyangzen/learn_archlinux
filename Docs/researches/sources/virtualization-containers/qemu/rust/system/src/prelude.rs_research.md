# Research: sources/virtualization-containers/qemu/rust/system/src/prelude.rs

Source group: `group-036609-973d27352dd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/system/src/lib.rs`

**Purpose**
- Crate entrypoint for Rust-side QEMU `system` bindings.
- Re-exports core modules (`memory`, `sysbus`) plus raw FFI layer as `bindings`.

**Important symbols/config**
- `pub use system_sys as bindings;`: exposes generated low-level C bindings.
- `pub mod prelude;`: curated blanket-import surface for downstream device code.
- `#[rustfmt::skip]` comment indicates deliberate one-item-per-`use` style in prelude-facing code.

**Dependencies**
- Internal modules: `memory`, `sysbus`, `prelude`.
- External crate: `system_sys` (bindgen/built bindings).

**Integration role**
- Acts as API aggregator: consumers can import this crate and get both safe wrappers and raw bindings from one place.

**Risks**
- Broad `pub use ...::*` can hide API growth/compatibility changes unless reviewed carefully.

**Study notes**
- Start here to map public API boundaries before diving into module internals.


## `sources/virtualization-containers/qemu/rust/system/src/memory.rs`

**Purpose**
- Safe-ish Rust wrappers and builder utilities for QEMU memory APIs:
  - `MemoryRegion`
  - `MemoryRegionOps`
  - `MemTxAttrs`.

**Important symbols/config**
- `MemoryRegionOps<T>` wraps `bindings::MemoryRegionOps` with `PhantomData<fn(&T)>` to encode callback receiver type.
- `MemoryRegionOpsBuilder<T>` provides const builder methods:
  - callbacks: `read`, `write`
  - endianness: `big_endian`, `little_endian`
  - access constraints: `valid_sizes`, `valid_unaligned`, `impl_sizes`, `impl_unaligned`
  - `build`, `new`, `Default`.
- Callback trampolines:
  - `memory_region_ops_read_cb`
  - `memory_region_ops_write_cb`
  - bridge C ABI to `FnCall` trait-based Rust call sites.
- `MemoryRegion` (`repr(transparent)`, `common::Wrapper`) around opaque C type.
- `MemoryRegion::init_io` initializes MMIO region via `memory_region_init_io`.
- `MEMTXATTRS_UNSPECIFIED`: canonical “attributes not provided” sentinel.

**Dependencies**
- `common` (`FnCall`, `MaybeUninitField`, `Zeroable`, `Opaque`)
- `qom::prelude::*` (object model integration)
- `crate::bindings` / `system_sys` symbols (`MemoryRegionOps`, `MemTxAttrs`, `device_endian`, `memory_region_init_io`).

**Integration role**
- Central memory/MMIO abstraction used by devices and sysbus registration paths.
- Links QOM object ownership (`owner` pointer) to memory callback dispatch.

**Risks**
- Unsafe pointer casts in callback trampolines and `do_init_io`; type/lifetime mismatch would be UB.
- `CString::new(name).unwrap()` panics on interior NUL; relies on trusted static names.
- `unsafe impl Send/Sync` on `MemoryRegion` assumes external synchronization discipline.
- Callback storage requires `'static` ops object; misuse could lead to dangling function table assumptions.

**Study notes**
- Verify where `MemoryRegionOpsBuilder` instances are declared `static`.
- Trace `MaybeUninitField` parent linkage to ensure owner lifetime and object layout invariants hold.


## `sources/virtualization-containers/qemu/rust/system/src/prelude.rs`

**Purpose**
- Defines minimal “blanket import” set for common system-device development.

**Important symbols/config**
- Re-exports memory types: `hwaddr`, `MemoryRegion`, `MemoryRegionOps`, `MemoryRegionOpsBuilder`, `MemTxAttrs`.
- Re-exports sysbus types/traits: `SysBusDevice`, `SysBusDeviceClassExt`, `SysBusDeviceImpl`, `SysBusDeviceMethods`.

**Dependencies**
- Internal modules `memory` and `sysbus`.

**Integration role**
- Convenience import layer to reduce repetitive imports in device implementations.

**Risks**
- Prelude expansion can silently change downstream namespace and trait resolution.

**Study notes**
- Compare with actual downstream usage to keep prelude focused and stable.


## `sources/virtualization-containers/qemu/rust/system/src/sysbus.rs`

**Purpose**
- Rust bindings/wrappers for QEMU `sysbus` device functionality (MMIO, IRQ wiring, realize flow).

**Important symbols/config**
- `SysBusDevice` wrapper (`repr(transparent)`, `common::Wrapper`) over `system_sys::SysBusDevice`.
- `ObjectType` impl sets `TYPE_NAME` to `TYPE_SYS_BUS_DEVICE`.
- `SysBusDeviceImpl` trait extends `DeviceImpl` for Rust device subclasses.
- `SysBusDeviceClassExt::class_init` forwards to parent class init.
- `SysBusDeviceMethods` trait provides core operations:
  - `init_mmio`, `init_irq`
  - `mmio_addr`, `mmio_map`
  - `connect_irq`
  - `sysbus_realize` returning `util::Result<()>`.

**Dependencies**
- `hwcore` (`IRQState`, prelude incl. interrupt types)
- `qom::prelude::*` (object/device traits)
- `util::{Error, Result}` (error bridge)
- `system_sys` FFI calls (`sysbus_*` functions)
- `crate::MemoryRegion`.

**Integration role**
- Main bridge from Rust device objects to board wiring lifecycle:
  - publish MMIO windows
  - export/connect interrupts
  - realize device via QEMU error-path conventions.

**Risks**
- Many methods require BQL (`assert!(bql::is_locked())`); misuse outside lock will panic.
- `id.try_into().unwrap()` for index conversions can panic on oversized ids.
- `mmio_addr` directly indexes C array after conversion; relies on valid `id` bounds and initialized sysbus state.
- Unsafe FFI calls assume object pointer validity and QOM type correctness.

**Study notes**
- Audit all callers for BQL lock discipline before invoking these methods.
- Add/locate bounds checks around MMIO/IRQ indices at higher layers if user input can influence ids.
- TODO markers indicate missing virtual-method coverage and possible guest-address typing improvements.

