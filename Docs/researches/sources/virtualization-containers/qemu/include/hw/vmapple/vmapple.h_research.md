# Research: sources/virtualization-containers/qemu/include/hw/vmapple/vmapple.h

Source group: `group-036430-5f0421e3f415`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/vmapple/vmapple.h`

### Purpose
Defines QEMU QOM type-name string constants for devices tied to the `VMApple` machine type. This is a lightweight shared header used to keep type identifiers centralized and consistent.

### Important symbols / configuration
- `TYPE_APPLE_AES` = `"apple-aes"`
- `TYPE_VMAPPLE_BDIF` = `"vmapple-bdif"`
- `TYPE_VMAPPLE_CFG` = `"vmapple-cfg"`
- `TYPE_VMAPPLE_VIRTIO_BLK_PCI` = `"vmapple-virtio-blk-pci"`

These strings are typically consumed by QOM registration/lookup paths (`type_init`, `object_new`, `qdev` composition, etc.).

### Dependencies
- No direct includes besides its own header guard.
- Implicit dependency on QEMU’s QOM type system conventions: these identifiers must match names used in corresponding implementation/registration units.

### Integration role
Acts as a canonical interface point between VMApple machine wiring code and concrete device implementations. Prevents duplicated literals and reduces mismatch risk when creating/attaching VMApple-specific devices.

### Risks
- Pure string contract: typos or drift between this header and implementation registration names can cause runtime type resolution failures.
- No compile-time linkage to implementations, so breakage may only appear at init/probe/runtime paths.

### Study notes
- Trace each macro to its defining `.c` file where `TypeInfo` is registered to verify one-to-one mapping.
- Check where these macros are referenced in VMApple machine construction to understand boot/device graph.
- For refactors, keep macro names stable or update all call sites and registration strings atomically.

