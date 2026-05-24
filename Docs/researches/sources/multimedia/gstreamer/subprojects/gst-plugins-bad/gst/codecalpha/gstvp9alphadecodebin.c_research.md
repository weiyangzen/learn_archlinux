# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstvp9alphadecodebin.c

Source group: `group-024443-4dce5009357e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstalphacombine.c`
- **Purpose:** Implements `alphacombine`, a 2-input video element that merges one stream’s luma plane into another stream as alpha, outputting alpha-capable planar formats (`A420/A422/A444/GBRA/AV12` variants).
- **Important symbols/config:**
  - `format_map[]`: core negotiation table mapping `(sink_format, alpha_format) -> src_format`.
  - `SUPPORTED_*_FORMATS` and `SUPPORTED_*_CAPS`: caps surface for sink/alpha/src, including SystemMemory, `GLMemory`, and `VulkanImage`.
  - `GstAlphaCombine` fields: buffer pairing state (`alpha_buffer`, `last_alpha_buffer`), flush/EOS state, format cookies, pad-block probe state.
  - Key functions: `gst_alpha_combine_negotiate`, `gst_alpha_combine_sink_chain`, `gst_alpha_combine_alpha_chain`, flush/event/query handlers.
- **Dependencies:** `gst/video/video.h`, `GstVideoMeta`, caps-features APIs, parent-buffer meta, pad probes, mutex/cond synchronization.
- **Integration role:** Synchronization/merge point used after dual decode branches (main + alpha) to reconstruct a single transparent stream for downstream rendering/composition.
- **Risks:**
  - High concurrency complexity (mutex/cond + flush-stop pad blocking); fragile if event ordering changes.
  - Per-frame `gst_buffer_copy` + appended memory can add overhead.
  - GAP handling requires a prior real alpha frame; initial GAP is fatal by design.
  - `gst_alpha_combine_set_alpha_format()` is declared `gboolean` but returns `GST_FLOW_FLUSHING` in one path (type/semantic mismatch risk).
  - Negotiation is strict on caps features and GL `texture-target`; can reject otherwise decodable cases.
- **Study notes:** Focus on flush-stop coordination (`flush_stops`, `blocked_pad`) and metadata rewriting (`gst_alpha_combine_update_output_meta`) for YV12/A420 plane ordering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstalphacombine.h`
- **Purpose:** Public type declaration for `GstAlphaCombine`.
- **Important symbols/config:** `GST_TYPE_ALPHA_COMBINE`, `G_DECLARE_FINAL_TYPE`, `GST_ELEMENT_REGISTER_DECLARE(alpha_combine)`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Header used by plugin registration and internal code to expose element type/registration hooks.
- **Risks:** None beyond normal ABI/type-macro correctness.
- **Study notes:** Minimal API surface; behavior is entirely in `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstalphadecodebin.c`
- **Purpose:** Abstract bin that constructs the full alpha decode pipeline: `codecalphademux -> multiqueue -> decoder(main/alpha) -> alphacombine`.
- **Important symbols/config:**
  - Private state: `constructed`, `missing_element`.
  - `klass->decoder_name`: subclass-provided decoder factory (`vp8dec`/`vp9dec`).
  - In `constructed()`: creates two decoder instances, disables `qos` on both, sets `multiqueue` to `max-size-buffers=1`.
  - `gst_alpha_decode_bin_open()` on `NULL->READY`: posts missing-element message or error if construction failed.
- **Dependencies:** `gst/pbutils/pbutils.h` (missing-element messaging), core bin/ghost-pad APIs, internal `codecalphademux` and `alphacombine` elements.
- **Integration role:** Reusable base for codec-specific alpha wrappers so playbin/autoplugging can treat alpha decode as one decoder element.
- **Risks:**
  - Link operations are not checked for failure; partial construction may silently fail until state change.
  - Parent `constructed` is only called on cleanup path, not obvious on success path.
  - Hard dependency on decoder `qos` property.
- **Study notes:** Subclasses only provide sink caps + decoder factory name; pipeline topology is centralized here.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstalphadecodebin.h`
- **Purpose:** Declares derivable abstract base class `GstAlphaDecodeBin`.
- **Important symbols/config:**
  - `GST_ALPHA_DECODE_BIN_RANK_OFFSET 10` and rationale comments for wrapper rank behavior.
  - `GstAlphaDecodeBinClass` with `const gchar *decoder_name`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Contract for VP8/VP9 wrapper subclasses.
