# Research: sources/graphics/xserver/hw/xfree86/dri2/pci_ids/virtio_gpu_pci_ids.h

Source group: `group-022380-87c45e18f175`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/i810_pci_ids.h`
- **Purpose:** Minimal PCI ID list for very old Intel i8xx generation GPUs, emitted through `CHIPSET(...)` macro expansion.
- **Important symbols/config:** `CHIPSET(PCI_ID, token, i8xx)` entries for `I810`, `I810_DC100`, `I810_E`, `I815`.
- **Dependencies:** Requires caller-defined `CHIPSET` macro; consumed indirectly by mapping/driver-selection code.
- **Integration role:** Supplies match IDs so DRI/Xorg logic can classify legacy Intel devices.
- **Risks:** Very short legacy table; stale/unused paths are easy to break silently if macro signatures drift.
- **Study notes:** Compare macro signature here (`chip, token, family`) with other Intel tables to avoid include-time mismatch.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/i915_pci_ids.h`
- **Purpose:** PCI IDs for early Intel integrated graphics routed to the `i915` driver family.
- **Important symbols/config:** `CHIPSET(PCI_ID, enum_like_name, "renderer string")`; spans 830M through Pineview.
- **Dependencies:** Included by code that defines `CHIPSET`; string field is used by some consumers, ignored by others.
- **Integration role:** Feeds `i915_chip_ids[]` (in driver map) for explicit ID-based dispatch.
- **Risks:** Dual-use macro shape means incorrect include context can compile but drop semantic fields.
- **Study notes:** Devices here are pre-Gen4/Gen5-era; boundary with `i965_pci_ids.h` is key for correct Intel fallback behavior.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/i965_pci_ids.h`
- **Purpose:** Large Intel PCI ID catalog from i965/g4x through Tiger Lake-era IDs.
- **Important symbols/config:** `CHIPSET(PCI_ID, family_token, "renderer string")`; guarded block `#ifndef IRIS` excludes older generations when building IRIS-targeted paths.
- **Dependencies:** Heavy macro-table include pattern; relies on external `CHIPSET` definition and optional `IRIS` preprocessor symbol.
- **Integration role:** Populates `i965_chip_ids[]` and effectively defines Intel generation/family classification in DRI/Xorg.
- **Risks:** Large manual table is drift-prone; duplicate/near-duplicate names, generation overlap, and guard-based exclusion can cause subtle misrouting.
- **Study notes:** The `#ifndef IRIS ... #endif` split is crucial; Broadwell+ entries remain outside the guard in this snapshot.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/pci_id_driver_map.h`
- **Purpose:** Central vendor/device-to-driver dispatch table for DRI2 PCI ID matching.
- **Important symbols/config:** `ARRAY_SIZE`, per-driver `*_chip_ids[]` generated via macro-included header lists, `driver_map[]` entries with `{vendor_id, driver, chip_ids, num_chips_ids}` and sentinel `{0x0000, NULL, NULL, 0}`.
- **Dependencies:** Includes all per-driver PCI ID headers; behavior toggled by `DRIVER_MAP_GALLIUM_ONLY`.
- **Integration role:** Defines matching order and fallback semantics, including wildcard rows (`chip_ids=NULL, num_chips_ids=-1`) for catch-all drivers (`i965`, `radeonsi`, `nouveau`).
- **Risks:** Ordering-sensitive: earlier rows can shadow later ones; wildcard entries can over-broaden matches if specific tables are incomplete.
- **Study notes:** Intel has both specific and wildcard `i965` rows, implying “prefer explicit IDs, then generic fallback.”

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/r200_pci_ids.h`
- **Purpose:** PCI IDs for ATI/AMD R200-era and close derivatives (RV250/RV280/RS300/RS350).
- **Important symbols/config:** `CHIPSET(PCI_ID, token, family)` with family tags like `R200`, `RV250`, `RV280`, `RS300`.
- **Dependencies:** Macro include contract from caller; consumed by `r200_chip_ids[]`.
- **Integration role:** Enables selecting `r200` driver for matching legacy Radeon chips.
- **Risks:** Legacy-only table; easy to miss edge OEM IDs, causing fallback to less-appropriate drivers.
- **Study notes:** Includes both discrete and integrated chipset variants in one list.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/r300_pci_ids.h`
- **Purpose:** Extensive PCI ID list for R300-R500 class ATI/AMD GPUs and related integrated chipsets.
- **Important symbols/config:** `CHIPSET(PCI_ID, token, family)` across many families (`R300`, `R350`, `RV3xx`, `R4xx`, `R5xx`, `RS*`).
- **Dependencies:** Same macro-generated table mechanism.
- **Integration role:** Backs `r300_chip_ids[]` for driver dispatch in Radeon legacy stack.
- **Risks:** Very large curated list; typo/duplication risk is high and hard to detect without hardware-based tests.
- **Study notes:** Family tag may group multiple close ASICs; dispatch is coarse and intentionally family-oriented.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/r600_pci_ids.h`
- **Purpose:** PCI IDs for R600-era through later pre-GCN/early transitional AMD GPUs (plus APUs/chipsets in this range).
- **Important symbols/config:** `CHIPSET(PCI_ID, token, family)` with families like `R600`, `RV6xx`, `RV7xx`, `CAYMAN`, `BARTS`, `TURKS`, `ARUBA`.
- **Dependencies:** Included into `r600_chip_ids[]` via macro expansion.
- **Integration role:** Defines coverage for `r600` driver mapping in `driver_map[]`.
- **Risks:** Boundary with `radeonsi` generation can be tricky; wrong placement affects feature level and performance path.
- **Study notes:** Contains both desktop and integrated/APU IDs, indicating broad legacy Gallium coverage.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/radeon_pci_ids.h`
- **Purpose:** Small PCI ID set for earliest Radeon generations (`r100`-class path).
- **Important symbols/config:** `CHIPSET(PCI_ID, token, family)` including `R100`, `RV100`, `RV200`, `RS100/200`; includes `RN50_*` marked `UNKNOWN`.
- **Dependencies:** Used when `DRIVER_MAP_GALLIUM_ONLY` is not defined.
- **Integration role:** Feeds `r100_chip_ids[]` for classic `radeon` driver selection.
- **Risks:** Conditional compilation can remove this path entirely; unknown-family entries suggest special handling elsewhere.
- **Study notes:** If Gallium-only builds are enabled, this table is compiled out from the map.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/radeonsi_pci_ids.h`
- **Purpose:** PCI IDs for Southern Islands and newer AMD generations intended for `radeonsi`.
- **Important symbols/config:** `CHIPSET(PCI_ID, token, family)` spanning `TAHITI`, `PITCAIRN`, `VERDE`, `POLARIS*`, `VEGA*`, `RAVEN`, etc.
- **Dependencies:** Same macro-table pattern; in current `pci_id_driver_map.h` snippet, `radeonsi` is matched by vendor wildcard rather than this explicit table.
- **Integration role:** Likely shared with other compilation units for feature/family classification even if not used directly in `driver_map[]` here.
- **Risks:** Possible divergence risk: explicit IDs here vs wildcard mapping there can lead to inconsistent logic across components.
- **Study notes:** Many symbol names intentionally end with `_` placeholders, suggesting token naming conventions rather than user-visible strings.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/virtio_gpu_pci_ids.h`
- **Purpose:** Minimal PCI IDs for VirtIO GPU variants.
- **Important symbols/config:** Two IDs via `CHIPSET(0x0010, VIRTGL, VIRTGL)` and `CHIPSET(0x1050, VIRTGL, VIRTGL)`.
- **Dependencies:** Consumed into `virtio_gpu_chip_ids[]`.
- **Integration role:** Enables explicit virtio GPU driver match (`vendor 0x1af4`) in `driver_map[]`.
- **Risks:** Very small table; missing device IDs would break virtio acceleration selection.
- **Study notes:** Both entries map to same family token, so differentiation is by ID only.

## `sources/graphics/xserver/hw/xfree86/dri2/pci_ids/vmwgfx_pci_ids.h`
- **Purpose:** PCI ID list for VMware SVGA device.
- **Important symbols/config:** Single entry `CHIPSET(0x0405, SVGAII, SVGAII)`.
- **Dependencies:** Included into `vmwgfx_chip_ids[]`.
- **Integration role:** Supports explicit vmwgfx selection for vendor `0x15ad` in `driver_map[]`.
- **Risks:** Single-point table; if VMware exposes alternative IDs, matching fails without update.
- **Study notes:** Straightforward one-device mapping; good candidate for automated validation against known PCI IDs.

