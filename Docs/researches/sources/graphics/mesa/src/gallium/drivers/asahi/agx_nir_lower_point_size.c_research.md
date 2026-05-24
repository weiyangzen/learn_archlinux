# Research: sources/graphics/mesa/src/gallium/drivers/asahi/agx_nir_lower_point_size.c

Source group: `group-021008-90f0ccfb2068`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/.clang-format`
- Purpose: Local formatting policy override for the Asahi Gallium driver subtree, inheriting parent style and tightening a few rules.
- Important config: `ColumnLimit: 80`, `AlignConsecutiveBitFields: Consecutive`, `BreakStringLiterals: false`, `SpaceBeforeParens: ControlStatementsExceptControlMacros`.
- Dependencies: Relies on upstream `.clang-format` via `BasedOnStyle: InheritParentConfig`.
- Integration role: Keeps style consistent in this driver while preserving Mesa-wide defaults where not overridden.
- Risks: `DisableFormat: false` means auto-format is active; contributors must expect reflow at 80 columns.
- Study notes: Use this file when reviewing diffs for style-only churn vs semantic changes.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_batch.c`
- Purpose: Central batch lifecycle/hazard/synchronization implementation for Asahi command submission (active/submitted/completed states, BO tracking, flush/sync policy).
- Important symbols/config: `foreach_active`, `foreach_submitted`, `batch_debug`, `agx_batch_mark_*`, `agx_get_batch*`, `agx_batch_submit`, `agx_flush_*`, `agx_sync_*`, writer/readers hazard helpers.
- Dependencies: DRM syncobj APIs (`drmSyncobj*`), Asahi device/screen/context structs, BO/writer tracking helpers, `util_dynarray`, `BITSET`, virtio submit path.
- Integration role: Orchestrates all per-context GPU work ordering, inter-batch hazards, explicit+implicit fences, and cleanup; upstream calls from draw/compute/transfer/query paths rely on this.
- Risks:
  - Submission sync buffer allocation looks fragile: `malloc((max_syncs * sizeof(struct drm_asahi_sync)) + 2)` adds 2 bytes, not 2 sync structs; code later writes 2 out-sync entries.
  - Complex inter-context race handling depends on `screen->destroy_lock` correctness during submission vs context teardown.
  - Timeline sync ordering is intentionally non-serialized; correctness relies on conservative kernel behavior (documented in comments).
- Study notes: Read in this order for understanding: batch state bits -> `agx_get_batch_for_framebuffer` eviction policy -> hazard paths (`agx_batch_reads/writes`) -> submit (`agx_batch_submit`) -> cleanup (`agx_batch_cleanup`).

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_blit.c`
- Purpose: Implements blit/copy paths, preferring a custom compute blit shader and falling back to util_blitter/CPU as needed.
- Important symbols/config: `TILE_WIDTH/HEIGHT` (32), `effective_format`, `asahi_blit_compute_shader`, `asahi_compute_blit_supported`, `asahi_compute_save/restore`, `agx_blit`, `agx_resource_copy_region`.
- Dependencies: NIR builder/lowering helpers, Gallium blitter utilities, Asahi resource/batch APIs, `libagx_copy_*` kernels for buffer copies.
- Integration role: Serves texture copies, resolves, and resource copy_region; tightly coupled with hazard tracking (`agx_batch_reads/writes*`) and compression legalization.
- Risks:
  - Supported-format/filter constraints are strict; unsupported cases fall back and can hit `UNREACHABLE` if util_blitter says unsupported.
  - Integer format conversion/clamping logic is subtle and easy to regress across packed formats.
  - Alignment-sensitive vectorized buffer copies (`uint4`) require precise address/size checks.
- Study notes: Verify behavior across three paths: compute blit, util_blitter fallback, CPU fallback. Pay attention to format round-trip exceptions (snorm and certain 16-bit packed formats).

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_disk_cache.c`
- Purpose: Shader disk-cache keying, serialization, deserialization, and initialization.
- Important symbols/config: `ALLOWED_FLAGS (AGX_DBG_NO16)`, `agx_disk_cache_compute_key`, recursive `write_shader/read_shader`, `agx_disk_cache_store/retrieve/init`.
- Dependencies: Mesa disk cache/blob/build-id utilities, Asahi compiled/uncompiled shader structs, BO allocation for executable blobs.
- Integration role: Persists compiled shader artifacts across runs to reduce compile cost; screen init wires cache lifecycle.
- Risks:
  - Key material includes NIR hash plus selected key struct subset; non-VS/TES/FS stages use `key_size=0`, so variant collisions are possible if such stages later gain key-dependent compilation.
  - Deserialization trusts blob layout; ABI drift between cache writer/reader revisions can invalidate old entries.
  - Cache disabled whenever compiler debug or non-allowed debug flags are active.
