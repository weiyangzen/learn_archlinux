# Research: sources/graphics/mesa/src/freedreno/registers/adreno/a4xx.xml

Source group: `group-020942-d50b26cbf442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/registers/adreno/a4xx.xml`

**Purpose**
- Register database for Adreno A4xx GPUs in Freedreno/Mesa.
- Defines hardware-facing enums, bitfields, register blocks, and structured arrays for graphics/compute pipeline programming, perf counters, and memory-interface control.
- Serves as machine-readable source-of-truth for generated register access/packing/decoding metadata.

**Important symbols and configuration**
- Global structure:
  - `<database>` using Freedreno schema (`rules-fd.xsd`).
  - Imports shared definitions from `adreno_common.xml` and `adreno_pm4.xml`.
- Core format enums:
  - `a4xx_color_fmt`, `a4xx_tex_fmt`, `a4xx_vtx_fmt`, `a4xx_depth_format`, `a4xx_tile_mode`.
  - Sampler/texture constants in separate domains: `A4XX_TEX_SAMP`, `A4XX_TEX_CONST`.
- Major register domains:
  - `A4XX`: main GPU block map (RB/RBBM/CP/SP/VPC/VSC/VFD/TPL1/GRAS/UCHE/HLSQ/PC/VBIF).
  - `A4XX_TEX_SAMP`, `A4XX_TEX_CONST`: texture sampler/descriptor dwords.
  - `A4XX_SSBO_0`, `A4XX_SSBO_1`: SSBO layout/control dwords.
- Perf counter selector enums per block:
  - `a4xx_*_perfcounter_select` for CP, RB, RBBM, SP, TP, UCHE, VBIF, VFD, VPC, VSC, GRAS(TSE/RAS), etc.
  - Matched by many `*_PERFCTR_*_SEL_*` registers plus low/high counter registers.
- High-impact programmable blocks:
  - Render target/depth/stencil setup (`RB_MRT`, `RB_DEPTH_*`, `RB_STENCIL_*`, `RB_COPY_*`).
  - Shader stage control/object ranges (`SP_*_CTRL`, `SP_*_OBJ_*`, `HLSQ_*_CONTROL_*`).
  - Vertex fetch/decode (`VFD_FETCH`, `VFD_DECODE`).
  - Binning/tile config (`RB_MODE_CONTROL`, `VSC_*`, `PC_BINNING_COMMAND`).

**Dependencies**
- Heavily depends on shared/adjacent generation-time types:
  - `a3xx_*` and `adreno_*` types are referenced throughout (e.g., compare funcs, blend ops, regid encoding, color swap, draw modes).
- Schema and tooling dependency:
  - Requires Freedreno XML schema/tooling to validate and generate consumable register definitions.
- Runtime dependency (indirect):
  - Driver command submission and state emit paths rely on exact numeric encodings from this file.

**Integration role in the codebase**
- Bridges reverse-engineered/TRM register knowledge into structured metadata consumed by Freedreno.
- Central to:
  - State packet encoding correctness.
  - Register dump decoding/debug tooling.
  - Perf instrumentation setup (counter select + readback register layout).
- Encapsulates A4xx-specific divergence from A3xx while reusing common semantic types.

**Risks / caveats called out in-file**
- Multiple explicit uncertainty markers:
  - “guess”, “guestimate”, “not sure”, “educated guesses”, “probably missing bits”.
- Perf counter reliability caveat:
  - Notes state some A4xx counter IDs came from `AMD_performance_monitor` and may disagree with TRM.
- Unknown/placeholder registers:
  - Many `UNKNOWN_*` entries with observed constant values; behavior not fully modeled.
- Sparse/reserved enum ranges:
  - Gaps in format encodings imply invalid/reserved values; accidental use could misprogram hardware.
- Unit/shift pitfalls:
  - Many fields use `shr`, fixed/ufixed radices, and “pitch in bytes” semantics; easy source of off-by-scale bugs.

**Study notes**
- Read by subsystem, not linearly: RB/RBBM/CP/SP/HLSQ/VFD/VSC/PC first, then texture/SSBO domains.
- Track recurring patterns:
  - `*_SEL_*` selector registers + `RBBM_PERFCTR_*_LO/HI` counters.
  - Base/stride/pitch/format tuples for color/depth/texture/SSBO objects.
- Pay attention to comments documenting empirical behavior (blob traces), especially around GMEM/binning and interpolation controls.
- Cross-reference imported common enums before changing any A4xx field typed as `a3xx_*` or `adreno_*`.

