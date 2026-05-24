## CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-docs/symbols/symbol_index.json` (chunk `00008/00012`)

### Purpose
This chunk is a **dense symbol catalog segment** (JSON string entries) for documentation/search indexing, not executable logic.  
It enumerates LV2/LSP plugin symbols and their selectable values for GStreamer docs tooling.

### Important symbols/configuration patterns
- `plugin-id` entries define base symbols, e.g. `lsp-plug-in-plugins-lv2-impulse-reverb-stereo`.
- `plugin-id!sink` / `plugin-id!src` denote pad/endpoint-style symbols.
- `plugin-id:param` denotes control/port names (often abbreviated), e.g. `:fft`, `:bypass`, `:out-latency`, `:g-in`.
- `plugin-idparam::Option` denotes enum/value labels, e.g.:
  - limiter dither depth (`::8bit`, `::24bit`, `::None`)
  - mode families (`::Classic`, `::Modern`, `::Exp Duck`, etc.)
  - oversampling modes (`::Full x2(2L)`, etc.)
  - filter types (`::Bell`, `::Hi-pass`, `::Lo-shelf`, etc.)
- Strong indexed expansion by channel/band/slot suffixes (`-0..-7`, `-0l/-0r`, `-0m/-0s`, `-0..-47`) for multiband and multisampler plugins.

### Main plugin families visible in this chunk
- Impulse reverb (`mono*`, `stereo*`) with file/track/FFT/filter selections.
- Latency meter.
- Limiter (`mono`, `stereo`) with mode/dither/oversampling enums.
- Multiband compressor (`lr`, `mono`, `ms`, `stereo`) with very large per-band/per-channel control matrices.
- Multisampler (`x12`, `x24`, `x48`) with indexed instrument/mixer controls.
- Oscillator (`mono`) with waveform and composition enums.
- Parametric EQ (`x16-lr`, `x16-mono`) with filter model/type, FFT mode, and per-band settings.

### Dependencies and integration role
- Depends on JSON consumers in the docs/symbol lookup path (search index readers, symbol resolvers, UI/autocomplete).
- Likely generated from plugin metadata/docs extraction; naming appears machine-derived and normalized for lookup.
- Integrates by providing a flat searchable namespace across plugins, ports, and enum values.

### Risks
- Very high cardinality/duplication increases index size and lookup/memory costs.
- Abbreviated port keys (`cbe`, `schf`, `rlm`, etc.) are hard to interpret without companion schema/docs.
- Potential ambiguity/collision risk if naming conventions drift across generators/plugins.
- As a partial chunk, semantic grouping boundaries are not guaranteed here; consumers must rely on full-file consistency.

### Study notes
- Treat symbol grammar as: `base`, `base!pad`, `base:port`, `baseport::enum`.
- Build a decoder table for recurring abbreviations before deeper analysis (especially compressor/EQ families).
- For reverse-mapping meaning, pair this index with source plugin metadata/docs where full parameter descriptions live.
