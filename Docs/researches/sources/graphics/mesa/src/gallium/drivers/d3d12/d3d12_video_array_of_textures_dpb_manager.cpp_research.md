# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_array_of_textures_dpb_manager.cpp

Source group: `group-021017-29f88e8bf312`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_resource_state.cpp`
- **Purpose:** Implements D3D12 resource-state tracking and barrier emission for Gallium resources, including per-subresource tracking, promotion/decay handling, and submission-time global-state reconciliation.
- **Important symbols/config:**
  - `UNKNOWN_RESOURCE_STATE` sentinel for deferred/accumulated transitions.
  - `d3d12_resource_state` vs `d3d12_desired_resource_state` (actual batch-end state vs queued desired state).
  - `resource_state_if_promoted`, `transition_required`, `append_barrier`, `apply_resource_state`.
  - Context tables: `ctx->bo_state_table`, `local_state_bos`, `pending_barriers_bos`, `local_pending_barriers_bos`.
- **Dependencies:** `d3d12_context`, `d3d12_resource`, `d3d12_screen`, Mesa hash/set/dynarray utilities, D3D12 command list APIs.
- **Integration role:** Central synchronization layer between higher-level draw/dispatch transitions and actual D3D12 `ResourceBarrier` calls; also handles pre-execution fixup command lists when global state and recorded batch expectations diverge.
- **Risks:**
  - Subtle correctness hazards around promotion/decay assumptions (`execution_id`, `may_decay`, `is_promoted`).
  - Mixed read+write state normalization path in `append_barrier` relies on heuristics + assertions.
  - Local-context and global-context resolve paths differ; easy to regress if context-ID logic changes.
- **Study notes:** Trace lifecycle: `transition_*` (accumulate) -> `d3d12_apply_resource_states` (emit) -> `d3d12_context_state_resolve_submission` (global fixup). This file is critical for race/visibility bugs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_resource_state.h`
- **Purpose:** Declares resource-state data model and public APIs for state-table setup/teardown and submission resolve.
- **Important symbols/config:**
  - `RESOURCE_STATE_ALL_WRITE_BITS` and `d3d12_is_write_state`.
  - `d3d12_resource_supports_simultaneous_access`.
  - `d3d12_subresource_state`, `d3d12_resource_state`, `d3d12_desired_resource_state`, `d3d12_context_state_table_entry`.
- **Dependencies:** `d3d12_common.h`, Mesa hash table types, forward declarations of context/batch.
- **Integration role:** Shared contract for state tracking used by context and resource transition code.
- **Risks:** `d3d12_is_write_state` relies on the write-bit mask staying complete with future D3D12 state additions.
- **Study notes:** Keep this header in sync with transition logic in `.cpp`; field semantics (`is_promoted`, `may_decay`) are behavior-critical.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_root_signature.cpp`
- **Purpose:** Builds and caches D3D12 root signatures from active shader binding metadata (graphics or compute).
- **Important symbols/config:**
  - `d3d12_root_signature_key`-driven cache keying.
  - Helpers: `init_range`, `init_range_root_param`, `init_constant_root_param`, `get_shader_visibility`.
  - `create_root_signature` serializes v1.1 root signature and creates `ID3D12RootSignature`.
  - WARP workaround: duplicate SSBO UAV ranges in register space 2 for dynamic indexing.
- **Dependencies:** `d3d12_context`, `d3d12_compiler`, `d3d12_screen`, Mesa hash table, D3D12 serializer entry points (`ctx->dev_config` or function pointer).
- **Integration role:** Pipeline-state setup path consumes this cache to avoid repeated root signature creation; strongly coupled to shader compiler binding layout.
- **Risks:**
  - Key completeness is essential; missing any binding-affecting field causes wrong root signature reuse.
  - Descriptor range flags differ by platform (`_GAMING_XBOX`); portability sensitivity.
- **Study notes:** Verify `fill_key` whenever new shader resource classes or binding spaces are introduced.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_root_signature.h`
- **Purpose:** Declares root-signature cache interface and cache key structure.
- **Important symbols/config:** `d3d12_root_signature_key` fields per stage (`CBV`, `SRV`, `state_vars`, `SSBO`, `images`, stream-output flag, compute flag).
- **Dependencies:** `d3d12_context.h`, D3D12 types.
- **Integration role:** ABI between shader/pipeline state and root-signature cache implementation.
- **Risks:** Struct layout/contents define hash/equality domain; changes require careful backward cache behavior in-process.
- **Study notes:** This key mirrors compiler-visible resource layout; treat as part of binding contract.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_screen.cpp`
- **Purpose:** Core screen/device bring-up, capability probing, format support checks, queue/fence setup, descriptor null-object setup, and teardown.
- **Important symbols/config:**
  - Debug flags (`D3D12_DEBUG` env parsing) and debug layer/GPU validation hooks.
  - `d3d12_init_screen_base` + `d3d12_init_screen` split (common wiring vs device/capability init).
  - Capability initializers: `d3d12_init_shader_caps`, `d3d12_init_compute_caps`, `d3d12_init_screen_caps`.
  - `d3d12_is_format_supported` is a major policy gate.
  - Null descriptors (`null_srvs`, `null_uavs`, `null_rtv`) and buffer manager hierarchy.
- **Dependencies:** broad driver surface: context/resource/residency/fence/video/compiler, winsys, DXGI/D3D12 interfaces, Mesa util subsystems.
- **Integration role:** Top-level hardware/driver abstraction exported as `pipe_screen`; almost every subsystem depends on fields initialized here.
- **Risks:**
  - Feature-support query failures are hard-fail paths; version/platform drift can break init.
  - Format-support logic has many corner-case branches (MSAA, depth-stencil SRV format, bind combinations).
  - Interop paths (shared handles, fence exports) are platform-sensitive.
- **Study notes:** For debugging bring-up failures, follow `d3d12_init_screen_base` -> DLL load/factory creation -> device creation -> feature checks -> queue/fence -> managers/pools.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_screen.h`
- **Purpose:** Defines `d3d12_screen` state container and related screen specializations (`dxgi`, `dxcore`).
- **Important symbols/config:**
  - `d3d12_screen` fields for COM device objects, synchronization, residency stats, descriptor pools, capability structs (`opts*`), IDs/UUIDs, and memory sizes.
  - `resource_dimension` enum used for null descriptor tables.
  - Inline casts `d3d12_screen`, `d3d12_dxgi_screen`, `d3d12_dxcore_screen`.
