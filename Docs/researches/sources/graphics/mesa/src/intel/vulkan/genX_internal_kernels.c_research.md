# Research: sources/graphics/mesa/src/intel/vulkan/genX_internal_kernels.c

Source group: `group-021566-8f049eabb27e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/vulkan/genX_gfx_state.c`

**Purpose:** Core runtime graphics-state manager for ANV on Intel GPUs. It translates Vulkan dynamic/static pipeline state into GenX command packets, tracks dirty state, repacks command blobs, and emits hardware state with ordering/workaround rules.

**Important symbols/configuration:**
- `SET`, `SET_STAGE`, `GET` macros: central dirty-bit and state-diff mechanism.
- `cmd_buffer_flush_gfx_runtime_state()`: computes runtime state deltas into `anv_gfx_dynamic_state`.
- `cmd_buffer_repack_gfx_state()`: repacks cached command structs/pointers into packed HW packets.
- `cmd_buffer_gfx_state_emission()` + `cmd_buffer_flush_gfx_hw_state()`: final emission path with WA sequencing.
- Large Vulkan→Intel translation tables (`blend`, `compare`, `stencil`, topology, etc.).
- Heavy `GFX_VER`/`INTEL_WA_*` compile-time branching for platform-specific behavior.

**Dependencies:**
- `anv_private.h` core driver structs/state.
- GenXML packers (`genX_pack.h`) and command headers.
- Intel common helpers (`intel_guardband`, `intel_tiled_render`, URB/L3 helpers, MI builder).
- Shader prog-data contracts (`brw_*_prog_data`) for FS/SBE/mesh/tess setup.

**Integration role:** This is the bridge between Vulkan command-buffer dynamic state and low-level 3DSTATE programming. Other subsystems (shader compilation, render-pass/rendering setup, query/workaround code) rely on this file to keep the hardware state coherent and minimally re-emitted.

**Risks:**
- Dirty-bit correctness bugs can cause silent stale state or over-emission.
- WA ordering is fragile; missing required stall/flush can hang or misrender.
- Gen-specific divergence (`GFX_VER` paths) can regress only on certain platforms.
- Blending/FS/primitive-id override interactions are easy regression points.

**Study notes:** Follow the control flow in this order: `genX(cmd_buffer_flush_gfx_runtime_state)` → `cmd_buffer_flush_gfx_runtime_state` (update_* functions) → `cmd_buffer_repack_gfx_state` → `genX(cmd_buffer_flush_gfx_hw_state)` → `cmd_buffer_gfx_state_emission`.

---

## FILE: `sources/graphics/mesa/src/intel/vulkan/genX_gpu_memcpy.c`

**Purpose:** Implements lightweight GPU memcpy via vertex-fetch + streamout instead of compute/blitter, mainly for internal fast copies in command/batch contexts.

**Important symbols/configuration:**
- `gcd_pow2_u64()`: selects maximal power-of-two chunking.
- `emit_common_so_memcpy()`: programs a minimal SO pipeline baseline.
- `emit_so_memcpy()`: sets VB/VE/SO buffers and issues point-list draw copy.
- `genX(emit_so_memcpy_init/fini/end)` lifecycle APIs.
- Workaround hooks around SO programming (`Wa_16011411144`, `Wa_16013994831`, `Wa_14015946265`).

**Dependencies:**
- `anv_private.h`, GenXML packet packers.
- URB/L3 helpers (`intel_get_urb_config`, `intel_l3_config`).
- Shared gfx-state helpers from `genX_gfx_state` (`emit_urb_setup`, URB WA helpers, pipe-control helpers).

**Integration role:** Used as an internal copy primitive that temporarily commandeers 3D pipeline state, then marks relevant gfx states dirty so normal rendering state is re-established safely.

**Risks:**
- Assumes `size % 4 == 0`; chunking/format mismatch would corrupt copies.
- SO state programming is workaround-sensitive; missing stalls can break copies.
- Preemption disable/restore must stay balanced on affected platforms.
- State pollution risk if `fini` dirty propagation is incomplete.

**Study notes:** Compare two init paths (`cmd_buffer != NULL` vs standalone batch) and verify how `emit_so_memcpy_fini()` forces subsequent re-emission of overwritten graphics state.

---

## FILE: `sources/graphics/mesa/src/intel/vulkan/genX_init_state.c`

**Purpose:** Initializes device/queue GPU context state, default registers, pipeline mode setup, L3/CPS/sample pattern state, and engine-class-specific boot batches.

