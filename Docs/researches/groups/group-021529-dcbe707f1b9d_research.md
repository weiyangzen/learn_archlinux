## FILE: `sources/graphics/mesa/src/intel/genxml/gen120.xml`

### Purpose
Tiger Lake (`gen=12`) GPU command/packet schema for Mesa’s Intel stack.  
It defines binary layouts for command **instructions**, state **structs**, and MMIO **registers** across render/video/blitter engines.

### Important symbols and configuration
- Root config: `<genxml name="TGL" gen="12">`.
- Inheritance: imports `gen110.xml`, with explicit exclusions (`3DSTATE_CPS`, `L3CNTLREG`, `PERFCNT*`, `SAMPLER_MODE`, `TCCNTLREG`, `VD_PIPELINE_FLUSH`) and then redefines/adds TGL-specific variants.
- Core render structs:
  - `RENDER_SURFACE_STATE`, `SAMPLER_STATE`, `INTERFACE_DESCRIPTOR_DATA`, `VERTEX_BUFFER_STATE`, `CPS_STATE`, `3DSTATE_SO_BUFFER_INDEX_BODY`.
- Core render instructions:
  - `3DPRIMITIVE`, many `3DSTATE_*`, and `PIPE_CONTROL` (critical sync/flush primitive).
- Video instruction families:
  - `AVP_*` (AV1 pipeline state/addressing/tile coding),
  - `HCP_*` (HEVC/VP9 decode/encode state),
  - `VDENC_*` (video encode pipeline controls and buffers),
  - `VD_CONTROL_STATE`, `VD_PIPELINE_FLUSH`.
- Other engines:
  - MI commands (`MI_STORE_DATA_IMM`, `MI_FORCE_WAKEUP`, etc.),
  - blitter commands (`XY_BLOCK_COPY_BLT`, `XY_FAST_COLOR_BLT`).
- Register blocks include aux table base/invalidate, TRT/TLB controls, and `*_INSTDONE` debug/status registers.
- Repeated constraints:
  - many fields tagged `nonzero="true"` (notably `MOCS`),
  - many address fields encode alignment by omitting low bits (`bits="..:2"`, `..:5`, `..:6`, etc.).

### Dependencies
- Direct dependency on `gen110.xml` and shared enum/type definitions referenced by name (for example `3D_Prim_Topo_Type`, `MEMORYADDRESSATTRIBUTES`, compare/stencil enums, texture coordinate enums).
- Upstream consumer dependency: Mesa Intel genxml tooling/codegen and command emit paths that pack/unpack these definitions.

### Integration role
This file is effectively the hardware ABI map for Gen12 in Mesa:
- Driver command emitters use it to build valid command buffers.
- Validation/debug tooling uses it to decode packets/registers.
- It centralizes per-engine packet definitions so render/video/blitter paths stay consistent with hardware bit layouts.

### Risks and gotchas
- Bitfield aliasing/overloading in large structs (especially `RENDER_SURFACE_STATE`) is easy to misuse.
- Variable/grouped payload commands (for example grouped arrays and `count="0"` dynamic sections) require exact length/count handling.
- Wrong `length`/`bias` or engine mismatch can produce GPU hangs or invalid command stream behavior.
- Mis-set sync flags in `PIPE_CONTROL`/`VD_PIPELINE_FLUSH` can cause subtle ordering/cache-coherency bugs.
- `MOCS` nonzero requirements and address alignment semantics are common correctness pitfalls.

### Study notes
- Read by engine first (render → video → blitter → MI/registers), then by command sequence.
- Start from synchronization primitives (`PIPE_CONTROL`, `VD_CONTROL_STATE`, flush commands), then state packets, then draw/dispatch packets.
- Compare with imported `gen110.xml` exclusions/redefinitions to isolate true Gen12 deltas quickly.
