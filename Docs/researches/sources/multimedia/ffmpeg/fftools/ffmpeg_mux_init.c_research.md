# Research: sources/multimedia/ffmpeg/fftools/ffmpeg_mux_init.c

Source group: `group-023290-401cb907eeba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/fftools/ffmpeg_mux.c`

- **Purpose:** Runtime muxing engine for one output file: receives packets from scheduler, applies streamcopy/bitstream-filter/timestamp fixups, writes interleaved packets, emits mux stats, and handles trailer/cleanup.
- **Important symbols/configuration:**
  - `MuxThreadContext` holds reusable packets for mux thread work.
  - `mux_fixup_ts()` is the core timestamp normalizer (`av_packet_rescale_ts`, audio `av_rescale_delta`, monotonic DTS enforcement, `debug_ts` logging).
  - `write_packet()` enforces `limit_filesize`, updates counters/stats, calls `av_interleaved_write_frame`.
  - `sync_queue_process()` integrates `SyncQueue` (`sq_send`/`sq_receive`) before mux write.
  - `mux_packet_filter()` runs streamcopy gatekeeping + BSF chain + subtitle heartbeat (`-fix_sub_duration_heartbeat` path).
  - `muxer_thread()` is the scheduler-driven loop (`sch_mux_receive` → per-stream mux path).
  - `of_write_trailer()` finalizes file (`av_write_trailer`, close IO, final stats, empty-output checks).
- **Dependencies:** `ffmpeg_sched` (`sch_*`), `sync_queue` (`sq_*`), libavformat/libavcodec/libavutil packet/time/log APIs, and globals from option layer (`debug_ts`, `exit_on_error`, `abort_on_flags`).
- **Integration role:** Execution-time counterpart to `ffmpeg_mux_init.c`; runs after stream/output setup and consumes scheduler-delivered packets until EOF/failure.
- **Risks:**
  - DTS/PTS “repair” logic can hide upstream timing defects and still produce imperfect output.
  - Sync-queue EOF forwarding assumes all muxed streams share queueing (explicitly noted in comment as future hazard).
  - Non-seekable output filesize handling is heuristic (`avio_size` fallback to `avio_tell`).
  - Error-path behavior differs with `exit_on_error`, so production outcomes vary by CLI flags.
- **Study notes:** Trace one packet through `muxer_thread -> mux_packet_filter -> sync_queue_process -> write_packet`, then compare streamcopy vs encoded paths and BSF/no-BSF behavior.

---

## FILE: `sources/multimedia/ffmpeg/fftools/ffmpeg_mux.h`

- **Purpose:** Internal muxer data model for fftools (`Muxer`, `MuxStream`) and shared helpers.
- **Important symbols/configuration:**
  - `MuxStream` extends `OutputStream` with mux-specific state: `par_in`, BSF context/packet, scheduler/sync-queue indices, DTS history, frame limits, streamcopy controls, muxed byte counters.
  - `Muxer` extends `OutputFile` with `AVFormatContext`, scheduler binding, per-scheduler-stream map, mux options, filesize limits, sync queue, header state.
  - `ms_from_ost()` cast helper formalizes “inheritance-by-embedding”.
- **Dependencies:** `ffmpeg_sched.h`, AVFormat/AVCodec packet types, dict/fifo/atomic types.
- **Integration role:** Contract between init path (`ffmpeg_mux_init.c`) and runtime path (`ffmpeg_mux.c`).
- **Risks:**
  - Cast-based struct extension requires strict layout discipline.
  - Multiple index spaces (`ost.index`, scheduler idx, sync queue idx) are easy to desynchronize.
- **Study notes:** Keep a field map of timestamp state (`last_mux_dts`, `ts_rescale_delta_last`) and queue/scheduler indices; these explain most mux-time behavior.

---

## FILE: `sources/multimedia/ffmpeg/fftools/ffmpeg_mux_init.c`

- **Purpose:** Builds output-file/mux pipeline from parsed options: stream selection/mapping, encoder/streamcopy setup, filters, metadata/program/groups, forced keyframes, sync queues, and output IO initialization.
- **Important symbols/configuration:**
  - Stream creation core: `ost_add()` + `choose_encoder()` + media-type specializers (`new_stream_video/audio/subtitle`).
  - Streamcopy path: `streamcopy_init()` (timebase/codectag/side-data propagation, `copypriorss` and `copyts` interactions).
  - Filter binding: `ost_bind_filter()` (simple/complex graph integration, encoder capability constraints).
  - Auto/manual mapping: `create_streams()`, `map_auto_*()`, `map_manual()`.
  - Advanced container metadata structure: `of_add_groups()` + IAMF parsers (`of_parse_iamf_*`), `of_add_programs()`, `of_add_metadata()`, `copy_meta()`, `set_dispositions()`.
  - Sync behavior: `setup_sync_queues()` (shortest/max-frames/audio fixed-frame-size driven queue strategy).
  - Top-level orchestrator: `of_open()` call order is the authoritative setup sequence.
- **Dependencies:** Option layer (`OptionsContext` values from `ffmpeg_opt.c`), scheduler APIs, filtergraph APIs, codec/format/metadata APIs, filesystem/IO for presets/attachments/stats files.
- **Integration role:** Converts CLI intent into concrete `Muxer/MuxStream` graph consumed by encoder threads and mux thread.
- **Risks:**
  - High option interaction complexity (many mutually exclusive or precedence-based behaviors).
  - Silent/implicit behavior changes (auto stream mapping, default vsync choice, default disposition selection).
  - Many parse/serialize paths (IAMF/group/program/metadata) fail hard on unknown keys; strict but brittle.
  - Resource lifecycle is broad; errors mid-setup can leave partially initialized state if not carefully unwound by caller.
- **Study notes:** Read `of_open()` top-to-bottom first; then drill into `ost_add()` and `create_streams()` for mapping semantics. Those three functions explain most output-side behavior.

---

## FILE: `sources/multimedia/ffmpeg/fftools/ffmpeg_opt.c`

- **Purpose:** CLI option parsing and normalization layer for ffmpeg frontend: defines global/per-file/per-stream options, parses command line into option groups, then opens inputs/outputs/decoders.
- **Important symbols/configuration:**
  - Global runtime knobs (`copy_ts`, `debug_ts`, `exit_on_error`, `abort_on_flags`, `video_sync_method`, etc.) are defined here and consumed elsewhere.
  - Matching helpers: `opt_match_per_stream_*`, `opt_match_per_stream_group_*`, `opt_match_per_type_str()`.
  - Core parsers/callbacks: `opt_map`, `parse_and_set_vsync`, `find_codec`, `assert_file_overwrite`, preset/target handlers, metadata/time helpers.
  - Pipeline entry: `ffmpeg_parse_options()` (`split_commandline` → parse globals → build filtergraphs → open input/output/decoder groups → finalize graph bindings).
  - `options[]` table is the canonical CLI schema and alias/deprecation map.
- **Dependencies:** `cmdutils` option framework, scheduler, filtergraph creation/binding, av* option parsing/utilities, and open callbacks (`ifile_open`, `of_open`, `dec_create`).
- **Integration role:** Front-door configuration stage feeding `ffmpeg_mux_init.c` and other subsystems with resolved `OptionsContext` and globals.
- **Risks:**
  - Heavy global mutable state increases coupling and ordering sensitivity.
  - Alias/deprecation/last-match rules can produce surprising effective configs.
  - Interactive overwrite handling depends on stdin/signal state.
- **Study notes:** Start with `ffmpeg_parse_options()` and `open_files()`, then use `options[]` to backtrack any CLI flag into its callback/field and downstream consumer.

