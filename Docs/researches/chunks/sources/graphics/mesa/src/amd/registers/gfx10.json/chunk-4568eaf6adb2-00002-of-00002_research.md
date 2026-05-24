## CHUNK Notes: [gfx10.json](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/registers/gfx10.json) (`chunk-4568eaf6adb2-00002-of-00002`)

- **Purpose (from this chunk)**: Defines a large portion of GFX10 register metadata:
  - MMIO register entries (`name`, `map.at`, optional `type_ref`) for later-address blocks (notably RLC/SPM/perf areas).
  - `register_types` bitfield schemas (`fields` with bit ranges and optional `enum_ref`) for many graphics/compute pipeline blocks.

- **Important symbols/configuration**
  - **Address map entries**: examples include `RLC_SPM_ACCUM_*`, `RLC_PERFMON_*`, `RMI_PERFCOUNTER*`, `GC_ATC_L2_*`, `GCMC_VM_L2_*`, `PA_PH_*`, `GL1A_*`, `CHA_*`, `GUS_*`.
  - **Core schema pattern**:
    - Register instance: `chips: ["gfx10"]`, `map: {"at": <offset>, "to": "mm"}`, `name`, optional `type_ref`.
    - Type definition: `register_types.<TYPE>.fields[]` with `bits` and optional `enum_ref`.
  - **Major functional families in this chunk**:
    - Color/depth/raster: `CB_*`, `DB_*`, `PA_*`, `SX_*`.
    - Command processor and coherency/DMA: `CP_*`.
    - Shader/program resources: `COMPUTE_*`, `SPI_SHADER_*`, `SQ_*`.
    - Geometry/tessellation/streamout: `GE_*`, `VGT_*`.
    - Performance/telemetry: widespread `*_PERFCOUNTER*`, `RLC_SPM_*`, thread-trace (`SQ_THREAD_TRACE_*`).

- **Dependencies**
  - Heavy dependency on enum definitions via `enum_ref` (e.g., `BlendOp`, `CompareFrag`, `VGT_*`, `EXCP_EN`, etc.), which must exist elsewhere in the same JSON or companion register metadata.
  - Tooling that consumes this JSON must understand:
    - Bit-range packing/unpacking.
    - Shared/reused type definitions via `type_ref`.
    - Chip filtering (`gfx10`).

- **Integration role**
  - Acts as declarative hardware-register source-of-truth for AMD GFX10 in Mesa’s register stack.
  - Enables generated/centralized register access logic, perf counter programming, pipeline state programming, and debug/perf tooling without hardcoding bit layouts in many places.

- **Risks / caveats**
  - **Partial-view limitation**: this is chunk 2/2, so context like full enum/type coverage is not visible here.
  - **Name sensitivity**: apparent misspellings (`SEMAPOHRE`, `ACITVE`, `VOLATLE`) may be intentional legacy identifiers; “fixing” names can break consumers.
  - **Reserved bits** are frequent; accidental writes or wrong masks can cause undefined hardware behavior.
  - Reused `type_ref` across many registers increases blast radius if a type definition is edited incorrectly.

- **Study notes**
  - Start by following one subsystem end-to-end (e.g., `RLC_SPM_*` control/status + counter types) to understand control flow.
  - Then map pipeline stages by prefix (`PA_`, `SPI_`, `SQ_`, `VGT_`) to see how shader/raster/tessellation state is encoded.
  - For any modification, verify both the register instance (`type_ref`) and the target `register_types` bit layout before changing fields.
