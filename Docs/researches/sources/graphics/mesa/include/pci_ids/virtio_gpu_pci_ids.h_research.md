# Research: sources/graphics/mesa/include/pci_ids/virtio_gpu_pci_ids.h

Source group: `group-020662-c3f58e8a987e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/pci_ids/crocus_pci_ids.h`

- **Purpose**: PCI ID table for Intel generations handled by the Crocus path (older Intel iGPUs), mapping device IDs to internal GPU family tokens plus user-facing renderer strings.
- **Important symbols/config**: Repeated `CHIPSET(...)` macro entries with 4 fields (`pci_id`, internal codename like `hsw_gt2`, short tag like `"HSW GT2"`, renderer label). One explicit comment notes renderer override for `0x22b1` in `brw_get_renderer_string`.
- **Dependencies**: Requires `CHIPSET` macro definition from includer; depends on external renderer-string logic for special cases.
- **Integration role**: Used during device detection/probing to select driver behavior by platform bucket (BW/CL/SNB/HSW/BYT/CHV, etc.) and expose recognizable GPU names.
- **Risks**: Missing/new IDs cause unsupported hardware; wrong family bucket can select wrong feature set; renderer string drift/confusion vs actual SKU naming.
- **Study notes**: Entry density is highest around Haswell variants; many IDs differ by segment/OEM binning but share internal family tokens.

## FILE: `sources/graphics/mesa/include/pci_ids/i830_pci_ids.h`

- **Purpose**: Minimal PCI ID list for very early Intel i830-era hardware families.
- **Important symbols/config**: `CHIPSET(id, token, "name")` 3-arg form; tokens include `I830_M`, `845_G`, `I855_GM`, `I865_G`.
- **Dependencies**: Include-time `CHIPSET` macro contract differs from newer tables (fewer args).
- **Integration role**: Legacy hardware gating for old Intel driver paths.
- **Risks**: Small table means omissions are easy; macro signature mismatch with includer would break compile.
- **Study notes**: This is a compact legacy compatibility list, not a modern feature taxonomy.

## FILE: `sources/graphics/mesa/include/pci_ids/i915_pci_ids.h`

- **Purpose**: PCI ID mapping for Intel 915/945/G33/Q35-era and Pineview devices.
- **Important symbols/config**: Same 3-arg `CHIPSET` style; internal tokens like `I915_GM`, `I945_GME`, `PNV_GM`.
- **Dependencies**: Depends on driver-side enums/macros matching token names.
- **Integration role**: Connects PCI probe to i915-class internal chipset handling.
- **Risks**: Incorrect token mapping can route to wrong capability path; naming may hide silicon differences inside same marketed family.
- **Study notes**: Includes both desktop and mobile/mobile-atom-era IDs in one list.

## FILE: `sources/graphics/mesa/include/pci_ids/iris_pci_ids.h`

- **Purpose**: Large Intel PCI ID registry for Iris driver scope (Broadwell through many modern/discrete generations).
- **Important symbols/config**: Mostly `CHIPSET(id, family_token, short_tag, renderer)`; some entries add `FORCE_PROBE` as extra flag (e.g., NVL IDs), indicating guarded/opt-in probing.
- **Dependencies**: Requires macro variants supporting optional extra args; depends on family tokens (`bdw_gt*`, `skl_gt*`, `dg2_*`, `mtl_*`, etc.) defined elsewhere.
- **Integration role**: Core dispatch table for selecting architecture-specific codepaths, feature enables, and exposed renderer text across many Intel platforms (integrated + discrete).
- **Risks**: High churn area; stale IDs can block support on new SKUs; mis-binned GT tier can misconfigure features/perf; FORCE_PROBE entries imply potential instability by design.
- **Study notes**: Tracks Intel platform progression (BDW→SKL→KBL/CFL→ICL/TGL/ADL/RPL→DG/Arc→MTL/ARL/BMG/PTL/NVL). Useful as a hardware timeline plus support policy indicator.