- Study notes: Trace key derivation first, then blob layout symmetry (`write_shader` vs `read_shader`), then cache enable conditions in `agx_disk_cache_init`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_disk_cache.h`
- Purpose: Public interface for Asahi shader disk-cache operations.
- Important symbols/config: `agx_disk_cache_store`, `agx_disk_cache_retrieve`, `agx_disk_cache_init`.
- Dependencies: `util/disk_cache.h`, `agx_state.h` type declarations.
- Integration role: Included by screen/shader compile code to hook cache lookups and inserts.
- Risks: API is thin; correctness depends entirely on caller-provided `uncompiled/key/binary` consistency.
- Study notes: Pair with `agx_disk_cache.c` to understand ownership and compile-stage call sites.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_fence.c`
- Purpose: Gallium fence implementation backed by DRM syncobj and sync-file interop.
- Important symbols/config: `agx_fence_reference`, `agx_fence_finish`, `agx_fence_get_fd`, `agx_fence_from_fd`, `agx_fence_create`, `agx_fence_server_sync`.
- Dependencies: `xf86drm` syncobj APIs, `util/libsync` (`sync_accumulate`), context `in_sync_fd/in_sync_obj`.
- Integration role: Bridges queue submission fences with Gallium `pipe_fence_handle`, including explicit server sync import for cross-queue/process sync.
- Risks:
  - Error handling is mostly assert-based; release builds may need stronger graceful paths.
  - `agx_fence_finish` caches `signaled`; correct for monotonic fences but assumes syncobj semantics stay monotonic.
- Study notes: Focus on FD conversion semantics: export sync-file from queue syncobj, then import into a new fence-owned syncobj.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_fence.h`
- Purpose: Fence data structure and function prototypes.
- Important symbols/config: `struct pipe_fence_handle { reference, syncobj, signaled }`.
- Dependencies: Gallium `pipe/p_state.h`.
- Integration role: Shared contract between fence implementation and screen/context hooks.
- Risks: Minimal; syncobj lifetime correctness depends on `agx_fence_reference`.
- Study notes: Keep this in sync with fence.c when adding fields (refcount and destruction rules are critical).

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_nir_lower_bindings.c`
- Purpose: NIR pass lowering textures/images/samplers to AGX binding model (state registers when possible, bindless handles otherwise).
- Important symbols/config: `lower_sampler`, `lower`, `agx_nir_lower_bindings`, layout rule (textures first, then interleaved image descriptors).
- Dependencies: NIR instruction rewriting APIs, Asahi-specific intrinsics (`nir_load_*_handle_agx`), shader info bitsets.
- Integration role: Compiler pipeline stage translating generic NIR binding references into hardware-facing handle loads.
- Risks:
  - Correctness depends on `num_textures/num_images` robustness clamping and descriptor ordering assumptions.
  - Dynamic indexing and “force bindless” paths can affect performance and register pressure.
- Study notes: Understand decision tree: constant in-range -> direct state register; otherwise -> bindless + clamped index. Also note separate sampler bindless lowering conditions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_nir_lower_point_size.c`
- Purpose: Late VS lowering for `gl_PointSize`: clamp minimum and optionally force fixed API point size.
- Important symbols/config: `pass` (rewrites `store_output` at `VARYING_SLOT_PSIZ`), `agx_nir_lower_point_size(nir, insert_write)`.
- Dependencies: NIR builder/intrinsics, Asahi sysval intrinsic `nir_load_fixed_point_size_agx`.
- Integration role: Avoids mesa/st variant path by handling point-size semantics directly in Asahi backend.
- Risks:
  - If no existing write and `insert_write` false, shader may rely on undefined behavior.
  - Inserted write assumes fixed point size configured; comment explicitly notes undefined/garbage behavior otherwise.
- Study notes: Verify pass order: this is intended late, after IO lowering and transform feedback emission.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_nir_lower_sysvals.c`
- Purpose: Lowers NIR sysvals to AGX sysval loads, records used ranges, packs push-uniform ranges, and rewrites to preamble loads.
- Important symbols/config: four-step flow in comments; `load_sysval*`, `lower_intrinsic`, `record_loads`, `lay_out_table`, `lay_out_uniforms`, `agx_nir_layout_uniforms`.
- Dependencies: NIR intrinsics/tex rewriting, ABI structs (`agx_draw_uniforms`, `agx_stage_uniforms`), bitsets/dynarrays, shader stage semantics.
- Integration role: Core compiler ABI bridge between shader IR and driver draw/dispatch uniform upload machinery.
- Risks:
  - Range packing is alignment-sensitive (16-bit units, 4-byte offset rules, max 64-half range chunks).
  - `find_push_range_containing` uses `UNREACHABLE`; any mismatch between recorded loads and layout data is fatal.
  - Stage override during lowering (`shader->info.stage = desc_stage`) is delicate; pass ordering must preserve/restores correctly.
