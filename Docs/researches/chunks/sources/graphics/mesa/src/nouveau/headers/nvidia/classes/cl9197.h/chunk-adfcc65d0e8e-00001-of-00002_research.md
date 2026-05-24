## CHUNK: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9197.h` (0–262144 bytes)

**Purpose**
- Auto-generated hardware class header for NVIDIA `FERMI_B` (`0x9197`), defining method addresses, bitfields, and enum values used to program a 3D/graphics engine class.
- Acts as a register/method contract layer: driver code uses these macros to pack pushbuffer commands correctly.

**Important symbols/configuration**
- Class identity and object setup: `FERMI_B`, `NV9197_SET_OBJECT_*`.
- Sync/notification/control primitives: `SET_NOTIFY_*`, `NOTIFY`, `WAIT_FOR_IDLE`, `NO_OPERATION`, semaphore/release and render-enable conditionals.
- Large state programming surface, including:
  - Raster/depth/stencil/blend/AA (`SET_DEPTH_*`, `SET_STENCIL_*`, `SET_BLEND_*`, `SET_ANTI_ALIAS*`).
  - Render target and ZT/ZCULL setup (`SET_COLOR_TARGET_*`, `SET_ZT_*`, `SET_ZCULL_*`).
  - Viewport/scissor/window clip state (`SET_VIEWPORT_*`, `SET_SCISSOR_*`, `SET_WINDOW_*`).
  - Vertex/attribute stream setup and draw commands (`SET_VERTEX_ATTRIBUTE_*`, `DRAW_*`, `BEGIN/END`, inline index/vertex paths).
  - Cache and memory policy controls (`INVALIDATE_*_CACHE*`, `SET_L2_CACHE_CONTROL_*`).
- Mixed API semantic enums are present side-by-side (`*_OGL_*` and `*_D3D_*`), showing hardware accepts multiple frontend conventions.
- Contains reserved/opaque fields (`RESERVED_*`, `X_X_X_*`) and version checks (`CHECK_FERMI_CLASS_VERSION`, `CHECK_SPH_VERSION`, `CHECK_AAM_VERSION`).
- Chunk ends mid-definition at `NV9197_SET_VAB_MEMORY_AREA_C...`; file is incomplete in this view.

**Dependencies**
- Direct include: `nvtypes.h`.
- Implicit dependency on command submission helpers that understand `name : bit-range` macro convention and pack method words accordingly.

**Integration role**
- Low-level ABI header consumed by Nouveau/Mesa GPU-state emit paths.
- Enables consistent symbolic programming of method offsets instead of hard-coded literals, reducing drift between driver code and class spec.

**Risks**
- Auto-generated (`DO NOT EDIT`): local manual edits are brittle and likely overwritten.
- Extremely large macro surface increases misuse risk (wrong enum family, wrong bitfield, wrong per-index stride).
- `X_X_X_*` and `RESERVED_*` fields suggest undocumented/unstable behavior; accidental use can cause undefined hardware behavior.
- Partial chunk limits certainty about late-file definitions and any trailing aliases/fixes.

**Study notes**
- Treat this as a decode map, not logic.
- For behavior questions, pair each macro group with the actual state-emission call sites that write these methods.
- Pay special attention to duplicated concepts with subtle variants (`..._NO_WFI`, interlocked vs non-interlocked cache policies, OGL vs D3D enums).