- **Dependencies:** Gallium `pipe_screen`, descriptor pool, list/set/slab, NIR/dxil under graphics builds.
- **Integration role:** Shared cross-module state backbone.
- **Risks:** High coupling; lifecycle ordering bugs (init/deinit) can leak COM objects or race with context teardown.
- **Study notes:** Useful map for understanding which subsystem owns each global object (queue, fence, pools, residency, capability cache).

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_surface.cpp`
- **Purpose:** Creates/destroys RTV/DSV-backed `pipe_surface` wrappers and handles special conversion paths for logic-op rendering.
- **Important symbols/config:**
  - Dimension mapping helpers: `view_dsv_dimension`, `view_rtv_dimension`.
  - Descriptor initialization: `initialize_dsv`, `initialize_rtv`.
  - Logic-op conversion flow: `d3d12_surface_update_pre_draw`, `d3d12_surface_update_post_draw`, `d3d12_surface_get_handle`.
- **Dependencies:** `d3d12_resource`, `d3d12_format`, `d3d12_screen` descriptor pools + device methods, util format helpers.
- **Integration role:** Framebuffer attachment and render-target binding path.
- **Risks:**
  - Descriptor pool allocation under mutex is correct but can be contention point.
  - Format/view mismatch or plane-slice mistakes can cause rendering corruption.
  - Logic-op temporary blit path adds hidden copy cost and correctness dependence on blit support.
- **Study notes:** When debugging RT/DS view issues, inspect dimension selection + layer/level handling first.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_surface.h`
- **Purpose:** Declares `d3d12_surface` wrapper and surface conversion/handle APIs.
- **Important symbols/config:** `d3d12_surface` struct with normal descriptor and optional uint-RTV descriptor; conversion-mode enum.
- **Dependencies:** Gallium `pipe_surface`, D3D12 descriptor handle types.
- **Integration role:** Public interface consumed by context/framebuffer code for attaching render/depth surfaces.
- **Risks:** Reference management relies on `d3d12_surface_reference` + `pipe_reference_described`; misuse can leak descriptors.
- **Study notes:** Conversion-mode enum documents logic-op workaround behavior at call sites.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_tcs_variant.cpp`
- **Purpose:** Generates and caches passthrough tess-control-shader variants dynamically from varying metadata.
- **Important symbols/config:**
  - Cache helpers: `hash_tcs_variant_key`, `equals_tcs_variant_key`, cache init/destroy.
  - Shader generation: `create_tess_ctrl_shader_variant` builds NIR, copies per-vertex varyings, writes default tess levels from state vars.
  - `d3d12_get_tcs_variant` lookup/insert path.
- **Dependencies:** NIR builder/lowering passes, `d3d12_compiler`, screen NIR options, shader creation APIs.
- **Integration role:** Fallback/auto-generated TCS for tessellation pipelines needing pass-through behavior.
- **Risks:**
  - Equality/hash asymmetry risk: hash includes varying slot payload pointer contents; equality currently raw `memcmp` on key.
  - Generated control flow loops per output vertex may inflate shader complexity for large `vertices_out`.
- **Study notes:** Variant correctness depends on `varyings` metadata shape and stable key lifetime used as hash key storage.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_util.h`
- **Purpose:** Local CD3DX12-style utility header for subresource math and lightweight D3D12 helper wrappers.
- **Important symbols/config:**
  - `D3D12DecomposeSubresource`, `D3D12CalcSubresource`.
  - `CD3DX12_RESOURCE_BARRIER`, `CD3DX12_RESOURCE_DESC`, `CD3DX12_HEAP_PROPERTIES`.
  - Equality operators for `D3D12_RESOURCE_DESC` and `D3D12_HEAP_PROPERTIES`.