- Study notes: Best read sequence is the documented 4 steps; then correlate generated `push[]` ranges with ABI macros like `AGX_ABI_*`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_pipe.c`
- Purpose: Main Gallium screen/context/resource implementation for Asahi (resource creation/import/export, transfer/map, flush, caps, context/screen lifecycle).
- Important symbols/config:
  - Modifiers: `agx_best_modifiers`, `agx_select_*_modifier`, compression/linear eligibility helpers.
  - Mapping/transfer: `agx_prepare_for_map`, `agx_shadow`, staging blit paths, tiling detile/retile.
  - Submission glue: `agx_flush`, `agx_flush_batch`, `agx_flush_compute/render`, context destroy sync policy.
  - Capability setup: `agx_init_shader_caps`, `agx_init_compute_caps`, `agx_init_screen_caps`.
- Dependencies: Broad Gallium utility stack, DRM/Asahi UAPI, BO/device helpers, transfer helper, blitter/meta/shader subsystems, disk cache/fence/query modules.
- Integration role: Driver entrypoint and systems integrator; connects compiler/runtime/resource/fence/query paths to Gallium interfaces.
- Risks:
  - Shadowing and map synchronization heuristics trade latency vs memory churn; mis-tuning can hurt performance or increase stalls.
  - Cross-context flush timeline coordination (`flush_wait_seqid` logic) is intentionally conservative and race-aware; subtle to modify safely.
  - Process-name-based sampler limit overrides are pragmatic but fragile policy.
  - Resource transition paths (`transition_resource`) require strict non-shared assumptions before BO swap.
- Study notes: For onboarding, follow this path: screen creation -> context creation -> resource creation/modifier choice -> map/sync path -> flush/destroy path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_public.h`
- Purpose: Public C entrypoint declaration for screen creation.
- Important symbols/config: `agx_screen_create(int fd, struct renderonly *ro, const struct pipe_screen_config *config)`.
- Dependencies: Forward declarations for Gallium `pipe_screen` and `renderonly`.
- Integration role: External interface used by loader/frontend to instantiate the Asahi Gallium screen.
- Risks: Very small surface; ABI stability matters for callers.
- Study notes: Pair with `agx_screen_create` implementation in `agx_pipe.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/asahi/agx_query.c`
- Purpose: Query subsystem (occlusion, timestamp, time elapsed, transform feedback/pipeline stats, conditional rendering) with per-batch writer tracking.
- Important symbols/config: `agx_query` lifecycle functions, occlusion heap allocator (`agx_oq_heap`), writer generation tracking (`writer_generation` vs `ctx->batches.generation`), GPU/CPU result copy paths.
- Dependencies: Batch BO tracking/hazard logic, libagx query copy kernel (`libagx_copy_query_gl`), GPU timestamp conversion.
- Integration role: Connects Gallium query APIs to GPU writes/readback while preserving correctness across overlapping batches.
- Risks:
  - `agx_get_query_result` currently notes `TODO: Honour wait`; it always syncs writers, potentially over-blocking.
  - Query busy/availability relies on generation bookkeeping; any missed generation bump/unset would stale results.
  - Occlusion heap has fixed capacity `AGX_MAX_OCCLUSION_QUERIES`; allocation failure returns null query.
- Study notes: Key concept is generation-based writer tracking instead of per-query fence lists; inspect `agx_finish_batch_queries` and `sync_query_writers` together.

