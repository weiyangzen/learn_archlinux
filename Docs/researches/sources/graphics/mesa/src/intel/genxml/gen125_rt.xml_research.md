# Research: sources/graphics/mesa/src/intel/genxml/gen125_rt.xml

Source group: `group-021530-8e22d8e058ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/genxml/gen125.xml`

**Purpose**
Defines Intel GFX12.5 packet/structure/register metadata for Mesa’s `genxml` pipeline (render, compute, video, blitter engines). It is the main hardware interface description for this generation.

**Important symbols / configuration**
- Inherits `gen120.xml` but explicitly excludes several commands (`GPGPU_WALKER`, media-object-era commands, etc.), then redefines/new-defines 12.5 behavior.
- Core enums shaping many packets: `L1_CACHE_CONTROL`, `STATE_SURFACE_TYPE`, `PREF_SLM_ALLOCATION_SIZE`, `FRAME_BITRATE_UNITS`.
- Key reusable structs:
  - `INTERFACE_DESCRIPTOR_DATA` (kernel pointer, sampler/binding table linkage, thread group + SLM/barrier config).
  - `COMPUTE_WALKER_BODY` + `POSTSYNC_DATA` (compute dispatch geometry, inline data, post-sync write behavior).
  - `RENDER_SURFACE_STATE` (format/tiling/compression/base-address description used broadly across pipelines).
  - `MEMORYADDRESSATTRIBUTES` (MOCS/compression/tile resource controls for video buffers).
- Large instruction families:
  - Render/3D state: `3DSTATE_*`, including mesh/task shader era packets (`3DSTATE_MESH_*`, `3DSTATE_TASK_*`).
  - Compute: `CFE_STATE`, `COMPUTE_WALKER`, `EXECUTE_INDIRECT_DISPATCH`.
  - Synchronization/control: `PIPE_CONTROL`, `MI_FLUSH_DW`, `MI_MATH`, `STATE_BASE_ADDRESS`, `STATE_COMPUTE_MODE`.
  - Video (AV1/AVP/HCP): `AVP_PIC_STATE`, `AVP_PIPE_BUF_ADDR_STATE`, `AVP_TILE_CODING`, `HCP_FQM_STATE`.
  - Blitter: `XY_BLOCK_COPY_BLT`, `XY_FAST_COLOR_BLT`.
- Register blocks include performance/idle observability (`*_INSTDONE`, mesh/task invocation counters, chicken bits).

**Dependencies**
- Depends on imported base schema `gen120.xml`.
- Uses cross-referenced types/enums within file (e.g., `COMPUTE_WALKER` -> `COMPUTE_WALKER_BODY` -> `INTERFACE_DESCRIPTOR_DATA`/`POSTSYNC_DATA`).

**Integration role**
Acts as the canonical source for codegen/pack-unpack/decoder logic for Gen12.5 command streams in Intel Mesa drivers.

**Risks**
- High coupling and breadth: small enum/bitfield mistakes can break packet emission across multiple engines.
- Mixed legacy/new command coexistence and excluded-import overrides increase drift risk versus gen120.
- Many address/alignment-sensitive fields (`bits="63:12"`, offsets) and `nonzero="true"` constraints are easy to violate.
- Some fields appear alias-like/overlapping (mask/value pairs) and require careful tooling interpretation.

**Study notes**
- Read in layers: shared structs/enums -> synchronization (`PIPE_CONTROL`/MI) -> engine-specific packets (render/compute/video/blitter).
- Track command `length`, `bias`, and `engine` tags first; these are primary for parser/encoder correctness.
- Focus first on reusable structs (`RENDER_SURFACE_STATE`, `INTERFACE_DESCRIPTOR_DATA`) since they fan out into many commands.

---

## `sources/graphics/mesa/src/intel/genxml/gen125_rt.xml`

**Purpose**
Adds Gen12.5 ray-tracing-specific data layouts not present in the general `gen125.xml` packet list.

**Important symbols / configuration**
- `BINDLESS_SHADER_RECORD`: per-shader entry with dispatch mode (`RT_SIMD16`/`RT_SIMD8`) and kernel start pointer.
- `RT_SHADER_TABLE`: table base + stride abstraction.
- `RT_DISPATCH_GLOBALS`: top-level runtime block for RT dispatch (stack sizing, BVH depth cap, launch dimensions, hit/miss/callable tables, resume table).
- SBT handle layouts:
  - `RT_GENERAL_SBT_HANDLE`
  - `RT_PROCEDURAL_SBT_HANDLE` (closest-hit + intersection)
  - `RT_TRIANGLES_SBT_HANDLE` (closest-hit + any-hit)

**Dependencies**
- Self-contained but type-linked internally (`RT_DISPATCH_GLOBALS` references `BINDLESS_SHADER_RECORD` and `RT_SHADER_TABLE`).

**Integration role**
Provides the memory contract for RT shader binding and dispatch globals used by driver/runtime when programming HW RT execution.

**Risks**
- Pointer/stride/offset mistakes are critical (wrong shader record resolution or stack behavior).
- Dispatch mode mismatch (`SIMD8` vs `SIMD16`) can cause execution/perf or correctness issues.
- Launch dimension and stack-size fields likely interact with scheduler/resource limits; invalid values are high risk.

**Study notes**
- Treat `RT_DISPATCH_GLOBALS` as the anchor structure; map all pointers/tables from there.
- Validate field sizes and alignment assumptions before implementing pack/unpack for SBT handles.

---

## `sources/graphics/mesa/src/intel/genxml/gen40.xml`

**Purpose**
Defines much older Intel Gen4 (`BRW`) command/state schema, including fixed-function-era 3D pipeline state and classic BLT/MI commands.

**Important symbols / configuration**
- Foundational enums for fixed-function pipeline semantics: blend factors/functions, compare/stencil ops, primitive topology, vertex component control, texture coordinate mode.
- Major pipeline state structs: `VS_STATE`, `GS_STATE`, `CLIP_STATE`, `SF_STATE`, `WM_STATE`, `COLOR_CALC_STATE`, viewports/scissor/sampler/surface states.
- Render commands show older packet model:
  - `3DSTATE_PIPELINED_POINTERS`, monolithic binding-table pointers, URB fences, classic `3DPRIMITIVE`.
  - Older `PIPE_CONTROL`, `STATE_BASE_ADDRESS`, `STATE_SIP`.
- Includes legacy 2D BLT packet family (`XY_COLOR_BLT`, `XY_SRC_COPY_BLT`, etc.) and MI commands (`MI_FLUSH`, `MI_LOAD_REGISTER_IMM`, `MI_STORE_*`).

**Dependencies**
- Mostly standalone schema with internal references between enums/structs/instructions (e.g., `SF_VIEWPORT` -> `SCISSOR_RECT`).

**Integration role**
Historical hardware definition supporting Gen4 paths in Mesa tooling; useful baseline for cross-generation command evolution and compatibility code.

**Risks**
- Semantic drift versus modern gens: same command names (`PIPE_CONTROL`, `STATE_BASE_ADDRESS`) have different fields/lengths/constraints.
- Legacy fixed-function assumptions (URB partitioning, pipeline pointers) can be misapplied if shared helpers are too generic.
- Mixed address width/encoding conventions compared to newer XMLs can cause subtle portability bugs.

**Study notes**
- Compare this file with Gen12.5 only at conceptual level; do not assume field compatibility by name.
- Good reference for understanding how Mesa’s genxml approach preserves per-generation packet truth rather than abstracting too early.