**Important symbols/configuration:**
- Queue init entry points: `init_render_queue_state`, `init_compute_queue_state`, `init_copy_video_queue_state`.
- Device init orchestration: `genX(init_device_state)`, `genX(init_physical_device_state)`.
- Slice/subslice hashing setup: `genX(emit_slice_hashing_state)`.
- Prepacked CPS table setup: `genX(init_cps_device_state)`.
- Sampler encoding: `genX(emit_sampler_state)`, `genX(emit_embedded_sampler)`.
- Task URB WA hook: `genX(apply_task_urb_workaround)`.
- Extensive register programming and `INTEL_WA_*` gating per generation.

**Dependencies:**
- Core ANV device/queue infra (`anv_async_submit`, `kmd_backend->queue_exec_async`).
- Intel helper libs: aux-map, sample positions, pixel hash, L3 config.
- GenXML register/packet definitions and MI builder utilities.

**Integration role:** Establishes a known-good hardware baseline before normal command recording/execution. Also provides reusable state emitters (sampler, sample pattern, L3) used by runtime paths.

**Risks:**
- Wrong init register sequence can cause persistent context-wide corruption/hangs.
- Engine-specific init differences (render/compute/copy/video) can drift.
- Companion RCS init for compute/copy queues is required for some render ops.
- WA toggles (FCV, RHWO, preemption, hashing) are platform-sensitive.

**Study notes:** Read with a “boot pipeline” lens: pipeline select → mandatory baseline 3D/GPGPU commands → queue submit. Then map each WA block to generation and engine class.

---

## FILE: `sources/graphics/mesa/src/intel/vulkan/genX_internal_kernels.c`

**Purpose:** NIR-side dispatcher that maps internal kernel enum IDs to generated `libanv_*` shader helpers and wires parameter loading/indexing for compute or fragment execution modes.

**Important symbols/configuration:**
- `_load_param()` / `load_param` macro: loads structured parameters via push data or shader indirect data (gen-dependent).
- `load_fragment_index()` and `load_compute_index()` index generators.
- `genX(call_internal_shader)`: main switch over `anv_internal_kernel_name` invoking:
  - draw generation
  - query copy
  - memcpy
  - DGC preprocess/postprocess/dump
  - RT DGC paths on newer gens

**Dependencies:**
- NIR builder/serialization.
- Generated shader binding headers per `GFX_VERx10`.
- Internal parameter struct layouts from ANV headers.

**Integration role:** Glue layer between runtime command setup and compiled internal shader library entry points, ensuring ABI-consistent argument ordering and size reporting.

**Risks:**
- `offsetof`/struct layout drift breaks ABI silently.
- Wrong index source (fragment vs compute) changes write addressing semantics.
- Gen-conditional load path differences can regress indirect-data users.

**Study notes:** Treat this as ABI contract code; validate each kernel case against its corresponding parameter struct and generated `libanv_*` signature.

---

## FILE: `sources/graphics/mesa/src/intel/vulkan/genX_mi_builder.h`

**Purpose:** GenX-specific wrapper/config for MI builder integration in ANV, including reserved MI ALU/GPR register assignments used by higher-level command logic.

**Important symbols/configuration:**
- `MI_BUILDER_NUM_ALLOC_GPRS 12` with explicit reserved GPR usage notes.
- `MI_BUILDER_CAN_WRITE_BATCH`, `MI_BUILDER_DEFAULT_WRITE_CHECK`.
- Adapter macros hooking MI builder to ANV batch/address primitives.
- Reserved register defines:
  - `ANV_PREDICATE_RESULT_REG`
  - `ANV_PERF_QUERY_OFFSET_REG`
  - `ANV_BINDLESS_SURFACE_BASE_ADDR_REG`
  - `ANV_BTP_ADDR_REG`

**Dependencies:**
- `common/mi_builder.h` template-style include contract.
- ANV batch/address types and write-fence status wiring.

**Integration role:** Centralizes MI builder policy and register namespace so all MI-building call sites share consistent assumptions and avoid register collisions.

**Risks:**
- Register reservation conflicts can create hard-to-debug predication/perf query bugs.
- Changing macro defaults (write checks, alloc GPR count) affects many command builders.
- Hidden coupling with init/runtime code that seeds reserved registers.

**Study notes:** Cross-reference reserved registers with call sites in state init/emission code to understand implicit contracts (predication, bindless SBA/BTP caching).

