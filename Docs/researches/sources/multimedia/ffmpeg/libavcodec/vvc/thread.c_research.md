# Research: sources/multimedia/ffmpeg/libavcodec/vvc/thread.c

Source group: `group-023473-e3b788a80018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vvc/refs.c`

- **Purpose**: Implements VVC decoded picture buffer (DPB) lifecycle, reference picture list (RPL) construction, output/bumping policy, and per-frame progress signaling used by frame/CTU threading.
- **Important symbols/config**:
  - `VVC_FRAME_FLAG_*` usage via `ff_vvc_unref_frame`, `ff_vvc_set_new_ref`, `ff_vvc_output_frame`, `ff_vvc_bump_frame`.
  - `FrameProgress` with `atomic_int progress[VVC_PROGRESS_LAST]`, listener lists, mutex/cond.
  - RPL flow: `ff_vvc_slice_rpl` -> `add_candidate_ref` -> `find_ref_idx` / `generate_missing_ref`.
  - Output reorder gate uses SPS DPB params: `dpb_max_num_reorder_pics[...]`.
  - Missing-ref synthesis fills planes to mid-gray and marks `VVC_FRAME_FLAG_CORRUPT`.
- **Dependencies**:
  - FFmpeg threading/util APIs: `ff_mutex_*`, `ff_cond_*`, `av_refstruct_*`, `ff_thread_get_buffer`.
  - VVC parser state (`SPS/PPS/PH/SH`, `CodedBitstreamFragment`), hwaccel helpers, film-grain/LCEVC side data.
- **Integration role**:
  - Central bridge between parse/slice metadata and actual frame references consumed by inter prediction.
  - Exposes progress APIs consumed by `thread.c` to coordinate cross-frame dependencies (MV/pixel readiness).
- **Risks/edge cases**:
  - DPB full path hard-fails allocation (`"DPB full"`), so upstream must maintain timely unref/output.
  - `ff_vvc_sei`-derived frame flags/cropping influence buffer metadata; malformed bitstream can force corrupt-path behavior.
  - Listener callback execution occurs outside lock (good for deadlock avoidance) but requires callback safety assumptions.
  - `ff_vvc_output_frame` reorder logic is SPS-dependent; wrong SPS state would affect latency/order correctness.
- **Study notes**:
  - Follow lifetime: `alloc_frame` -> `set_new_ref` -> `frame_rpl`/decode -> `output_frame`/`unref`.
  - Trace error policy in `add_candidate_ref` (`OUTPUT_CORRUPT`, `SHOW_ALL`, recovery flags) for robustness behavior.

## `sources/multimedia/ffmpeg/libavcodec/vvc/refs.h`

- **Purpose**: Public interface for VVC reference management and progress signaling.
- **Important symbols/config**:
  - Frame flags: `OUTPUT`, `SHORT_REF`, `LONG_REF`, `BUMPING`, `CORRUPT`.
  - Progress model: `VVCProgress` (`MV`, `PIXEL`) and `VVCProgressListener`.
  - API entry points: DPB control (`clear/flush/unref`), RPL building (`frame_rpl/slice_rpl/get_ref_list`), output (`output_frame/bump_frame`).
- **Dependencies**:
  - Includes `dec.h` for core `VVCContext`, `VVCFrame`, `SliceContext`, `RefPicList` types.
- **Integration role**:
  - Contract between decoder core and threading/inter modules.
- **Risks/edge cases**:
  - Listener `next` comment indicates single-owner usage via `ff_vvc_add_progress_listener`; misuse could corrupt list linkage.
- **Study notes**:
  - Treat as API map for navigating call graph from decode pipeline into DPB/progress code.

## `sources/multimedia/ffmpeg/libavcodec/vvc/sei.c`

- **Purpose**: Decodes selected VVC SEI payloads into FFmpeg’s shared H264/5-style SEI structures plus VVC-specific wrappers.
- **Important symbols/config**:
  - `ff_vvc_sei_decode` switch over payload types (film grain, picture hash, display orientation, CLL, frame field info, mastering display, ambient viewing env, user data).
  - `decode_film_grain_characteristics` falls back to active SPS VUI when no separate color description is present.
  - `ff_vvc_sei_replace` intentionally drops `picture_hash` and `frame_field_info` before replacing common SEI context.
- **Dependencies**:
  - `cbs_h266` raw SEI structs, `h2645_sei` decode helpers, `bytestream2`, `av_refstruct`.
