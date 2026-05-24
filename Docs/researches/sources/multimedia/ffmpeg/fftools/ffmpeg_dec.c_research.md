# Research: sources/multimedia/ffmpeg/fftools/ffmpeg_dec.c

Source group: `group-023288-7d087484c2de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/fftools/Makefile`
- **Purpose**: Build/install/clean orchestration for FFTools binaries (`ffmpeg`, `ffplay`, `ffprobe`) with per-tool object lists and platform/resource handling.
- **Important symbols/config**:
  - `AVPROGS-$(CONFIG_FFMPEG|FFPLAY|FFPROBE)` gates tool targets by configure flags.
  - `DOFFTOOL` macro centralizes object wiring, per-tool `CFLAGS/LDFLAGS/EXTRALIBS`, dependency includes (`.d`), and optional Windows resource object (`fftoolsres.o`).
  - `OBJS-ffmpeg` pulls major pipeline modules (`*_dec`, `*_enc`, `*_mux`, scheduler, textformat writers, graph printer, resources).
  - `OBJS-ffprobe` reuses textformat stack but not transcoding pipeline.
- **Dependencies**:
  - Includes `fftools/resources/Makefile`.
  - Relies on shared top-level build vars (`PROGSSUF`, `EXESUF`, `CONFIG_SHARED`, install paths, clean suffixes).
- **Integration role**: Entry point for stitching all FFTools translation units into final CLI executables and installing them into `$(BINDIR)`.
- **Risks**:
  - Missing object in `OBJS-*` causes link/runtime feature drift.
  - Macro-driven build flow can hide per-tool differences; incorrect flag propagation can be subtle.
  - Generated dependency includes (`-include ... .d`) can mask stale edge cases in incremental builds.
- **Study notes**:
  - Trace `OBJS-ffmpeg` modules against runtime pipeline in `ffmpeg.c`/`ffmpeg_*.c`.
  - Verify resource integration behavior on Windows (`HAVE_GNU_WINDRES`).

## `sources/multimedia/ffmpeg/fftools/cmdutils.c`
- **Purpose**: Core shared CLI utility layer for FFTools: option parsing, AVOption routing, option grouping, stream specifier parsing/matching, preset lookup, dictionary helpers, and argument normalization.
- **Important symbols/config**:
  - Global option dictionaries: `sws_dict`, `swr_opts`, `format_opts`, `codec_opts`; lifecycle via `uninit_opts()`.
  - Parsing stack: `parse_option()`, `parse_options()`, `split_commandline()`, `parse_optgroup()`, `write_option()`.
  - Fallback AVOption routing: `opt_default()` checks codec/format/sws/swr classes.
  - Stream targeting: `StreamSpecifier` parser/matcher (`stream_specifier_parse`, `stream_specifier_match`, `stream_group_specifier_match`).
  - Windows argument conversion path (`prepare_app_arguments`) with UTF-16->UTF-8 normalization.
- **Dependencies**:
  - Heavy dependency on libavutil/libavformat/libavcodec option and dictionary APIs.
  - Interacts with tool-specific `OptionDef` tables from `ffmpeg`/`ffprobe` layers.
- **Integration role**:
  - Canonical front door for command-line interpretation before tool-specific execution logic.
  - Supplies per-stream/per-group option resolution that downstream decoder/encoder/filter setup depends on.
- **Risks**:
  - Global mutable dictionaries are process-global state; misuse/order bugs can leak options across groups.
  - Specifier parsing is feature-rich; malformed specs and separator edge cases can silently alter routing.
  - `read_file_to_string()` option-file indirection can fail late if file content/encoding is invalid.
  - Windows argv conversion intentionally leaks static argv buffer until process exit.
- **Study notes**:
  - Follow `split_commandline()` + `finish_group()` to understand how per-file options are frozen.
  - Review all `OPT_*` flag semantics in tandem with `OptionDef` declarations in `ffmpeg_opt.c`.

## `sources/multimedia/ffmpeg/fftools/cmdutils.h`
- **Purpose**: Public interface and type system for FFTools command-line handling and shared utility behavior.
- **Important symbols/config**:
  - `OptionType`, `OptionDef`, `SpecifierOptList`, `OptionGroup*`, `OptionParseContext`.
  - Option flag model (`OPT_PERFILE`, `OPT_SPEC`, `OPT_PERSTREAM`, `OPT_INPUT/OUTPUT/DECODER`, canonical/alias flags).
  - Stream selection model: `StreamSpecifier`, `StreamList`.
  - Utility APIs for parsing, filtering codec opts, stream matching, preset loading, dictionary sanitation.
- **Dependencies**:
  - Pulls major FFmpeg public headers (`avcodec`, `avfilter`, `avformat`, `swscale`) and `config.h`.
- **Integration role**:
  - Contract layer used by `ffmpeg`, `ffprobe`, and shared helpers; defines how options are represented end-to-end.
- **Risks**:
  - Flag combinations are strict; invalid combinations can assert at runtime (`check_options()` in `.c`).
  - Header is broad; changes ripple across multiple fftools binaries.
- **Study notes**:
  - Map each `OPT_*` macro to concrete option entries in tool option tables.
  - Track which APIs are generic vs ffmpeg-specific (`OPT_INPUT/OUTPUT/DECODER` comments indicate scope).

