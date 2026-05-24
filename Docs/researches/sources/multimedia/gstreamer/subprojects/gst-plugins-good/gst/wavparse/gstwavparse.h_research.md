# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/wavparse/gstwavparse.h

Source group: `group-025031-76ca69fc40b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstwavparse.c` — WAV/RF64 parser element implementation

**Purpose**
- Implements GStreamer `wavparse` plugin element: parses RIFF/WAVE (and RF64) containers into raw or compressed audio stream output, with metadata/tag/TOC extraction.
- Supports both push mode (streaming via `GstAdapter`) and pull mode (random-access task loop).

**Important symbols/configuration**
- Registration/type:
  - `G_DEFINE_TYPE_WITH_CODE (GstWavParse, ...)`
  - `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE (wavparse, ...)`
  - Sink caps: `audio/x-wav;audio/x-rf64`.
- Property:
  - `ignore-length` (`PROP_IGNORE_LENGTH`): ignores `data` chunk declared size, useful for growing/streamed files with bogus header lengths.
- State machine:
  - `GST_WAVPARSE_START`, `HEADER`, `DATA`.
  - Core flow: `gst_wavparse_stream_init` → `gst_wavparse_stream_headers` → `gst_wavparse_stream_data`.
- Seek/event/query handling:
  - `gst_wavparse_perform_seek`, `gst_wavparse_send_event`, `gst_wavparse_srcpad_event`, `gst_wavparse_pad_query`, `gst_wavparse_pad_convert`.
- RF64 support:
  - `parse_ds64()` reads `ds64` chunk (`GST_RS64_TAG_DS64`) for 64-bit data size/sample count.
- Metadata/cues:
  - Parses `LIST/INFO`, `LIST/adtl` (`labl`, `note`), `cue`, `smpl`, `id3`.
  - Builds TOC from cues/labels/notes: `gst_wavparse_create_toc`.

**Dependencies**
- GStreamer core/base: `GstElement`, `GstPad`, `GstSegment`, `GstAdapter`.
- RIFF helpers: `gst/riff/riff-read.h`, `riff-media.h`, `riff` caps/parsers.
- Tagging/metadata: `gst/tag/tag.h`, `gst/pbutils/descriptions.h`.
- Typefinding: `gsttypefindhelper.h` (special DTS-in-PCM detection override).
- GLib/GObject memory and object lifecycle.

**Integration role**
- Acts as demux/parser between byte stream source (`filesrc`, network src, etc.) and downstream decoders/converters/sinks.
- Negotiates src caps from WAV fmt chunk, then refines on first payload (DTS heuristic).
- Emits segment/tag/TOC/eos events and supports seek conversion between TIME/BYTES/DEFAULT.

**Risks / edge cases**
- Streaming limitations acknowledged in code: some post-data LIST tags ignored in streaming mode.
- `ignore-length` can trade correctness for resilience; duration/query accuracy may degrade.
- Timestamping degrades for unknown bitrate (`bps==0`) / VBR-like cases (`fact`-based fallback, possible `GST_CLOCK_TIME_NONE`).
- Robustness logic is extensive (chunk size clipping, alignment, overflow checks), but malformed chunk ordering/metadata may still lead to early EOS/error.
- DTS override from initial data is heuristic; false positives/negatives are possible.

**Study notes**
- Good file to study GStreamer parser patterns: dual push/pull operation, delayed pad/caps setup, and seek choreography with flush events + task control.
- `gst_wavparse_stream_headers()` is the central parsing path; most container quirks and compatibility logic live there.
- Segment semantics differ when bitrate unknown: parser switches to byte-format segment and relies more on downstream expectations.

---

## `gstwavparse.h` — element data model and API surface

**Purpose**
- Declares `GstWavParse`/`GstWavParseClass`, parser states, type macros, and plugin registration declaration.

**Important symbols/configuration**
- State enum: `GST_WAVPARSE_START/HEADER/DATA`.
- Struct fields encode:
  - Pads and negotiated metadata (`caps`, `tags`, `toc`, cue/label/note lists).
  - Audio format fields (`format`, `rate`, `channels`, `blockalign`, `av_bps`, `bps`, `fact`).
  - Stream position accounting (`offset`, `datastart`, `datasize`, `dataleft`, `end_offset`, `duration`).
  - Runtime mode/control (`streaming`, `adapter`, `segment`, `seek_event`, `discont`, `ignore_length`, `chunk_size`).
- `GST_ELEMENT_REGISTER_DECLARE (wavparse)` links header to plugin registration.

**Dependencies**
- `gst/gst.h`, RIFF IDs/read helpers, `gstadapter`.

**Integration role**
- Shared contract between implementation and GObject/GStreamer runtime; defines internal parser state shape used by all event/data/seek paths.

**Risks / edge cases**
- Many counters are `guint64` but `chunk_size` is `guint32`; RF64 handling depends on separate `datasize/fact` overrides.
- Correctness depends on consistent synchronization between `offset/dataleft/end_offset/segment`.

**Study notes**
- Field grouping clearly maps to parser phases (header parse, stream output, seeking); useful for tracing transitions and bug triage.

---

## `meson.build` — build wiring for wavparse plugin

**Purpose**
- Declares wavparse sources/headers for docs and builds shared plugin library `gstwavparse` when option `wavparse` is enabled.

**Important symbols/configuration**
- Sources: `gstwavparse.c`; headers: `gstwavparse.h`.
- Option gate: `if get_option('wavparse').disabled() subdir_done()`.
- Library target:
  - Name: `library('gstwavparse', ...)`
  - Dependencies: `gstbase_dep`, `gstpbutils_dep`, `gstriff_dep`, `gstaudio_dep`, `gsttag_dep`, `libm`.
  - Installed to `plugins_install_dir`.
- Adds target to `plugins` list for top-level aggregation.

**Dependencies**
- Meson variables from parent project: `gst_plugins_good_args`, include dirs, dependency objects, plugin install path.

**Integration role**
- Connects wavparse into gst-plugins-good build/install pipeline and doc source indexing (`plugin_sources` map).

**Risks / edge cases**
- Variable name `gstwawparse` appears misspelled but is internally consistent in this file; low risk unless referenced externally by expected variable naming convention.
- Build availability tightly tied to `wavparse` Meson option and parent dependency provisioning.

**Study notes**
- Minimal build file; most functional complexity is in C implementation, not build logic.

