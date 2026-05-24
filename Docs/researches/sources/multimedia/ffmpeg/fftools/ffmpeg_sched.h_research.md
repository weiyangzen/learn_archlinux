# Research: sources/multimedia/ffmpeg/fftools/ffmpeg_sched.h

Source group: `group-023291-c6fc8f506e55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/fftools/ffmpeg_sched.c`

- **Purpose:** Implements FFmpeg CLI’s central transcode scheduler: builds the runtime graph (demux/dec/filter/enc/mux), starts worker threads, routes frames/packets, enforces pacing, and coordinates shutdown/error propagation.
- **Important symbols/config:** `Scheduler` and node structs (`SchDemux`, `SchDec`, `SchFilterGraph`, `SchEnc`, `SchMux`), `SchWaiter` (choke/unchoke control), `SchTask` (thread wrapper), `SCHEDULE_TOLERANCE` (100ms), pre-mux buffering (`PreMuxQueue`), sync queues for audio frame rechunking (`SchSyncQueue`).
- **Core flow:** `sch_add_*` builds components, `sch_connect()` wires edges, `sch_start()` validates and launches, send/receive APIs (`sch_demux_send`, `sch_dec_receive/send`, `sch_filter_receive/send`, `sch_enc_receive/send`, `sch_mux_receive`) move data, `sch_stop()` terminates and joins all tasks.
- **Scheduling logic:** `schedule_update_locked()` computes trailing/progress DTS across mux streams, then chokes/unchokes demux/filter sources to keep outputs roughly aligned while avoiding deadlock; downstream unchoke traversal handles backpressure escape.
- **Dependencies:** pthreads + atomics, `thread_queue`/`sync_queue`, libav* memory/error/frame/packet/time utilities, `ffmpeg_utils.h` (`Timestamp`, `err_merge`).
- **Risks/study notes:** Concurrency-heavy and lock-order sensitive (`schedule_lock`, `mux_ready_lock`, waiter locks); fixed tolerance may not fit all workloads; pre-mux buffering can fail with `AVERROR_BUFFER_TOO_SMALL`; graph cycle checks are filtergraph-centric and depend on model assumptions.

## `sources/multimedia/ffmpeg/fftools/ffmpeg_sched.h`

- **Purpose:** Public scheduler API contract for `ffmpeg` transcoding pipeline orchestration.
- **Important symbols/config:** `Scheduler`, `SchedulerNodeType`, `SchedulerNode`, node-construction macros (`SCH_DSTREAM`, `SCH_DEC_OUT`, `SCH_FILTER_IN`, etc.), queue defaults (`DEFAULT_PACKET_THREAD_QUEUE_SIZE=8`, `DEFAULT_FRAME_THREAD_QUEUE_SIZE=2`), `DemuxSendFlags` (`DEMUX_SEND_STREAMCOPY_EOF`).
- **API shape:** Lifecycle (`sch_alloc/free/start/stop/wait`), topology building (`sch_add_*`, `sch_connect`), stream readiness/buffering (`sch_mux_stream_ready`, `sch_mux_stream_buffering`), data-plane send/receive APIs for each stage.
- **Integration role:** Defines strict separation where workers communicate only through scheduler, allowing centralized global sync and shutdown behavior.
- **Semantic contracts to watch:** Flush/EOF signaling conventions differ by stage; decoder `send_end_ts` handshake is subtle and required for accurate post-flush timestamps.
- **Study notes:** Header comments document startup constraints (especially mux/SDP sequencing) and DAG assumptions; this is the best entry point before reading implementation.

## `sources/multimedia/ffmpeg/fftools/ffmpeg_utils.h`

- **Purpose:** Small shared utilities for `fftools` data-path code.
- **Important symbols:** `Timestamp { int64_t ts; AVRational tb; }`, `err_merge()`, `clone_side_data()`.
- **Behavior highlights:** `err_merge()` prioritizes “real” errors over EOF; `clone_side_data()` clones all side-data entries from source list into destination list.
- **Dependencies:** libavutil common/frame/rational and libavcodec packet headers.
- **Integration role:** Used by scheduler and likely other fftools pieces to standardize timestamp passing and multi-error aggregation.
- **Risks/study notes:** `clone_side_data()` does incremental cloning; callers must handle partial-success cleanup paths correctly on failure.

## `sources/multimedia/ffmpeg/fftools/ffplay.c`

- **Purpose:** Full `ffplay` executable: demux/decode/filter/render/playback loop with SDL UI/audio, A/V sync control, seeking, stream switching, and optional Vulkan rendering.
- **Important symbols/config:** `VideoState` (global runtime state), `PacketQueue`, `FrameQueue`, `Decoder`, `Clock`; sync constants (`AV_SYNC_*`, thresholds), buffering constants (`MAX_QUEUE_SIZE`, queue sizes), runtime options table (`options[]`).
- **Architecture:** `read_thread()` demuxes and fills packet queues; decoder threads (`audio_thread`, `video_thread`, `subtitle_thread`) decode/filter into frame queues; SDL audio callback consumes audio; UI/event loop drives rendering and controls.
- **Dependencies:** FFmpeg libs (avformat/avcodec/avfilter/swresample/swscale/libavutil), SDL2 threading/audio/video, optional Vulkan renderer (`ffplay_renderer.h`).
- **Integration role:** Separate tool from `ffmpeg` scheduler path; it uses its own queueing/sync model rather than `ffmpeg_sched.*`.
- **Risks/study notes:** Complex multi-threaded state with mixed SDL + FFmpeg synchronization; many real-time heuristics (framedrop, external clock speed, seek behavior) can regress subtly; audio callback path is latency-sensitive and must avoid heavy operations.