## `sources/multimedia/ffmpeg/fftools/ffmpeg.c`
- **Purpose**: Main `ffmpeg` executable driver: process init, signal/terminal handling, scheduler lifecycle, periodic progress reporting, stream-map reporting, cleanup, and exit code policy.
- **Important symbols/config**:
  - Entrypoint globals: `program_name`, `program_birth_year`, `input_files/output_files/filtergraphs/decoders`.
  - Signal/termination state: `received_sigterm`, `received_nb_signals`, `transcode_init_done`, `ffmpeg_exited`.
  - Main loop: `transcode()` with `sch_start/sch_wait/sch_stop`.
  - Reporting: `print_report()` writes human log + machine-readable `-progress` output via `progress_avio`.
  - Cleanup funnel: `ffmpeg_cleanup()` deallocates graphs/files/decoders/options/network/hw devices.
- **Dependencies**:
  - Depends on scheduler (`ffmpeg_sched.h`), parser/options setup (`ffmpeg_parse_options`), and most pipeline modules (`of_*`, `ifile_*`, `dec_*`, `fg_*`).
  - OS-specific deps for termios/signals/Windows console events/resource metrics.
- **Integration role**:
  - Orchestrator tying CLI parsing + configured pipeline + runtime monitoring + graceful termination.
- **Risks**:
  - Complex async signal/console handling; hard-exit path after >3 signals can bypass normal teardown.
  - Global state and atomics must stay consistent across worker threads and shutdown paths.
  - Progress/stat timing logic can hide issues if `stats_period`/interactive input interactions are misconfigured.
- **Study notes**:
  - Pair with `ffmpeg_sched.*` to understand blocking/wait semantics.
  - Trace how `transcode_ts` is produced and propagated into `print_report()` timing fields.

## `sources/multimedia/ffmpeg/fftools/ffmpeg.h`
- **Purpose**: Central internal header for ffmpeg CLI pipeline types, globals, enums, and cross-module function contracts.
- **Important symbols/config**:
  - Core runtime entities: `InputFile/InputStream`, `OutputFile/OutputStream`, `FilterGraph`, `Decoder`, `Encoder`, `FrameData`.
  - Option aggregation: very large `OptionsContext` with per-stream `SpecifierOptList` fields.
  - Behavioral enums/flags: `VideoSyncMethod`, decoder/filter flags, hwaccel IDs, keyframe forcing, latency probes.
  - External state declarations for main globals and tunables (`print_stats`, `copy_ts`, `max_error_rate`, etc.).
- **Dependencies**:
  - Includes scheduler and queue headers plus broad libav* headers.
  - Exposes APIs implemented across `ffmpeg_*.c` modules.
- **Integration role**:
  - Shared ABI-like internal contract for all ffmpeg tool modules; determines dataflow boundaries and ownership patterns.
- **Risks**:
  - High coupling surface; structural changes can break many translation units.
  - Many globals and mutable structs increase implicit dependencies and lifecycle sensitivity.
  - Deprecated feature toggles (`FFMPEG_OPT_*`) still compile in behavior that may complicate refactors.
- **Study notes**:
  - Build a lifecycle map: where each major struct is allocated, populated, consumed, and freed.
  - Track ownership notes in comments (notably `FrameData`, stream/filter binding, decoder options).

## `sources/multimedia/ffmpeg/fftools/ffmpeg_dec.c`
- **Purpose**: Decoder subsystem implementation for ffmpeg: decoder allocation/opening, decode thread loop, packet->frame/subtitle processing, timestamp normalization, hwaccel setup, multiview routing, and scheduler integration.
- **Important symbols/config**:
  - Private state: `DecoderPriv` (decoder context, threading state, hwaccel settings, timestamp history, multiview maps).
  - Thread entry: `decoder_thread()` with `sch_dec_receive`/`sch_dec_send`.
  - Decode path: `packet_decode()`, `video_frame_process()`, `audio_ts_process()`, subtitle pipeline (`transcode_subtitles`, `process_subtitle`).
  - HW accel negotiation: `get_format()`, `hw_device_setup_for_decode()`, `hwaccel_retrieve_data()`.
  - Multiview: `dec_request_view()`, `multiview_setup()`, `get_buffer()` view-to-output mask mapping.
- **Dependencies**:
  - Tight integration with scheduler, encoder loopback (`dec_create`), hw device registry APIs, and frame opaque helpers from `ffmpeg.c/h`.
  - Uses modern C bit utilities (`stdbit.h`) for output/view bitmask handling.
- **Integration role**:
  - Converts demuxed packets (or encoder loopback packets) into normalized frames/subtitle frames and emits them into scheduling graph outputs.
- **Risks**:
  - Timestamp heuristics (`video_duration_estimate`, audio rescale state) are correctness-critical and complex under discontinuities/rate changes.
  - Multiview mapping relies on bitmasks with bounded output count; overflow guarded but limits scalability.
  - Subtitle duration fixup logic uses buffered previous frames; edge cases can drop/trim subtitles.
  - Hardware decode fallback/auto-device selection has many branches; misconfiguration can fail late at open/runtime.
- **Study notes**:
  - Follow `dec_init` vs `dec_create` (normal decode vs standalone/loopback decoder) as distinct entry paths.
  - Trace `FrameData` population (`packet_data`/`frame_data`) to understand latency probes and downstream metadata usage.