- **Integration role**:
  - Produces metadata consumed later by frame setup/output paths (e.g., field flags, film grain side-data behavior).
- **Risks/edge cases**:
  - For unknown payload types, function logs and returns `FF_H2645_SEI_MESSAGE_UNHANDLED` immediately; callers must tolerate partial handling.
  - Non-ENOMEM parse failures are downgraded to warnings and decode continues, so downstream must accept incomplete SEI state.
  - Film grain decode requires valid SPS for fallback colorimetry; missing SPS yields invalid-data error.
- **Study notes**:
  - Compare VVC SEI handling with HEVC/H.264 modules to understand shared `H2645SEI` reuse and intentional dropped fields.

## `sources/multimedia/ffmpeg/libavcodec/vvc/sei.h`

- **Purpose**: Declares VVC SEI container and SEI lifecycle APIs.
- **Important symbols/config**:
  - `VVCSEI` = `H2645SEI common` + `H274SEIPictureHash` + `H274SEIFrameFieldInfo`.
  - APIs: `ff_vvc_sei_decode`, `ff_vvc_sei_replace`, `ff_vvc_sei_reset`.
- **Dependencies**:
  - FFmpeg CBS/get_bits/sei/h274/vvc headers; forward-declares `VVCFrameContext`.
- **Integration role**:
  - Type boundary between parser-produced raw SEI and decoder runtime metadata.
- **Risks/edge cases**:
  - Mixed ownership (refcounted members in `common`) means callers must use replace/reset helpers, not shallow copies.
- **Study notes**:
  - Use with `refs.c` to track how decoded SEI fields alter `AVFrame` flags/side data.

## `sources/multimedia/ffmpeg/libavcodec/vvc/thread.c`

- **Purpose**: Implements VVC frame-level parallel scheduling over CTU tasks with dependency scoring, including cross-frame progress listeners for inter prediction readiness.
- **Important symbols/config**:
  - Task model: `VVCTaskStage` pipeline (`INIT -> PARSE -> ... -> ALF`), per-task `score[]`, `target_inter_score`.
  - Runtime structs: `VVCFrameThread` (rows/tasks/counters/condvar), `ProgressListener` wrapper around `VVCProgressListener`.
  - Scheduler core: `frame_thread_add_score`, `task_has_target_score`, `task_run`, `task_stage_done`.
  - Cross-frame deps: `add_progress_listener` + callbacks (`mv_done`, `pixel_done`) feeding task scores.
  - Executor integration: `ff_vvc_executor_alloc/free`, per-frame submit/wait/init.
- **Dependencies**:
  - `libavcodec/executor.h` task executor, many codec modules (`ctu`, `filter`, `inter`, `intra`, `refs`).
  - Uses atomics + mutex/cond synchronization.
- **Integration role**:
  - Orchestrates decoding work graph and filter stages per CTU, publishes frame progress back to refs/progress system.
  - Entry points used by higher decode loop: `ff_vvc_frame_thread_init`, `ff_vvc_frame_submit`, `ff_vvc_frame_wait`.
- **Risks/edge cases**:
  - Complex score-based readiness is sensitive to off-by-one/dependency map correctness.
  - Deadlock avoidance note in `report_frame_progress` is explicit; lock ordering across frame locks is critical.
  - Error propagation uses first-error atomic CAS; later failures are masked after first non-zero.
  - Validation checks for CTUs not assigned to any slice; malformed slice maps fail frame submission.
- **Study notes**:
  - Read alongside `refs.c` progress APIs to understand full producer/consumer chain.
  - Useful tracing path: `frame_submit` -> `task_run_stage(run_*)` -> `task_stage_done` -> `frame_wait`.

## `sources/multimedia/ffmpeg/libavcodec/vvc/thread.h`

- **Purpose**: Declares threading/executor API surface for VVC decoder.
- **Important symbols/config**:
  - Executor lifecycle: `ff_vvc_executor_alloc/free`.
  - Per-frame thread lifecycle: `ff_vvc_frame_thread_init/free/submit/wait`.
  - `ff_vvc_per_frame_init` declaration (implemented elsewhere).
- **Dependencies**:
  - Includes `dec.h`; opaque `FFExecutor`.
- **Integration role**:
  - Minimal interface used by decode control flow to drive threaded frame processing.
- **Risks/edge cases**:
  - Correct call ordering is required (`init` before `submit`, `wait` before reuse/free).
- **Study notes**:
  - Serves as the stable entry map for thread subsystem; implementation detail is concentrated in `thread.c`.

