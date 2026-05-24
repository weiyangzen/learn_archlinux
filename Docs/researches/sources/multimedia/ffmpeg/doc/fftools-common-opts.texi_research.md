# Research: sources/multimedia/ffmpeg/doc/fftools-common-opts.texi

Source group: `group-023281-0cb0bb40fa48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/doc/ffmpeg.texi`
- **Purpose**: Primary `ffmpeg(1)` manual in Texinfo; defines CLI model, stream selection rules, option semantics, and extensive examples.
- **Important symbols/config**:
  - Core pipeline concepts: demuxer → decoder → filtergraph → encoder → muxer.
  - Critical options and behaviors: `-i`, `-map`, `-c`, `-filter`, `-filter_complex`, `-dec`, stream specifiers, per-file option scoping/order.
  - Large option surface (timing, sync, metadata, HW accel, muxing queues, statistics, presets, IAMF `-stream_group`).
- **Dependencies**:
  - Includes shared docs: `fftools-common-opts.texi`.
  - Cross-references other manuals: `ffmpeg-utils`, `ffmpeg-filters`, `ffmpeg-formats`, `ffmpeg-codecs`, etc.
  - Conditional includes controlled by config flags (`config-avcodec`, `config-avfilter`, etc.).
- **Integration role**: Canonical user-facing contract for `ffmpeg` behavior; also ties together modular docs from libav* subsystems.
- **Risks**:
  - Very large and complex; behavior can drift from code (explicitly acknowledged in stream selection section).
  - Option-order/per-stream scoping is error-prone for users.
  - Advanced features (complex filtergraphs, hwaccel, timestamps) have many failure modes if miscombined.
- **Study notes**:
  - Learn in this order: option scoping/order → stream selection (`-map`) → streamcopy vs transcoding → simple/complex filtergraphs.
  - Keep a “pitfalls” list for timestamp/sync (`-copyts`, `-vsync`/`-fps_mode`, `-shortest`, queue sizes).

## FILE: `sources/multimedia/ffmpeg/doc/ffmpeg.txt`
- **Purpose**: ASCII architecture sketch of `ffmpeg.c` data structures and relationships between `InputFile/InputStream`, `OutputFile/OutputStream`, and `AVStream`.
- **Important symbols/config**:
  - Arrays and counters: `input_files[]`, `input_streams[]`, `output_files[]`, `output_streams[]`, `nb_*`.
  - Key linkage fields: `ist_index`, `ost_index`, `source_index`, `st`.
- **Dependencies**: Conceptually depends on `ffmpeg.c` internals and libavformat `AVStream`.
- **Integration role**: Quick orientation artifact for contributors reading CLI tool internals.
- **Risks**:
  - Easy to become outdated when internal structs/ownership evolve.
  - Diagram is conceptual; not a normative API spec.
- **Study notes**:
  - Use alongside current `fftools/ffmpeg*.c` sources to verify field names/lifetimes.
  - Good first map before tracing stream mapping code paths.

## FILE: `sources/multimedia/ffmpeg/doc/ffplay.texi`
- **Purpose**: `ffplay(1)` manual for playback/testing tool built on FFmpeg libs + SDL.
- **Important symbols/config**:
  - Playback controls and seek semantics (`-ss`, `-t`, `-seek_interval`).
  - Stream selection/decoder forcing (`-ast/-vst/-sst`, `-codec:*`, `-acodec/-vcodec/-scodec`).
  - Runtime behavior controls: `-sync`, `-framedrop`, `-infbuf`, Vulkan/hwaccel toggles.
  - Interactive keybindings section is central operational spec.
- **Dependencies**:
  - Includes `fftools-common-opts.texi`.
  - References same ecosystem manuals (`ffmpeg-utils`, filters/codecs/formats/protocols docs).
- **Integration role**: Documents reference player behavior used for debugging decoders, sync, and filter behavior.
- **Risks**:
  - Platform/version-specific features (e.g., always-on-top, Vulkan/libplacebo) may vary at runtime.
  - Sync/framedrop defaults can surprise users during diagnostics.
- **Study notes**:
  - For debugging A/V drift, focus on `-sync`, `-framedrop`, `-stats`.
  - For rendering path issues, isolate SDL vs Vulkan via `-enable_vulkan`/`-hwaccel`.

## FILE: `sources/multimedia/ffmpeg/doc/ffprobe.texi`
- **Purpose**: `ffprobe(1)` manual for media introspection in human/machine-readable formats.
- **Important symbols/config**:
  - Data selection controls: `-show_streams`, `-show_packets`, `-show_frames`, `-show_entries`, `-select_streams`, `-read_intervals`.
  - Writer model and options (`default`, `compact/csv`, `flat`, `ini`, `json`, `xml`).
  - Validation/compat options: `-show_optional_fields`, `-private`, `-bitexact`, string validation in writers.
- **Dependencies**:
  - Includes `fftools-common-opts.texi`.
  - XML writer explicitly tied to `ffprobe.xsd`.
- **Integration role**: Contract for automation pipelines that parse media metadata and packet/frame-level telemetry.
- **Risks**:
  - Output shape depends on writer/options; parsers break if assumptions are too rigid.
  - `-show_entries` ordering is not preserved as specified.
  - Large probes (`-show_frames/-show_packets`) can be expensive.
