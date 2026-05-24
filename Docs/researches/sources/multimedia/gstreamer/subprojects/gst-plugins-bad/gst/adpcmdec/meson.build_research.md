# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/adpcmdec/meson.build

Source group: `group-024427-e989e4ae8c7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/adpcmdec/adpcmdec.c`

**Purpose**
Implements a GStreamer audio decoder element `adpcmdec` for two ADPCM layouts:
- Microsoft ADPCM (`layout=microsoft`)
- IMA/DVI ADPCM (`layout=dvi`)

It converts `audio/x-adpcm` input to interleaved signed 16-bit PCM (`audio/x-raw`, `S16`).

**Important symbols and configuration**
- Type/registration:
  - `G_DEFINE_TYPE_WITH_CODE (ADPCMDec, ...)`
  - `GST_ELEMENT_REGISTER_DEFINE (adpcmdec, ...)`
  - `GST_PLUGIN_DEFINE (...)`
- Pad caps:
  - Sink: `audio/x-adpcm` with `layout`, `block_align`, `rate`, `channels`
  - Src: `audio/x-raw`, `S16`, interleaved, 1–2 channels
- Runtime state (`ADPCMDec`):
  - `layout`, `rate`, `channels`, `blocksize`
- Negotiation/path:
  - `adpcmdec_set_format()` reads caps and sets output `GstAudioInfo`
  - `adpcmdec_parse()` frames input by `blocksize`
  - `adpcmdec_handle_frame()` maps input and decodes one block
- Decode cores:
  - `adpcmdec_decode_ms_block()` with `AdaptationTable`, `AdaptCoeff1/2`
  - `adpcmdec_decode_ima_block()` with `ima_step_size`, `ima_indx_adjust`
  - `adpcmdec_decode_block()` allocates output PCM and dispatches by layout

**Dependencies**
- GStreamer core/audio base classes:
  - `<gst/gst.h>`, `<gst/audio/gstaudiodecoder.h>`
- Uses `GstAudioDecoder` lifecycle (`start`, `stop`, `set_format`, `parse`, `handle_frame`) and `GstAdapter` framing behavior.

**Integration role**
This is a standalone plugin element in `gst-plugins-bad` that fits into decode pipelines where upstream provides ADPCM blocks and caps include layout/rate/channels/block alignment.

**Risks / edge cases**
- **Block-align missing path appears inconsistent**: `set_format()` sets `blocksize=-1` when `block_align` is absent, `parse()` supports that mode, but `handle_frame()` always passes `dec->blocksize` to `adpcmdec_decode_block()`. With `-1`, decode fails. This suggests non-`block_align` streams may be broken.
- `handle_frame()` ignores mapped input size and assumes one full block as configured; malformed/truncated frame handling relies on upstream/parser correctness.
- MS/IMA decoders enforce strict header sanity (predictor range, sync byte), so slightly non-conformant streams may hard-fail.
- No draining behavior (`buffer == NULL` returns OK), so partial trailing data is intentionally not flushed.

**Study notes**
- Good file for understanding `GstAudioDecoder` parse/decode split and ADPCM block math.
- Decoder logic is table-driven and compact; compare with libsndfile/WAV ADPCM specs for validation.
- If researching bugs, start with the `block_align` optionality mismatch across `set_format`/`parse`/`handle_frame`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/adpcmdec/meson.build`

**Purpose**
Build script for the `adpcmdec` plugin shared library (`gstadpcmdec`) and plugin-source registration metadata.

**Important symbols/configuration**
- Source list: `adpcmdec_sources = ['adpcmdec.c']`
- Option gate: `if get_option('adpcmdec').disabled() subdir_done()`
- Build target:
  - `library('gstadpcmdec', ...)`
  - `c_args: gst_plugins_bad_args`
  - includes: `configinc`
  - deps: `gstbase_dep`, `gstaudio_dep`
  - install to `plugins_install_dir`
- Registers docs/source mapping into `plugin_sources` map for tooling/docs.

**Dependencies**
- Meson project globals: `gst_plugins_bad_args`, `configinc`, `gstbase_dep`, `gstaudio_dep`, `plugins_install_dir`, `plugins`.

**Integration role**
Hooks this decoder into the gst-plugins-bad build graph; controlled by the `adpcmdec` Meson option and appended to global `plugins` list for installation.

**Risks / edge cases**
- Minimal script, low complexity.
- Build success depends on parent project variables/options being defined consistently.

**Study notes**
- Useful as a reference for canonical single-source GStreamer plugin wiring in Meson.
- The `plugin_sources` mapping indicates this target participates in plugin documentation/index generation.

