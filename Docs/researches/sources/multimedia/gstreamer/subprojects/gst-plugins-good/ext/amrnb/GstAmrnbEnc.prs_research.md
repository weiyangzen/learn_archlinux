# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/GstAmrnbEnc.prs

Source group: `group-024938-b47cee86f20a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/GstAmrnbEnc.prs`
- **Purpose:** Ships encoder presets for `GstAmrnbEnc`.
- **Important symbols/configuration:** `_presets_.version=0.10`, `element-name=GstAmrnbEnc`; `enhance-size` sets `band-mode=0` (lowest bitrate), `enhance-quality` sets `band-mode=7` (highest bitrate among speech modes).
- **Dependencies:** Consumed by GStreamer preset system; installed via Meson.
- **Integration role:** Gives users named quality/size profiles without manually setting `band-mode`.
- **Risks:** Presets do not expose `MRDTX`; naming (`enhance-*`) may imply broader tuning than single property change.
- **Study notes:** Map preset values directly to `enum Mode` used in encoder.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/README`
- **Purpose:** Build note for AMR-NB plugin.
- **Important symbols/configuration:** Requires `opencore-amrnb` development package; fallback source URL provided.
- **Dependencies:** External codec library package availability.
- **Integration role:** Minimal contributor/operator onboarding for enabling this plugin.
- **Risks:** URL/provisioning guidance is old (`sourceforge` HTTP link), distro packaging names may differ.
- **Study notes:** Treat as historical hint; primary build truth is `meson.build`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/amrnb.c`
- **Purpose:** Plugin entrypoint registering AMR-NB decoder and encoder elements.
- **Important symbols/configuration:** `plugin_init`, `GST_ELEMENT_REGISTER(amrnbdec/amrnbenc)`, `GST_PLUGIN_DEFINE(..., "amrnb", ...)`.
- **Dependencies:** `amrnbdec.h`, `amrnbenc.h`, GStreamer plugin macros.
- **Integration role:** Binds both elements into one loadable `amrnb` plugin module.
- **Risks:** `ret |= ...` returns success if either registration succeeds; partial registration can still report success.
- **Study notes:** Check whether project convention prefers `&=`/explicit all-success semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/amrnbdec.c`
- **Purpose:** `GstAudioDecoder` implementation for AMR-NB decode using OpenCORE.
- **Important symbols/configuration:**  
  `variant` property (`IF1`/`IF2`), pad caps (`audio/AMR` 8k mono in -> `audio/x-raw S16` 8k mono out), `block_size_if1/if2`, lifecycle (`Decoder_Interface_init/exit`), parse+decode path.
- **Dependencies:** GStreamer audio base classes, `GstAdapter`, OpenCORE `interf_dec`.
- **Integration role:** Consumes framed AMR payloads (typically after `amrparse`) and outputs PCM frames (160 samples).
- **Risks:**  
  Returns `GST_FLOW_EOS` when adapter lacks full frame (could be semantically odd vs “need more data” behavior); no explicit guard for invalid mode values beyond size tables (invalid modes become tiny/zero-sized payload cases); parse state (`sync/eos`) fetched but unused.
- **Study notes:** Frame math is fixed to AMR-NB 20 ms blocks (160 samples, 320-byte PCM output).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/amrnbdec.h`
- **Purpose:** Public/type declarations for decoder element.
- **Important symbols/configuration:** `GstAmrnbDec`, `GstAmrnbVariant` enum (`IF1`,`IF2`), instance fields `handle`, `channels`, `rate`.
- **Dependencies:** `gst/audio/gstaudiodecoder.h`, OpenCORE `interf_dec.h`.
- **Integration role:** Defines ABI surface used by decoder C file and plugin registration.
- **Risks:** Minimal; struct layout is plugin-internal but exposed in header for compilation.
- **Study notes:** Variant enum is also marked plugin API in class init, making it externally visible/introspectable.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/amrnbenc.c`
- **Purpose:** `GstAudioEncoder` implementation for AMR-NB encode using OpenCORE.
- **Important symbols/configuration:**  
  `band-mode` enum property (`MR475`..`MR122`,`MRDTX`), default `MR122`; pad caps (`audio/x-raw S16` 8k mono in -> `audio/AMR` out); fixed frame sizing (160 samples); `Encoder_Interface_*` lifecycle and encode call.
- **Dependencies:** GStreamer audio encoder base class, OpenCORE `interf_enc`.
- **Integration role:** Converts PCM speech frames to AMR-NB payloads; pairs with mux/parser for complete stream formatting.
- **Risks:**  
  Accepts non-8k/non-mono with warning instead of hard failure (quality/compat risk); warning strings mistakenly mention `amrnbdec`; trailing partial frame is dropped on flush (`buffer==NULL` path does not emit remainder).
- **Study notes:** Output buffer preallocates 32 bytes (AMR-NB max frame size), then shrinks to returned `out_size`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/amrnbenc.h`
- **Purpose:** Public/type declarations for encoder element.
- **Important symbols/configuration:** `GstAmrnbEnc` with `handle`, input settings (`channels`,`rate`), `bandmode` (`enum Mode` from OpenCORE).
- **Dependencies:** `gst/audio/gstaudioencoder.h`, OpenCORE `interf_enc.h`.
- **Integration role:** Type contract for encoder implementation and registration.
- **Risks:** `duration` field exists but is not used in shown implementation (possible stale field).
- **Study notes:** `bandmode` directly mirrors external codec enum, reducing translation overhead.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/amrnb/meson.build`
- **Purpose:** Build/install logic for AMR-NB plugin.
- **Important symbols/configuration:**  
  `dependency('opencore-amrnb', version: '>= 0.1.3', required: get_option('amrnb'))`; builds `gstamrnb` library from `amrnb.c/amrnbdec.c/amrnbenc.c`; installs `GstAmrnbEnc.prs`; sets `GST_PRESET_PATH` in devenv.
- **Dependencies:** Meson option `amrnb`, `gstaudio_dep`, OpenCORE AMR-NB dev package.
- **Integration role:** Gates plugin availability on dependency detection and wires docs/preset/runtime dev environment.
- **Risks:** If dependency is not found and option is not hard-required, plugin silently absent from build outputs.
- **Study notes:** `plugin_sources` aggregation indicates these files are also fed into plugin documentation tooling.

