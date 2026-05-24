# Research: sources/virtualization-containers/qemu/pc-bios/qemu_logo.svg

Source group: `group-036542-431a25012e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/pc-bios/qemu.rsrc`

- **Purpose**: Classic Mac resource data file containing an icon resource for QEMU-related firmware/driver artifacts.
- **Important symbols/config**:
  - `data 'icns' (-16455)` indicates an Apple icon family resource with a negative resource ID (typical for system/driver-style resources).
  - Payload is large hex-encoded binary blocks (multiple icon bitmap/mask representations inside one `icns` container).
- **Dependencies**:
  - Apple Resource Manager / Rez-style resource handling.
  - Consumers that can parse `icns` from resource forks or embedded resource blobs.
- **Integration role**:
  - Branding/identification asset used by Mac-side components in `pc-bios` packaging (likely paired with the Mac video driver artifacts in this directory).
- **Risks**:
  - Binary blob is not human-maintainable; accidental edits are hard to validate.
  - Legacy format coupling (classic Mac resource conventions) can break in modern tooling pipelines.
- **Study notes**:
  - Treat as generated/static asset.
  - If provenance is needed, compare against the SVG/logo sources and historical build scripts rather than editing inline.

---

### `sources/virtualization-containers/qemu/pc-bios/qemu_logo.svg`

- **Purpose**: Source vector artwork for the QEMU mascot/logo (“Kew the Angry Emu”) and “EMU” text mark.
- **Important symbols/config**:
  - Inkscape-authored SVG (`inkscape:version="0.48.3.1"`), many `linearGradient`/`radialGradient` definitions.
  - Metadata includes:
    - Title: `Kew the Angry Emu`
    - Creator: `Benoît Canet`
    - License: `CC BY 3.0`
    - Date: `2012-02-15`
    - Source URL from qemu-devel archive.
  - Main drawing in `g#layer1` with paths, black circle/rect elements, orange emu path, and text `EMU`.
- **Dependencies**:
  - SVG renderers and/or Inkscape for editing.
  - License compliance process (attribution requirements).
- **Integration role**:
  - Canonical editable logo asset; likely upstream for raster/icon derivatives used elsewhere in `pc-bios`.
- **Risks**:
  - Heavy Inkscape-specific metadata and duplicated gradients increase file complexity.
  - Attribution obligations from CC BY 3.0 must be preserved in downstream usage.
- **Study notes**:
  - For cleanup, distinguish visual geometry from editor metadata to avoid unintentional rendering changes.
  - If regenerating raster/icon assets, preserve licensing metadata trail.

---

### `sources/virtualization-containers/qemu/pc-bios/qemu_vga.ndrv`

- **Purpose**: Binary Mac NDRV video driver for QEMU VGA (PowerPC PEF format), used by Apple firmware/OS paths.
- **Important symbols/config** (from embedded strings):
  - Format signature: `Joy!peffpwpc` (PEF/PowerPC).
  - Driver entry/command handlers: `DoDriverIO`, `DriverInitializeCmd`, `DriverStatusCmd`, `DriverControlCmd`, `DriverOpenCmd`, `DriverCloseCmd`, `DriverGestaltHandler`, etc.
  - GraphicsCore APIs: `GraphicsCoreSetMode`, `GraphicsCoreGetMode`, `GraphicsCoreGetCurrentMode`, cursor/power/sync/gamma functions.
  - PCI/registry interaction strings: `assigned-addresses`, `AAPL,address`, BAR validation messages.
  - QEMU/Bochs VBE clues: `DISPI_ID=%04x VMEM=%d Mb`, `QemuVga v1.00`.
  - Linked libs (string table): `DriverServicesLib`, `NameRegistryLib`, `PCILib`, `VideoServicesLib`.
- **Dependencies**:
  - Classic Apple driver runtime and registry services.
  - PCI config access and VGA MMIO/FB BAR mapping.
  - QEMU VGA device behavior expected by this driver.
- **Integration role**:
  - Firmware/boot-time display enablement for Mac environments under QEMU; bridges Apple driver model to QEMU VGA hardware interface.
- **Risks**:
  - Opaque binary: difficult to audit/patch, high reverse-engineering cost.
  - Legacy ABI/runtime coupling (PowerPC NDRV) may fail silently outside intended firmware/OS contexts.
  - Mode-setting and MMIO assumptions can regress with device-model changes.
- **Study notes**:
  - Best analyzed with `strings`, PEF disassembly, and old Apple NDRV docs.
  - Keep as immutable artifact unless full toolchain/provenance for rebuild is available.