- **Study notes**:
  - For machine use, prefer JSON/XML with explicit field selection.
  - Treat optional/invalid fields carefully; set writer behavior intentionally.

## FILE: `sources/multimedia/ffmpeg/doc/ffprobe.xsd`
- **Purpose**: XML Schema for validating `ffprobe` XML output.
- **Important symbols/config**:
  - Root `ffprobe` element with optional sections (`program_version`, `streams`, `format`, `error`, etc.).
  - Rich complex types for `packet`, `frame`, `subtitle`, `stream`, `program`, `stream_group`, tags/side-data/component trees.
  - Strongly typed attributes (`xsd:int`, `xsd:long`, `xsd:float`, `xsd:boolean`, required vs optional).
- **Dependencies**:
  - Namespace: `http://www.ffmpeg.org/schema/ffprobe`.
  - Coupled with XML writer behavior documented in `ffprobe.texi`.
- **Integration role**: Enables schema validation and stable contracts for XML-consuming tools.
- **Risks**:
  - Schema must track evolving ffprobe fields (e.g., new dispositions/stream groups); drift breaks strict validators.
  - Some writer options can produce output intentionally non-XSD-compliant unless strict modes are used.
- **Study notes**:
  - Useful as a definitive field inventory for XML integrations.
  - Track required attributes first (`use="required"`) to avoid brittle parsers.

## FILE: `sources/multimedia/ffmpeg/doc/fftools-common-opts.texi`
- **Purpose**: Shared option semantics used by FFmpeg command-line tools.
- **Important symbols/config**:
  - Numeric suffix conventions (`K/M/G`, binary `i`, byte/bit suffix `B`).
  - Boolean negation pattern (`-nofoo`).
  - File-backed argument syntax (`-/option` to load value from file).
  - Full stream specifier grammar and matching forms (`v/a/s/d/t`, metadata/disposition/program/group selectors).
  - Generic discovery/help/log/report options (`-help`, `-formats`, `-codecs`, `-loglevel`, `-report`, etc.).
- **Dependencies**: Shared include for `ffmpeg`, `ffplay`, `ffprobe` manuals.
- **Integration role**: Common CLI contract that normalizes behavior across tools.
- **Risks**:
  - Stream specifier complexity leads to subtle mismatches.
  - AVOptions and per-stream scoping can be misapplied without precise specifiers.
- **Study notes**:
  - Master this file first; it explains most recurring CLI patterns.
  - Keep examples for metadata/disposition matching and mixed absolute/per-type stream indexing.

## FILE: `sources/multimedia/ffmpeg/doc/filter_design.txt`
- **Purpose**: Contributor design guide for implementing `libavfilter` filters.
- **Important symbols/config**:
  - Format negotiation via `query_formats` and shared format list references.
  - Frame ownership/writability rules (`av_frame_ref`, `av_frame_free`, `av_frame_is_writable`, `ff_inlink_make_frame_writable`).
  - Scheduling models: legacy `filter_frame/request_frame` vs modern `activate`.
  - Link status/dataflow helpers (`ff_inlink_consume_frame`, `ff_inlink_acknowledge_status`, `ff_outlink_frame_wanted`, forwarding macros).
- **Dependencies**: Relies on libavfilter internals and AVFrame lifecycle semantics.
- **Integration role**: Engineering standard for correctness, performance, and deadlock-free frame flow in filters.
- **Risks**:
  - Violating ownership/writability rules causes corruption or use-after-free.
  - Bad `activate` logic can deadlock or stall graphs.
  - Multi-input filters require careful queue/status handling.
- **Study notes**:
  - Treat as implementation checklist for new filters.
  - Start from provided `activate` pseudo-template and adapt conservatively.

## FILE: `sources/multimedia/ffmpeg/doc/formats.texi`
- **Purpose**: `libavformat` generic format options and stream specifier notes.
- **Important symbols/config**:
  - Global muxer/demuxer knobs: `probesize`, `analyzeduration`, `fflags`, `err_detect`, `max_interleave_delta`, timestamp controls (`avoid_negative_ts`, `use_wallclock_as_timestamps`, etc.).
  - Performance/latency controls: buffering, `flush_packets`, probing limits.
  - Conformance/security-related strictness (`strict`, `experimental` caveats).
- **Dependencies**:
  - References `avformat_match_stream_specifier()` semantics from headers.
  - Includes demuxer/muxer/metadata subdocs conditionally.
- **Integration role**: Core tuning reference for container I/O behavior across CLI tools and API users.
- **Risks**:
  - Latency/accuracy tradeoffs are easy to misconfigure.
  - Some flags are format-specific or deprecated aliases (`f_err_detect`, `f_strict`).
  - Incorrect timestamp settings can desync streams.
- **Study notes**:
  - Separate “probe/analysis” knobs from “mux interleave/timestamp” knobs when tuning.
  - Validate behavior per container; do not assume uniform effects.

## FILE: `sources/multimedia/ffmpeg/doc/general.texi`
- **Purpose**: Minimal top-level Texinfo wrapper for “General Documentation”.
- **Important symbols/config**:
  - Imports `general_contents.texi` and provides title/TOC shell.
- **Dependencies**: Entire content delegated to `general_contents.texi`.
- **Integration role**: Entry-point document aggregator in the doc build system.
- **Risks**:
  - Little intrinsic risk; mostly structural dependency on included file.
- **Study notes**:
  - Not content-heavy; follow include target for substantive material.

