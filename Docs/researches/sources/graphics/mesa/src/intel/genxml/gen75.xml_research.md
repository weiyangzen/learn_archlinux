# Research: sources/graphics/mesa/src/intel/genxml/gen75.xml

Source group: `group-021533-df1ee6073a17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/genxml/gen75.xml`

**Purpose**
Defines Haswell (`gen="7.5"`) GPU command/state/register XML for Mesa’s Intel `genxml` pipeline: packet layouts, bitfields, enums, defaults, and engine-specific command encodings (render/video/MI).

**Important symbols / configuration**
- `import name="gen70.xml"`: this file is an override/extension layer on top of Gen7 base definitions.
- New/central enum: `Shader Channel Select` (`SCS_*`) used by `RENDER_SURFACE_STATE` swizzle controls.
- Key state structs:
  - `INTERFACE_DESCRIPTOR_DATA` (kernel pointer, samplers, binding table, thread group, SLM/barrier).
  - `RENDER_SURFACE_STATE` (format/type/tiling/MSAA/MOCS/aux/MCS/swizzle/clear bits).
  - `SAMPLER_STATE` and `SAMPLER_BORDER_COLOR_STATE`.
  - `MEMORY_OBJECT_CONTROL_STATE` (L3/LLC/eLLC cacheability policy).
- Key render instructions:
  - Pipeline stage state: `3DSTATE_VS/HS/DS/GS/PS`, `3DSTATE_SBE/SF/WM`.
  - Resource/config: `STATE_BASE_ADDRESS`, `3DSTATE_BINDING_TABLE_*`, `*_GATHER_CONSTANT_*`, `*_PUSH_CONSTANT_ALLOC_*`, `3DSTATE_URB_*`.
  - Draw/IA: `3DPRIMITIVE`, `3DSTATE_INDEX_BUFFER`, `3DSTATE_VF`, multisample commands.
- Key compute/media instructions:
  - Compute: `GPGPU_OBJECT`, `GPGPU_WALKER`, `GPGPU_CSR_BASE_ADDRESS`.
  - Media/VFE: `MEDIA_VFE_STATE`, `MEDIA_OBJECT*`, `MEDIA_STATE_FLUSH`.
  - Video codec blocks: `MFX_*`, `MFD_*`, `MFC_*` (AVC/VC1/MPEG2/JPEG paths, buffers, DPB/directmode/image state).
- MI command coverage includes control/launch/sync/memory ops (`MI_BATCH_BUFFER_START`, `MI_STORE_REGISTER_MEM`, `MI_MATH`, `MI_SET_CONTEXT`, etc.).
- Register maps include engine done/fault/perf/cache knobs (`INSTDONE_*`, `VCS/VECS_*`, `L3*`, `PERFCNT*`, fault regs).

**Dependencies**
- Inherits many shared enums/types/commands from `gen70.xml` (e.g. `Texture Coordinate Mode`, `3D_Prim_Topo_Type`, `SF_OUTPUT_ATTRIBUTE_DETAIL`).
- Depends on Mesa `genxml` codegen/pack tooling that interprets `type`, `bits`, `length`, `group`, `default`, `nonzero`, `mbo/mbz`.

**Integration role**
- Acts as the hardware contract for Haswell command emission and register programming.
- Feeds generated pack/unpack helpers and validation paths used by Intel driver code when building batch buffers for render/compute/video engines.

**Risks / sharp edges**
- Mode-dependent unions in shared dwords (notably `RENDER_SURFACE_STATE` dword 6) can be misprogrammed if the wrong interpretation is used.
- Many fields require alignment via truncated address bits (`31:12`, `31:6`, etc.); incorrect alignment silently corrupts commands.
- `MOCS` fields marked `nonzero="true"` can trigger invalid cache policy behavior if zeroed.
- Variable-length payloads (`group count="0"`) require command-length consistency; bad `DWord Length` causes parser/hardware desync.
- Similar per-stage commands with small opcode differences are easy to mix up (`*_VS/HS/DS/GS/PS` families).
- Engine-specific opcodes (`engine="render"` vs `engine="video"` vs generic MI) must match ring/context routing.

**Study notes**
- Read this as: base Gen7 + Haswell deltas; cross-check unresolved types in `gen70.xml`.
- For render bring-up, trace this order: `STATE_BASE_ADDRESS` → stage states (`VS..PS`) → URB/push constants/binding tables → draw (`3DPRIMITIVE`).
- For compute/media, focus on `INTERFACE_DESCRIPTOR_DATA` + `MEDIA_VFE_STATE` + walker/object commands.
- For debugging hangs/faults, correlate packet programming with `*_INSTDONE`, fault registers, and MOCS/base-address settings.

