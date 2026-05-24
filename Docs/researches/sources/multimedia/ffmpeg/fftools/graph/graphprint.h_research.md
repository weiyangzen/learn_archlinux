# Research: sources/multimedia/ffmpeg/fftools/graph/graphprint.h

Source group: `group-023294-d9eeceda0184`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/fftools/graph/graphprint.c`

- **Purpose**: Implements FFmpeg `fftools` graph-report generation for filtergraphs plus end-to-end stream topology (inputs, decoders, filters, encoders, outputs, and links), serialized via `avtextformat` (e.g. JSON / Mermaid variants).
- **Core data model**: `SectionID` + static `sections[]` define the full hierarchical schema and graph-link semantics (`id_key`, `src_id_key`, `dest_id_key`, subgraph/shape/link flags).
- **Main context**: `GraphPrintContext` owns formatter/writer contexts, diagram config, per-run ID prefix, optional-field behavior, buffer filter skipping, and reusable `AVBPrint`.
- **Important symbols/functions**:
  - `init_graphprint()` / `uninit_graphprint()`: lifecycle for formatter/writer/buffers; selects formatter from `print_graphs_format`; configures diagram mode and Mermaid resources.
  - `print_filtergraph()`: per-filtergraph threaded pre-render into `fg->graph_print_buf` (explicitly primes formatter state before clearing buffer).
  - `print_filtergraphs_priv()` / `print_filtergraphs()`: aggregate all pre-rendered graph snippets, add stream-level topology, emit to file/stdout/log; final `ff_resman_uninit()`.
  - `print_filtergraph_single()`: emits one graph’s inputs/outputs/filters; builds `input_map`/`output_map` to relabel boundary nodes.
  - `print_filter()`, `print_link()`, `print_hwframescontext()`, `print_hwdevicecontext()`: detailed node/link metadata (media, formats, dimensions, SAR, colors, audio layout/rate, HW context).
  - ID sanitization helpers: `sanitize_char()`, `print_sanizied_id()`, `print_section_header_id()` ensure formatter-safe IDs and per-run prefixing.
  - `print_streams()`: emits non-filtergraph pipeline entities and `streamlink` operations (`Transcode` vs `Stream Copy`).
- **Configuration inputs / behavior toggles**:
  - External globals (from `ffmpeg` CLI state): `print_graphs_format`, `print_graphs_file`, `print_graphs`.
  - Diagram detection via formatter flags (`AV_TEXTFORMAT_FLAG_IS_DIAGRAM_FORMATTER`) changes optional-field printing, unit display, and buffer filter suppression.
  - Mermaid / MermaidHTML resource injection via `ff_resman_get_string(...)` and `av_diagram_init(...)`.
- **Dependencies**:
  - `fftools`: `ffmpeg.h`, `ffmpeg_mux.h`, textformat/diagram APIs, resource manager.
  - `libav*`: filter graph/link structures, codec descriptors, dict/bprint/memory helpers, hwcontext/pixdesc/media-string helpers, AVIO for output.
  - C11 atomics: global `prefix_num` for unique graph ID prefixes across threaded runs.
- **Integration role**:
  - Bridges runtime transcoding/filtering state to machine-readable and diagram-friendly outputs for debugging, observability, and documentation of actual graph execution topology.
  - Supports threaded graph construction by decoupling per-graph emission from final combined output.
- **Risks / caveats observed from code**:
  - `print_link()` prints `time_base` under key `"sample_rate"` (`"%d/%d"`), which is semantically confusing and may collide with audio sample-rate naming.
  - Null-safety mostly present, but code assumes many nested fields are valid in hot paths (typical for fftools internals).
  - ID and context naming has minor inconsistencies/typos (`print_sanizied_id`, double underscore IDs like `out__%d_%d`) that may complicate downstream consumers expecting strict naming conventions.
  - Diagram mode skips boundary buffer filters via dictionary matches; consumers should know this is intentional simplification, not full graph fidelity.
- **Study notes**:
  - Start from `sections[]` to understand output schema, then trace emission order: `print_filtergraph_single()` + `print_streams()`.
  - To add a field safely: update relevant emitter and ensure section flags/keys remain consistent for diagram link resolution.
  - Threading design detail is important: per-graph buffers are preformatted fragments, then concatenated under shared root sections later.

## `sources/multimedia/ffmpeg/fftools/graph/graphprint.h`

- **Purpose**: Public interface for graph-print functionality within `fftools`.
- **Exports**:
  - `int print_filtergraphs(FilterGraph **graphs, int nb_graphs, InputFile **ifiles, int nb_ifiles, OutputFile **ofiles, int nb_ofiles);`
  - `int print_filtergraph(FilterGraph *fg, AVFilterGraph *graph);`
- **Dependencies**: Includes `fftools/ffmpeg.h` for `FilterGraph`, `InputFile`, `OutputFile`, and related type declarations.
- **Integration role**:
  - `print_filtergraph(...)` is the per-graph producer (thread-compatible buffer stage).
  - `print_filtergraphs(...)` is the final aggregator/serializer over all graphs and stream topology.
- **Risks / notes**:
  - Header is intentionally minimal; behavior/configuration is implicit via global runtime options declared elsewhere (`ffmpeg.h`/CLI state), so call-site expectations must align with process-global configuration.

