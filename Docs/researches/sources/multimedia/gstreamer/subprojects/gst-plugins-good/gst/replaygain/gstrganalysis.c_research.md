# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrganalysis.c

Source group: `group-025006-49b0736a4044`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrganalysis.c`
- **Purpose:** `rganalysis` `GstBaseTransform` element; pass-through audio analyzer that computes ReplayGain tags (`track` and optionally `album`) and emits them at EOS.
- **Important symbols/config:** `PROP_NUM_TRACKS`, `PROP_FORCED`, `PROP_REFERENCE_LEVEL`, `PROP_MESSAGE`; `REPLAY_GAIN_CAPS` restricts to `F32`/`S16`, mono or stereo (`channel-mask 0x3` for stereo), sample rates 8k..48k; function pointer `filter->analyze` selected by caps.
- **Dependencies:** GStreamer core/base/audio APIs plus internal `rganalysis.h` API and `RG_REFERENCE_LEVEL` from `replaygain.h`.
- **Integration role:** Consumes raw PCM, forwards unchanged buffers/events, inspects incoming tags to optionally skip recomputation, posts result tag event downstream and optional progress element messages (`"rganalysis"` struct with timestamp/duration/rglevel).
- **Risks:** EOS-only tag emission means muxers often cannot persist tags; album-skip/tag-state logic is complex (`ignore_tags`/`skip`) and easy to misuse; `FIXME` notes unresolved global-vs-stream tag handling; album aggregation state is lost on READY/NULL transitions unless caller manages state carefully.
- **Study notes:** `gst_rg_analysis_handle_eos()` is the lifecycle center; `reference-level` adjustment is applied just before publishing tags.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrganalysis.h`
- **Purpose:** Public/private struct definition for `GstRgAnalysis`.
- **Important symbols/config:** `GstRgAnalysis` stores `RgAnalysisCtx *ctx`, analysis function pointer, sample `depth`, user properties, and skip/tag state flags.
- **Dependencies:** `gstbasetransform.h` and local `rganalysis.h`.
- **Integration role:** Bridges element layer to algorithm context.
- **Risks:** State fields are mutable across streaming/property paths; correctness depends on disciplined state transitions.
- **Study notes:** Useful map of all runtime flags used by `gstrganalysis.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrglimiter.c`
- **Purpose:** `rglimiter` element; in-place hard limiter with soft-knee behavior around `-6 dB`.
- **Important symbols/config:** `enabled` property toggles passthrough; constants `THRES=0.5`, `COMPL=0.5`; only accepts `audio/x-raw` `F32`.
- **Dependencies:** GStreamer base transform + `math.h` (`tanhf`).
- **Integration role:** Typically placed after `rgvolume` when headroom/preamp can push peaks above full-scale.
- **Risks:** Buffer is mapped with `GST_MAP_READ` but samples are modified in place, which is a memory-access contract issue (should be write/readwrite map).
- **Study notes:** Algorithm is intentionally simple sample-wise limiting, no look-ahead or release envelope.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrglimiter.h`
- **Purpose:** Type declarations for `GstRgLimiter`.
- **Important symbols/config:** Single runtime field `enabled`; standard GObject type/check macros; `GST_ELEMENT_REGISTER_DECLARE (rglimiter)`.
- **Dependencies:** GStreamer core/base headers.
- **Integration role:** Header used by plugin registration and element implementation.
- **Risks:** None beyond usual ABI coupling to struct layout.
- **Study notes:** Confirms limiter has minimal state.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrgvolume.c`
- **Purpose:** `rgvolume` bin element that interprets ReplayGain/R128 tags and applies gain through an internal `volume` element.
- **Important symbols/config:** Properties `album-mode`, `headroom`, `pre-amp`, `fallback-gain`, read-only `target-gain`/`result-gain`; `DB_TO_LINEAR`/`LINEAR_TO_DB`; tag handling prioritizes `*_R128` gains over ReplayGain gains.
- **Dependencies:** GStreamer core/pbutils/audio, `math.h`, internal `replaygain.h`.
- **Integration role:** Playback-time gain controller; consumes gain/peak/reference tags, strips handled tags from downstream event, sets child `volume` value; resets on EOS and READY->PAUSED.
- **Risks:** Requires `volume` plugin at init or state change fails; handled tags are removed from forwarded tag events (downstream components won’t see them); no explicit locking around mutable gain state (assumes serialized event/property usage).
- **Study notes:** Key behavior is clipping prevention: if `peak + gain > headroom`, `result-gain` is reduced; LUFS-style negative reference levels intentionally skip dBSPL compensation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/gstrgvolume.h`
- **Purpose:** Type/struct definition for `GstRgVolume`.
- **Important symbols/config:** Stores internal `volume_element`, `max_volume`, user properties, parsed track/album gain+peak values, presence flags, and current reference level.
- **Dependencies:** GStreamer core only (it is a `GstBin` wrapper).
- **Integration role:** Data model backing gain decision logic in `gstrgvolume.c`.
- **Risks:** Internal state persistence across streams must be reset correctly (handled via `gst_rg_volume_reset` calls).
- **Study notes:** Field layout mirrors decision tree in `gst_rg_volume_determine_gain()`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/meson.build`
- **Purpose:** Build wiring for replaygain plugin library.
- **Important symbols/config:** `replaygain_sources`/`replaygain_headers`; feature gate `get_option('replaygain').disabled()`; builds `library('gstreplaygain', ...)`.
- **Dependencies:** Links against `gst`, `gstbase`, `gstpbutils`, `gstaudio`, and `libm`.
- **Integration role:** Registers replaygain docs sources into `plugin_sources`; installs plugin to `plugins_install_dir`.
- **Risks:** Feature option can silently exclude plugin if disabled.
- **Study notes:** Good single point to confirm module composition and link deps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/replaygain.c`
- **Purpose:** Plugin entrypoint registering all replaygain elements.
- **Important symbols/config:** `plugin_init()` calls `GST_ELEMENT_REGISTER` for `rganalysis`, `rglimiter`, `rgvolume`; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer plugin API and the three element headers.
- **Integration role:** Exposes replaygain functionality as one plugin module.
- **Risks:** `ret |= ...` means success if any registration succeeds, not necessarily all; partial registration could go unnoticed.
- **Study notes:** Minimal glue layer; behavior mostly determined by registration macro semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/replaygain.h`
- **Purpose:** Shared constant definition for ReplayGain reference level.
- **Important symbols/config:** `#define RG_REFERENCE_LEVEL 89.`
- **Dependencies:** GLib/GStreamer macro guards only.
- **Integration role:** Aligns analyzer and volume elements on default reference dBSPL.
- **Risks:** Changing this constant affects compatibility with existing tagged media unless compensated.
- **Study notes:** Comments document historical 83 dB vs de-facto 89 dB shift.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/rganalysis.c`
- **Purpose:** Core ReplayGain DSP/statistics engine used by `rganalysis` element.
- **Important symbols/config:** Filter orders (`YULE_ORDER=10`, `BUTTER_ORDER=2`), window (`50 ms`), percentile (`95%`), histogram resolution (`100 steps/dB`), calibration `PINK_REF=64.82`; sample-rate-specific IIR coefficient tables for 8k..48k.
- **Dependencies:** `glib`, `gst` time helpers, `math`, `string`; exposed via `rganalysis.h`.
- **Integration role:** Converts PCM to weighted loudness histogram + peak, computes track and album gain/peak, supports per-window callback for silence/progress messaging.
- **Risks:** Results unavailable for very short audio (< one 50ms window); unsupported rates fail setup; mono path intentionally duplicates work (noted FIXME performance cost); API assumes silence-detection callback initialized before window reporting.
- **Study notes:** Processing pipeline is: format conversion -> Yule+Butter filtering -> window RMS histogram -> percentile-based gain extraction; album result is accumulator merge across tracks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/replaygain/rganalysis.h`
- **Purpose:** Public API for ReplayGain analysis context.
- **Important symbols/config:** `RgAnalysisCtx` opaque type; sample-rate config, per-format analyze functions, generic analyze path, track/album result retrieval, reset/destroy, silence-detection hooks.
- **Dependencies:** `glib.h`, `gst/gst.h`.
- **Integration role:** Contract consumed by `gstrganalysis.c` (and any external caller wanting raw algorithm access).
- **Risks:** Caller must obey preconditions (sample rate set, valid depth/size alignment, callback init expectations).
- **Study notes:** API design cleanly separates stream analysis, per-track finalization, and album aggregation lifecycle.

