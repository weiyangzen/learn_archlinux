## CHUNK Notes — `sources/multimedia/ffmpeg/doc/filters.texi` (bytes `0-262144`)

### Purpose
This chunk is the core FFmpeg filter manual content in Texinfo format. It documents:
- Filtergraph model/syntax and escaping rules.
- CLI and API integration points for filtering.
- Runtime command/timeline semantics.
- A very large catalog of audio filters, audio sources/sinks, and the beginning of video filters.

### Important symbols / configuration
- **Filtergraph grammar and parsing**
  - Key parser/API anchor: `avfilter_graph_parse_ptr()` (`libavfilter/avfilter.h`).
  - BNF-like syntax for `FILTER`, `FILTERCHAIN`, `FILTERGRAPH`.
  - Link label semantics (`[in]...[out]`), default `in/out` labels, implicit pad linking rules.
- **CLI options and graph forms**
  - `-vf`, `-af`, `-filter`, `-filter_complex`.
  - `sws_flags=...;` prefix for auto-inserted scaler behavior.
  - FFmpeg CLI-only option-file loading syntax: `filter=/opt=/path`.
- **Escaping model**
  - Three escaping layers: option-level, filtergraph-level, shell-level.
  - Special characters: `:`, `\`, `[]`, `,`, `;`, `'`.
- **Runtime behavior controls**
  - Timeline `enable=` expressions (`t`, `n`, `pos`, `w`, `h`).
  - Runtime commands for `T`-marked options (`ffmpeg -h filter=<name>`).
  - Framesync common options for multi-input filters: `eof_action`, `shortest`, `repeatlast`, `ts_sync_mode`.

### Dependencies
- **Internal FFmpeg components**
  - `libavfilter`, `libswresample`, auto format/scaler insertion.
  - Programmatic source/sink APIs: `buffersrc.h`, `buffersink.h`.
- **External/optional libraries noted by filters**
  - `graphviz` (`dot`) + `tools/graph2dot`.
  - `PocketSphinx` (`asr`), `whisper.cpp` (`whisper`), `libmysofa` (`sofalizer`), `libbs2b`, `LADSPA`, `LV2`, `librubberband`, `libflite`.

### Integration role
- Canonical user-facing spec for filter behavior and options; drives CLI usage and generated manual pages.
- Bridges CLI syntax and libavfilter API semantics.
- Serves as the main reference for composing complex pipelines (analysis, effects, routing, source generation, sink/testing).

### Risks / pitfalls in this chunk
- **High escaping complexity** can easily cause invalid graphs in shells/scripts.
- **Runtime-vs-init options**: not all options are commandable; only documented command-support fields.
- **Auto-conversion side effects**: implicit format/resample/scale insertion can change performance/precision.
- **Deprecated fields/options present** (e.g., some `afir` options, `pos` in expressions) may mislead new users.
- **Doc/example fragility**: this chunk is very broad; examples can diverge from implementation across versions.

### Study notes
- Start with the “Filtering Introduction” + “Filtergraph syntax” + escaping section before per-filter study.
- Build a small validation workflow:
  - Prototype with `-filter_complex`, then inspect with `tools/graph2dot`.
  - Use analysis filters (`ashowinfo`, `astats`, `volumedetect`, `silencedetect`) to verify assumptions.
- For production pipelines, explicitly pin formats/rates/layouts (`aformat`, `aresample`, channel filters) to avoid implicit conversions.