- **Risks:** Rank strategy is heuristic; may interact unpredictably with external plugin ranking choices.
- **Study notes:** Class field `decoder_name` is the only subclass-required behavior hook.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstcodecalphademux.c`
- **Purpose:** Splits a single coded stream carrying `GstVideoCodecAlphaMeta` into two output streams (`src` main, `alpha` auxiliary).
- **Important symbols/config:**
  - `gst_codec_alpha_demux_chain()`: pushes main buffer, then pushes alpha meta buffer or emits `GAP` event.
  - `gst_codec_alpha_demux_transform_caps*()`: toggles `codec-alpha` caps field (`TRUE` downstream-facing, `FALSE` upstream-facing queries/events).
  - `GstFlowCombiner`: combines flow returns from both output pads.
- **Dependencies:** `gst/video/video.h` (alpha meta), `gst/base/gstflowcombiner.h`, pad query/event APIs.
- **Integration role:** Front-end splitter feeding dual decoder branches in `GstAlphaDecodeBin`.
- **Risks:**
  - Serialized push order (main then alpha) can amplify branch backpressure coupling.
  - Missing alpha emits GAP; downstream behavior depends on robust GAP handling.
  - Caps rewriting assumes `codec-alpha` field semantics are understood by connected elements.
- **Study notes:** Good example of bidirectional caps transformation (query path vs event path) around a synthetic stream split.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstcodecalphademux.h`
- **Purpose:** Public type declaration for `GstCodecAlphaDemux`.
- **Important symbols/config:** `GST_TYPE_CODEC_ALPHA_DEMUX`, final type macro, register declaration.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Exposes demux element to plugin registration and external use.
- **Risks:** None significant in header itself.
- **Study notes:** API is intentionally small; operational logic is internal.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstplugin.c`
- **Purpose:** Plugin entrypoint registering codecalpha elements.
- **Important symbols/config:**
  - Registers: `codecalphademux`, `alphacombine`, `vp8alphadecodebin`, `vp9alphadecodebin`.
  - `GST_PLUGIN_DEFINE` metadata: plugin name `codecalpha`, description, license/package fields.
- **Dependencies:** GStreamer plugin API, all local element headers.
- **Integration role:** Single load unit enabling automatic discovery/autoplug of alpha-capable decoder wrappers.
- **Risks:**
  - `plugin_init()` uses `ret |= ...`; it can return success if at least one registration succeeds, even if others fail (partial plugin availability risk).
  - Local `RANK_OFFSET` macro is defined but unused.
- **Study notes:** Check runtime registry output if debugging missing wrappers; partial registration is possible.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstvp8alphadecodebin.c`
- **Purpose:** Concrete wrapper bin for VP8 alpha streams using dual `vp8dec` via base class.
- **Important symbols/config:**
  - Sink caps: `video/x-vp8, codec-alpha=true`.
  - Class init sets `decoder_name = "vp8dec"`.
  - Element rank: `GST_RANK_PRIMARY + GST_ALPHA_DECODE_BIN_RANK_OFFSET`.
- **Dependencies:** `gstalphadecodebin.h`.
- **Integration role:** Autoplug target that replaces/augments normal VP8 decode path when codec-alpha streams are present.
- **Risks:** Availability tied to `vp8dec` factory presence/behavior.
- **Study notes:** Thin adapter; all graph construction and runtime logic stays in abstract base.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstvp8alphadecodebin.h`
- **Purpose:** Public declaration for VP8 alpha decode wrapper type.
- **Important symbols/config:** type macro, final type declaration, element register declaration.
- **Dependencies:** base class header.
- **Integration role:** Enables registration and external type use.
- **Risks:** None significant in header.
- **Study notes:** Mirrors VP9 header pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstvp9alphadecodebin.c`
- **Purpose:** Concrete wrapper bin for VP9 alpha streams using dual `vp9dec`.
- **Important symbols/config:**
  - Sink caps: `video/x-vp9, codec-alpha=true, alignment=super-frame`.
  - Class init sets `decoder_name = "vp9dec"`.
  - Rank: `PRIMARY + offset` like VP8 variant.
- **Dependencies:** `gstalphadecodebin.h`.
- **Integration role:** VP9-specific autoplug wrapper for alpha-coded streams.
- **Risks:** Strict caps include `alignment=super-frame`; non-matching upstream caps could prevent autoplug even if bitstream is effectively compatible.
- **Study notes:** Behavior parity with VP8 wrapper except sink caps constraints.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/gstvp9alphadecodebin.h`
- **Purpose:** Public declaration for VP9 alpha decode wrapper type.
- **Important symbols/config:** type macro, final type declaration, register declaration.
- **Dependencies:** base class header.
- **Integration role:** Registration/type exposure.
- **Risks:** None significant in header.
- **Study notes:** Minimal declaration-only file.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/codecalpha/meson.build`
- **Purpose:** Build script for `gstcodecalpha` plugin and doc source registration.
- **Important symbols/config:**
  - `codecalpha_sources` / `codecalpha_headers`.
  - `plugin_sources += { 'codecalpha': pathsep.join(doc_sources) }` for doc tooling integration.
  - Feature gate: `if get_option('codecalpha').disabled() subdir_done()`.
  - Library target `gstcodecalpha` with deps `[gstvideo_dep, gstpbutils_dep]`.
- **Dependencies:** GStreamer bad-plugin build args/includes, video + pbutils libs.
- **Integration role:** Controls whether and how codecalpha is compiled/installed into plugin dir.
- **Risks:** Build disabled by feature option silently removes runtime capability; downstream tests should assert plugin presence when required.
- **Study notes:** Dependency choice matches implementation needs (`video` for meta/formats, `pbutils` for missing-element messaging).