## FILE: `sources/graphics/mesa/include/pci_ids/r300_pci_ids.h`

- **Purpose**: ATI/AMD R3xx–R5xx and RS integrated-family PCI IDs for the r300-era stack.
- **Important symbols/config**: `CHIPSET(id, internal_token, family_macro)` pattern, where final arg is architecture family bucket (`R300`, `R420`, `RV530`, `RS740`, etc.).
- **Dependencies**: Expects family macros/tokens to map to architecture feature tables in r300 driver code.
- **Integration role**: Device-ID-to-family classification for legacy Radeon generations and integrated RS chipsets.
- **Risks**: Very large legacy matrix; family misclassification can break init paths; old OEM variants are easy to miss.
- **Study notes**: Organized in generation blocks (R300/R350/.../R580 + RS lines), making lineage study straightforward.

## FILE: `sources/graphics/mesa/include/pci_ids/r600_pci_ids.h`

- **Purpose**: PCI ID mapping for AMD R600 through Northern Islands/APU-era families used by r600-class driver paths.
- **Important symbols/config**: Same 3-arg structure as r300 file (`id`, per-device token, family bucket like `RV770`, `CAYMAN`, `ARUBA`).
- **Dependencies**: Driver feature logic keyed by family bucket and token naming conventions.
- **Integration role**: Hardware probe/classification for a broad span of DX10/DX11-era Radeon and integrated chipsets.
- **Risks**: Long lists increase duplicate/omission risk; wrong family bucket can enable unsupported ISA/features.
- **Study notes**: Includes both discrete and integrated/APU lines (`RS780`, `SUMO`, `ARUBA`), reflecting mixed product strategy in this era.

## FILE: `sources/graphics/mesa/include/pci_ids/radeonsi_pci_ids.h`

- **Purpose**: PCI IDs for early GCN-era hardware under radeonsi.
- **Important symbols/config**: Simplified `CHIPSET(id, FAMILY)` 2-arg form; families include `TAHITI`, `PITCAIRN`, `VERDE`, `BONAIRE`, `KAVERI`, `HAWAII`, etc.
- **Dependencies**: Strong reliance on `CHIPSET` macro expansion logic elsewhere to infer/attach remaining metadata.
- **Integration role**: Fast mapping from PCI ID to GCN family for radeonsi initialization.
- **Risks**: Less explicit per-entry metadata means correctness is pushed into macro logic; missing IDs are likely for OEM rebadges.
- **Study notes**: This file is more architecture-centric than marketing-string-centric.

## FILE: `sources/graphics/mesa/include/pci_ids/virtio_gpu_pci_ids.h`

- **Purpose**: Minimal PCI ID table for virtio GPU / virgl contexts.
- **Important symbols/config**: Two `CHIPSET(id, VIRTGL, VIRTGL)` entries (`0x0010`, `0x1050`).
- **Dependencies**: Macro definition plus virtio/virgl driver path expecting `VIRTGL` token.
- **Integration role**: Detects virtual GPU devices and routes to virtio graphics backend.
- **Risks**: Tiny allowlist; hypervisor/device-model variations could require more IDs.
- **Study notes**: Dual IDs suggest compatibility across virtio device ID schemes/revisions.

## FILE: `sources/graphics/mesa/include/pci_ids/vmwgfx_pci_ids.h`

- **Purpose**: PCI IDs for VMware SVGA virtual GPUs.
- **Important symbols/config**: `CHIPSET(0x0405, SVGAII, SVGAII)` and `CHIPSET(0x0406, SVGAv3, SVGAv3)`.
- **Dependencies**: vmwgfx driver token handling for SVGA generations.
- **Integration role**: Virtualization probe path selection between older SVGA II and newer SVGA v3 virtual hardware.
- **Risks**: If VMware introduces new IDs, unsupported detection until table update.
- **Study notes**: Clean two-generation split; good reference point for vmwgfx probe evolution.

