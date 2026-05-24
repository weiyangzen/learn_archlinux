# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/x265/gstx265enc.h

Source group: `group-024360-0217746cfa6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/x265/gstx265enc.c`

- **Purpose**: Implements `x265enc`, a `GstVideoEncoder` element that encodes `video/x-raw` to `video/x-h265` (byte-stream, AU-aligned) using libx265.
- **Key symbols and flow**:
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE(...)`, `GST_ELEMENT_REGISTER_DEFINE_CUSTOM(x265enc, ...)`, `GST_PLUGIN_DEFINE(...)`.
  - Lifecycle: `start/stop/flush/finalize`, with explicit encoder close/reopen and pending-frame cleanup.
  - Negotiation: `gst_x265_enc_sink_getcaps`, `gst_x265_enc_set_format`, `gst_x265_enc_set_src_caps`.
  - Encoding path: `gst_x265_enc_handle_frame` -> `gst_x265_enc_encode_frame` -> `gst_video_encoder_finish_frame`.
  - Header/profile handling: `gst_x265_enc_get_header_buffer`, `gst_x265_enc_set_level_tier_and_profile`.
  - Reconfig model: property changes set `reconfig=TRUE`; next encode rebuilds encoder (no in-place x265 reconfig).
- **Important configuration/properties**:
  - `bitrate` (ABR), `qp` (CQP when not `-1`), `speed-preset`, `tune`, `log-level`, `key-int-max`, `option-string`.
  - Dynamic profile/chroma/bit-depth capability shaping from downstream `profile` caps and available x265 API vtables (`8/10/12-bit`).
- **Dependencies**:
  - GStreamer core/video/pbutils APIs, especially `GstVideoEncoder`, caps negotiation, codec utils.
  - libx265 C API (`x265_api`, `x265_param`, `encoder_open/encode/headers/...`).
- **Integration role**:
  - Bridge between GStreamer negotiation/timestamp/frame lifecycle and x265’s encoder API.
  - Emits encoder tags (`GST_TAG_ENCODER`, bitrate tags), sets latency from x265 internals (`bframes`, lookahead, threads).
- **Risks / caveats**:
  - Reconfiguration is disruptive (full encoder restart), which can affect continuity/latency during PLAYING.
  - `option-string` parse failures hard-fail encoder init.
  - Caps/profile negotiation is permissive (can downgrade profile subset), which may surprise strict downstream expectations.
  - Header extraction assumes VPS/SPS/PPS presence and specific ordering assumptions around usable NALs.
- **Study notes**:
  - Compare behavior with `x264enc` for parity on reconfigure semantics and caps/profile downgrade behavior.
  - Verify DTS/PTS handling under B-frames and live pipelines (`min_pts`, `dts_offset`) in end-to-end tests.
  - Check HDR metadata path guarded by `X265_BUILD` for ABI/version-specific behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/x265/gstx265enc.h`

- **Purpose**: Public/compile-time declaration of `GstX265Enc` type and instance/class structs for the plugin implementation.
- **Important symbols**:
  - GObject/GStreamer macros: `GST_TYPE_X265_ENC`, cast/check helpers.
  - Struct fields include encoder handle (`x265enc`), params/state (`x265param`, `input_state`, `peer_profiles`), runtime flags (`reconfig`, `push_header`), and user-config properties.
  - Registration hook: `GST_ELEMENT_REGISTER_DECLARE(x265enc)`.
- **Dependencies**:
  - `gst/gst.h`, `gst/video/gstvideoencoder.h`, `x265.h`.
- **Integration role**:
  - Defines the data contract used by `gstx265enc.c` for lifecycle, negotiation, and encode operations.
- **Risks / caveats**:
  - Struct layout is exposed in header; field changes are ABI-sensitive for plugin/module build compatibility.
  - “private” fields are only conventionally private; downstream direct access would be fragile.
- **Study notes**:
  - Confirm whether this header is installed/exported or only internal to plugin build; ABI implications differ.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/x265/meson.build`

- **Purpose**: Meson build definition for optional `gstx265` plugin.
- **Important configuration**:
  - `x265` option is GPL-gated (`-Dgpl=enabled` required when explicitly enabling plugin).
  - `dependency('x265', required: x265_opt)` controls build presence.
  - Builds shared plugin library `gstx265` when dependency is found.
- **Dependencies**:
  - Build deps: `gstpbutils_dep`, `gstvideo_dep`, `x265_dep`.
  - Compiler flags include `gst_plugins_bad_args` plus supported `-Wno-undef`.
- **Integration role**:
  - Adds `gstx265` to plugin set and install path; also contributes source/header paths for plugin/docs metadata aggregation.
- **Risks / caveats**:
  - If `x265_dep` is not found and not required, plugin is silently skipped (feature availability depends on environment).
  - GPL gating can block expected builds if project options are inconsistent.
- **Study notes**:
  - For reproducible builds, document explicit Meson flags (`-Dx265=enabled -Dgpl=enabled`) in project build docs.