- **Dependencies:** D3D12 core types.
- **Integration role:** Common convenience layer reducing boilerplate across resource and video code.
- **Risks:** Divergence from upstream CD3DX12 semantics can introduce subtle inconsistencies if callers assume canonical behavior.
- **Study notes:** Frequently used in video/resource allocation code; good first stop when tracing descriptor/allocation construction.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_array_of_textures_dpb_manager.cpp`
- **Purpose:** Implements DPB (decoded picture buffer) manager backed by a growable vector of individual `ID3D12Resource` textures (AoT model).
- **Important symbols/config:**
  - Pool tracking via `m_ResourcesPool` with `isFree` flags.
  - DPB CRUD: `insert/assign/get/remove_reference_frame`, `clear_decode_picture_buffer`.
  - Allocation path: `get_new_tracked_picture_allocation` with dynamic pool expansion.
  - `get_current_reference_frames` optionally nulls subresource array when all zeros.
- **Dependencies:** D3D12 device resource creation, helper types from `d3d12_video_types` and util wrappers.
- **Integration role:** Video encode/decode reference-frame storage strategy alternative to texture-array DPB.
- **Risks:**
  - Linear scans for track/untrack can become costly at large DPB sizes.
  - Pool expansion is unbounded except `UINT32_MAX` assertion.
  - Assumes external users may inject non-pooled resources; untrack behavior tolerates but complicates invariants.
- **Study notes:** Compare with texture-array DPB path to understand capability-driven selection and memory/perf tradeoffs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_array_of_textures_dpb_manager.h`
- **Purpose:** Declares AoT DPB manager class implementing `d3d12_video_dpb_storage_manager_interface`.
- **Important symbols/config:** Constructor controls (`dpbInitialSize`, format/resolution, alloc flags, node mask, `setNullSubresourcesOnAllZero`, `allocatePool`), pool/DPB internal vectors.
- **Dependencies:** Video DPB interface/types, D3D12 COM types (`ComPtr` via included headers).
- **Integration role:** Contract surface used by video encode/decode flows for DPB operations.
- **Risks:** API allows mixed tracked/untracked resources; callers must handle ownership semantics carefully.
- **Study notes:** Header comments explain decode vs encode subresource-null expectation mismatch, which drives `m_NullSubresourcesOnAllZero`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_buffer.cpp`
- **Purpose:** Implements Gallium `pipe_video_buffer` lifecycle, per-plane views/surfaces, shared-handle import/export behavior, and DPB buffer creation strategies.
- **Important symbols/config:**
  - Core constructor path: `d3d12_video_buffer_create_impl` with modes `create_resource`, `open_shared_resource`, `place_on_resource`.
  - Win32 helper `d3d12_video_buffer_get_read_only_resource` creates restricted duplicated handle and re-imported read-only resource.
  - DPB factory: `d3d12_video_create_dpb_buffer` chooses AoT vs texture-array based on codec capability flags.
  - Texture-array slot bookkeeping via shared bitmap `m_spVideoTexArrayDPBPoolInUse`.
- **Dependencies:** D3D12 resource/residency/context/video codec modules, winsys handle API, Gallium video/sampler/surface helpers.
- **Integration role:** Bridge between Gallium video APIs and concrete D3D12 resource organization for decode/encode pipelines.
- **Risks:**
  - Complex ownership/reference paths around shared handles and `place_on_resource` mode.
  - Texture-array slot bitmap assumes `array_size <= 32`.
  - Plane traversal depends on linked-list plane resources (`resource->next`) being correctly built.
- **Study notes:** Key file for interop and DPB memory behavior; trace creation mode carefully when debugging external-handle import issues.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_buffer.h`
- **Purpose:** Declares video-buffer API and `d3d12_video_buffer` struct state used by decode/encode and presentation.
- **Important symbols/config:**
  - Public methods for creation, destruction, per-plane resources/views/surfaces.
  - `d3d12_video_buffer` fields: underlying `d3d12_resource`, per-plane caches, texture-array slot index, read-only resource cache, associated interop callbacks.
  - `d3d12_video_buffer_creation_mode` enum and DPB creation entry points.
- **Dependencies:** Gallium video/context headers, STL vector/shared_ptr, interop public types.
- **Integration role:** Shared API boundary for video frontends/codecs and D3D12 backend implementation.
- **Risks:** Mixed C/C++ object ownership patterns (raw pointers + shared_ptr + pipe refs) require strict lifecycle discipline.
- **Study notes:** Use this as the structural map before reading `.cpp`; it makes the two DPB allocation strategies much clearer.

