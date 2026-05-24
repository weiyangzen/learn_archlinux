# Research: sources/graphics/mesa/src/intel/genxml/gen70.xml

Source group: `group-021532-956db3ffb551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/genxml/gen70.xml`

**Purpose**
- Hardware packet/register schema for Intel Gen7 (`name="IVB"`, `gen="7"`) used by Mesa Intel tooling.
- Defines enums, structs, GPU instructions, and MMIO register layouts as bitfield metadata for command encoding/decoding.

**Important symbols and configuration**
- `import name="gen60.xml"` with many `<exclude>` entries: inherits Gen6 baseline and replaces/extends selected commands/states.
- Core enum: `3D_Prim_Topo_Type` (primitive topology IDs used across 3D and MI commands).
- Reused state structs: `RENDER_SURFACE_STATE`, `SAMPLER_STATE`, `INTERFACE_DESCRIPTOR_DATA`, `VERTEX_BUFFER_STATE`, `3DSTATE_CONSTANT_BODY`, etc.
- Major instruction families:
  - 3D/render pipeline: `3DPRIMITIVE`, `3DSTATE_*`, `PIPE_CONTROL`, `STATE_BASE_ADDRESS`, `PIPELINE_SELECT`.
  - Compute/media: `GPGPU_OBJECT`, `GPGPU_WALKER`, `MEDIA_*`, `MEDIA_VFE_STATE`.
  - Video codec blocks: `MFX_*`, `MFD_*`, `MFC_*` for AVC/MPEG2/VC1/JPEG encode/decode flows.
  - MI commands: `MI_*` synchronization/control primitives.
- Frequent constraints:
  - `length`, `bias`, `engine` control packet formatting and routing.
  - Many cache fields marked `nonzero="true"` (notably MOCS-related).
  - `group count="0"` marks variable-length payload tails.

**Dependencies**
- Depends on the genxml schema/consumer stack in Mesa (XML parser + code generators that emit pack/unpack helpers and field metadata).
- Semantically depends on Intel Gen7 PRM behavior (bit positions, valid enums, packet lengths).
- Tightly coupled with driver batch emitters and debug/trace tooling that interpret these definitions.

**Integration role**
- Serves as the single declarative truth for Gen7 command stream structure across render/video/compute engines.
- Enables consistent packet construction, validation, disassembly, and register introspection without hand-coded bit math everywhere.
- Bridges high-level driver state programming to exact GPU command buffer encoding.

**Risks / maintenance pitfalls**
- Naming inconsistencies/typos in field/value names (for example spelling variants like `Triggle`, `Scoredboard`, `IEEE-745`) can leak into generated identifiers or confuse searches.
- Enum/token oddities (for example names with spaces) may stress downstream codegen/sanitization rules.
- Overlapping field use in shared dwords (context-dependent interpretation) is easy to misuse if call sites do not enforce mode constraints.
- Packet `length`/`bias` mistakes or mismatched inheritance overrides can cause silent GPU misprogramming.

**Study notes**
- Read this file as layered domains: import/overrides -> shared structs -> render instructions -> media/video instructions -> MI commands -> registers.
- For understanding driver behavior, trace one pipeline path end-to-end (for example `STATE_BASE_ADDRESS` + `3DSTATE_*` + `3DPRIMITIVE` + `PIPE_CONTROL`).
- Pay special attention to address fields, MOCS/cacheability bits, and variable-length `group count="0"` payload commands, since they are common bug sources.


