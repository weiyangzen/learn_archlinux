# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/g_nv_name_released.h

Source group: `group-021668-f8cb7dbf9b16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/g_nv_name_released.h`

- **Purpose**
  - Defines a large, released NVIDIA PCI ID → product-name mapping table for Nouveau/Mesa-side identification.
  - Covers consumer, workstation, datacenter, laptop, OEM-specific, and vGPU/GRID profile names.

- **Important symbols / configuration**
  - `CHIPS_RELEASED`:
    - `devID` (`unsigned short`)
    - `subSystemID` (`unsigned short`)
    - `subSystemVendorID` (`unsigned short`)
    - `name` (`const char *`)
  - `static const CHIPS_RELEASED sChipsReleased[]`:
    - Huge static table of entries.
    - Uses `0x0000` subsystem/vendor values as generic fallbacks for a given `devID`.
    - Includes many exact subsystem overrides (OEM branding and virtual profile names).
  - Include guard: `G_NV_NAME_RELEASED_H`.
  - License: MIT (NVIDIA copyright notice).

- **Dependencies**
  - No external headers or macros required in this file.
  - Depends on consuming code to provide lookup logic (not present here) and tie-break behavior.

- **Integration role**
  - Acts as a data source for user-visible GPU naming in the Nouveau stack.
  - Likely consumed by PCI ID lookup paths that prefer specific `(devID, subSystemID, subSystemVendorID)` matches, with generic fallback entries.
  - Encodes both physical SKU names (e.g., GeForce/RTX/A/H/L series) and virtualized profile names (`GRID ...`, `...-xQ/-xA/-xC` style).

- **Risks / maintenance concerns**
  - **Staleness risk:** fast-moving GPU launches make this table age quickly.
  - **Ambiguity risk:** many overlapping `devID` entries rely on consumer-side match ordering.
  - **Data consistency risk:** branding variants and OEM aliases can drift or conflict.
  - **Binary/build overhead:** `static const` array in a header can create one copy per translation unit that includes it.
  - **Validation gap:** no in-file assertions, schema checks, or generated metadata markers.

- **Study notes**
  - Treat this as authoritative mapping data, not logic.
  - For debugging misidentification, inspect:
    1. exact subsystem triplet presence,
    2. fallback `0x0000` entries,
    3. lookup precedence in the caller.
  - The suffix patterns in GRID/A/H/L profile names indicate partition/profile variants; understanding those naming conventions helps interpret reported devices.

