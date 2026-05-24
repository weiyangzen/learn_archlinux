## `sources/graphics/mesa/src/amd/registers/gfx8.json` (chunk `51be244ee568-00002-of-00002`)

### Purpose
This chunk is the back half of a GFX8 register-schema database: JSON entries define register field layouts (`bits`, `name`, optional `enum_ref`) for AMD GPU blocks. It is metadata, not executable logic.

### Important symbols / configuration patterns
- Core schema pattern: each register has `fields` with bit ranges and semantic names.
- Heavy use of `enum_ref` for symbolic decoding (e.g., `VGT_DI_PRIM_TYPE`, `SPI_SHADER_EX_FORMAT`, `EXCP_EN`, `SQ_TEX_*`).
- Major register families in this chunk:
  - `GDS_*`, `GRBM_*`: global data share and graphics-bus/status/perf controls.
  - `PA_*`, `SPI_*`, `SQ_*`, `VGT_*`: front-end/raster/shader/tessellation/pipeline control.
  - `*_PERFCOUNTER*`, `*_THREAD_TRACE*`: profiling, perf-monitoring, trace capture.
  - `SPI_SHADER_PGM_RSRC*_*`: per-stage shader resource programming (VS/PS/GS/HS/LS variants).
  - `SQ_IMG_RSRC_WORD*`, `SQ_IMG_SAMP_WORD*`, `SQ_BUF_RSRC_WORD*`: texture/sampler/buffer descriptor bitfields.

### Dependencies
- Depends on enum definitions elsewhere in the same JSON (or companion register spec files) for every `enum_ref`.
- Consumed by Mesa AMD register tooling/drivers that pack/unpack MMIO values and generate decode helpers.
- Implicitly tied to GFX8 hardware docs; correctness depends on exact silicon bit assignments.

### Integration role
- Serves as a canonical declarative source for low-level register interpretation/programming in the AMD Mesa stack.
- Bridges hardware-facing code and human-readable semantics (debugging, command emission, perf tooling).
- Enables stage-specific setup (shader resource limits, interpolation controls, VGT topology/tess modes).

### Risks
- `UNUSED`/`RESERVED`/`OBSOLETE` fields can be accidentally written if callers don’t mask carefully.
- Similar register names with stage-specific differences (`RSRC1/2/3` variants) are easy to misapply.
- Enum drift risk: if `enum_ref` tables change or mismatch, decoders silently produce wrong meanings.
- Partial-view risk: this chunk lacks register addresses and earlier context, so field meaning validation is incomplete here.

### Study notes
- Treat this as a schema artifact: verify consumers (pack/unpack code) rather than reading it as runtime behavior.
- Focus review on high-impact groups:
  - `SPI_SHADER_PGM_RSRC*` and `SQ_*_RSRC_WORD*` for shader/resource correctness.
  - `VGT_*` for primitive/tessellation pipeline behavior.
  - `*_PERFCOUNTER*`/`THREAD_TRACE*` for diagnostics tooling correctness.
- When researching bugs, cross-check exact bit ranges here against hardware programming guides and generated headers.
