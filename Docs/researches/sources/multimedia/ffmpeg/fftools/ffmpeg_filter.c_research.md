# Research: sources/multimedia/ffmpeg/fftools/ffmpeg_filter.c

Source group: `group-023289-1f82dd94f894`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/fftools/ffmpeg_demux.c`

**Purpose**
- Implements ffmpeg CLI input-side lifecycle: open input files/streams, apply input options, read packets in a demux thread, normalize timestamps, optionally decode/BSF-route, and send data into the scheduler graph.

**Important symbols/configuration**
- Core structs:
  - `Demuxer`: per-input-file runtime state (`ts_offset_discont`, looping, `readrate*`, stream counters, scheduler handle).
  - `DemuxStream`: per-stream state (discard/use flags, DTS prediction, decoder/BSF config, stats).
  - `DemuxThreadContext`: thread-local packets (`pkt_demux`, `pkt_bsf`).
- Timestamp pipeline:
  - `ts_fixup()`, `ts_discontinuity_process()/detect()`, `ist_dts_update()`.
  - Handles wrap correction, `copy_ts`, discontinuity offsets, stream-loop duration accumulation.
- Stream usage/config:
  - `ist_add()` parses per-stream options (codec, hwaccel, cropping, side-data forcing, BSFs, discard).
  - `ist_use()` lazily allocates scheduler stream/decoder nodes and connects demux->decoder edges.
- Main runtime loop:
  - `input_thread()` calls `av_read_frame()`, processes packet (`input_packet_process()`), throttles via `readrate_sleep()`, dispatches via `demux_send()`/`do_send()`.
- Input open path:
  - `ifile_open()` parses `-ss/-sseof/-to/-t`, format opts, codec forcing, stream-info probing, loop/readrate validation, then allocates streams/groups and dumps format.

**Dependencies and integration role**
- Heavy integration with `libavformat` (demux/seek), `libavcodec` (decoder/BSF setup), `libavutil` (time/math/side-data), and ffmpeg scheduler APIs (`sch_add_demux`, `sch_demux_send`, `sch_connect`).
- Bridges CLI option layer (`OptionsContext`) to runtime stream/decoder/filtergraph behavior (e.g., `ist_filter_add()`).

**Risks / tricky areas**
- Timestamp correctness is fragile: multiple interacting flags (`copy_ts`, `start_at_zero`, discontinuity thresholds, wrap bits, loop duration).
- Mutually exclusive behavior (`drop_changed` vs `reinit_filters`) must stay consistent.
- BSF flush and EOF semantics are subtle; regressions can deadlock downstream consumers.
- Dynamic/new streams are intentionally ignored at runtime (`report_new_stream()` warning path).

**Study notes**
- Trace end-to-end in this order: `ifile_open()` -> `ist_add()`/`istg_add()` -> `input_thread()` -> `input_packet_process()` -> `demux_send()`.
- For timestamp bugs, focus on `ts_offset`, `ts_offset_discont`, `first_dts/next_dts/dts`, and debug paths guarded by `debug_ts`.
- For filter input behavior, inspect how `ist_filter_add()` computes fallback params and trim boundaries.

---

## `sources/multimedia/ffmpeg/fftools/ffmpeg_enc.c`

**Purpose**
- Implements encoding-stage lifecycle: encoder allocation/opening, frame->packet encode loop, subtitle encoding path, stats/vstats emission, and scheduler output dispatch.

**Important symbols/configuration**
- Core structs:
  - `EncoderPriv`: wraps public `Encoder`, tracks packet totals, open state, scheduler endpoints.
  - `EncoderThread`: thread-local `AVFrame`/`AVPacket`.
- Open/config:
  - `enc_open()` lazily initializes codec context from first frame metadata (timebase, format, geometry/layout, color, field order), sets hw device, opens codec, initializes mux-side stream.
- Runtime encode:
  - `frame_encode()` pre-checks (`recording_time`, forced keyframes, audio param-change guard) then calls `encode_frame()`.
  - `encode_frame()` does `avcodec_send_frame`/`receive_packet` loop, attaches params for loopback if needed, writes stats, sends packets to scheduler (`sch_enc_send`).
- Keyframe forcing:
  - `forced_kf_apply()` supports explicit timestamp list, expression mode, source-keyframe forwarding, scene-change metadata mode.
- Subtitle path:
  - `do_subtitle_out()` handles DVB/ASS special packetization and PTS/display-time adjustments.

**Dependencies and integration role**
- Depends on libavcodec encode APIs and ffmpeg scheduler.
- Pulls decode-side metadata via `FrameData` side-data cloning; pushes encoded packets downstream to mux/scheduler consumers.
- Uses HW device resolver from `ffmpeg_hw.c` (`hw_device_get_by_type`) in `hw_device_setup_for_encode()`.

**Risks / tricky areas**
- First-frame-driven encoder init means bad/missing first-frame metadata can misconfigure stream.
- Subtitle timing is codec-specific and easy to regress (DVB clear packet, ASS rect splitting).
- Vstats/stats output and two-pass `stats_out` writing can become inconsistent if packet timing changes.
- Audio channel-count changes are silently dropped when encoder lacks `AV_CODEC_CAP_PARAM_CHANGE`.

**Study notes**
- Follow thread path: `encoder_thread()` -> `frame_encode()` -> `encode_frame()`.
- For HW issues, inspect `hw_device_setup_for_encode()` decision order: reuse `hw_frames_ctx` first, then device context fallback.
- For GOP behavior, inspect `forced_kf_apply()` constants/expression state machine.

---

## `sources/multimedia/ffmpeg/fftools/ffmpeg_filter.c`

**Purpose**
- Owns filtergraph orchestration: graph parse/build, binding graph inputs/outputs to streams/decoders/other graphs, runtime frame pumping, dynamic reconfiguration, sync/vsync policy, and command injection.

**Important symbols/configuration**
- Core structs:
  - `FilterGraphPriv`: global graph runtime (simple/complex mode, thread count, scheduler link, scratch frames).
  - `InputFilterPriv` / `OutputFilterPriv`: per-pad negotiated formats, side-data, trim/ts/fps settings, sub2video state, conversion opts.
  - `FilterGraphThread`: thread-local graph instance, EOF maps, queued frames.
- Creation/binding:
  - `fg_create()` parses graph, creates input/output descriptors, registers scheduler node.
  - `fg_finalise_bindings()` resolves unlabeled/labeled inputs across streams and other filtergraphs; prunes unneeded internal graphs.
  - `ifilter_bind_ist()/ifilter_bind_dec()/ifilter_bind_fg()` and `ofilter_bind_enc()`.
- Configuration:
  - `configure_filtergraph()` builds full lavfi graph, inserts auto filters (`crop`, rotation, `format`/`aformat`, trim), sets conversion policy, snapshots negotiated sink formats.
- Runtime loop:
  - `filter_thread()` receives frames/control messages from scheduler, routes input via `send_frame()`/`send_eof()`, drains outputs via `read_frames()`/`fg_output_step()`/`fg_output_frame()`.
- Reinit/sync:
  - Reconfiguration triggers on format/rate/layout/colorspace/displaymatrix/downmix/hwctx changes.
  - `video_sync_process()` applies vsync policy (`CFR/VFR/PASSTHROUGH...`) and duplication/drop accounting.
- Special handling:
  - sub2video pipeline (`sub2video_update`, heartbeat frames, canvas generation).
  - Runtime filter commands via `fg_send_command()` and `send_command()`.

**Dependencies and integration role**
- Central glue between demux/decode and encode stages.
- Uses `libavfilter` graph APIs, scheduler IO (`sch_filter_receive/send/connect/...`), and ffmpeg option surfaces (`OutputFilterOptions`, `InputFilterOptions`).

**Risks / tricky areas**
- Dynamic reinit correctness: must preserve queued frames/EOF and side-data while rebuilding graph.
- Timestamp domain transitions (`frame->time_base` -> `tb_out`) and `ts_offset` interactions can create A/V drift.
- Autorotate/crop insertion may conflict with hardware formats and display matrix side-data handling.
- Internal graph chaining and unlabeled pad binding is order-sensitive; failures can be non-obvious.

**Study notes**
- Read in phases: `fg_create*` -> binding (`fg_finalise_bindings`) -> `configure_filtergraph` -> `filter_thread` runtime.
- For sync bugs, trace `choose_out_timebase()` + `adjust_frame_pts_to_encoder_tb()` + `video_sync_process()`.
- For subtitle behavior, isolate `sub2video_*` path and heartbeat packets from demux.

---

## `sources/multimedia/ffmpeg/fftools/ffmpeg_hw.c`

**Purpose**
- Manages ffmpeg CLI hardware-device registry and initialization, including named devices, derived devices, lookup, default selection for filtergraphs, and teardown.

**Important symbols/configuration**
- Global registry: `nb_hw_devices`, `hw_devices`.
- Lookup:
  - `hw_device_get_by_type()` returns unique device of a type (returns `NULL` if ambiguous).
  - `hw_device_get_by_name()`.
- Init paths:
  - `hw_device_init_from_string()` parses flexible specs:
    - create (`type[:device][,k=v...]`, optional `type=name...`)
    - derive (`type@src` or `type=name@src`)
  - `hw_device_init_from_type()` creates unnamed-from-type defaults.
- Filter default:
  - `hw_device_for_filter()` picks explicit `filter_hw_device` else latest device, warning when multiple exist.
- Cleanup: `hw_device_free_all()`.

**Dependencies and integration role**
- Depends on libavutil HW context APIs (`av_hwdevice_ctx_create`, `_derived`).
- Used by encoder/filter code to pick hardware context for encoding and lavfi HW-capable filters.

**Risks / tricky areas**
- Type-based lookup ambiguity (`hw_device_get_by_type`) can silently disable automatic selection when multiple same-type devices exist.
- String parser in `hw_device_init_from_string()` has many forms; malformed specs produce generic parse failures.
- Default “last device wins” for filters can surprise users in multi-device setups.

**Study notes**
- Cross-check with call sites in encoder/filter modules to understand actual selection precedence.
- Test matrix should include: explicit `filter_hw_device`, multiple devices, derived devices, and bad spec strings.

