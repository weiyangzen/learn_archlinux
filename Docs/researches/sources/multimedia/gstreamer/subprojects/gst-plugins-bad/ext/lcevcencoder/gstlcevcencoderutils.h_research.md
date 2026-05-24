# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcencoder/gstlcevcencoderutils.h

Source group: `group-024281-6b047d119a17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `README.md`
- **Purpose:** Manual build/run guide for enabling `lcevcencoder` in `gst-plugins-bad` using V-Nova’s prebuilt LCEVC Encoder SDK.
- **Important config:** Requires manual install of headers/libs, manual `lcevc_eil.pc`, Meson flag `-Dgst-plugins-bad:lcevcencoder=enabled`, and `--pkg-config-path` pointing to SDK pkgconfig.
- **Dependencies:** External proprietary/prebuilt `lcevc_eil` SDK; GStreamer build tooling (`meson`, `ninja`).
- **Integration role:** Documents how plugin becomes discoverable by Meson and how to validate via `gst-launch-1.0` H.264 pipeline.
- **Risks:** Manual `.pc` creation is error-prone (version/libdir mismatches); docs assume Linux paths and specific distro artifacts; typos (`GStreaner`) may mislead.
- **Study notes:** Confirm whether current CI/build scripts automate this now; compare with Meson option docs in parent project.

### `gstlcevcencoder.c`
- **Purpose:** Core abstract `GstVideoEncoder` implementation wrapping V-Nova EIL runtime and shared logic for H.264/H.265/H.266 subclasses.
- **Important symbols/config:**
  - `GstEILContext` refcounted wrapper over `EILContext`.
  - Properties: `plugin-name`, `plugin-props`, `bitrate`, `sei-lcevc`, `gop-length`, `debug`.
  - Lifecycle: `start/stop`, `set_format`, `handle_frame`, `sink_event`.
  - Callback path: `EIL_SetOnEncodedCallback` -> `on_encoded_output`.
  - JSON property builder: `build_json_props`.
- **Dependencies:** `lcevc_eil.h`, `gstvideoencoder`, `gstlcevcmeta` (codecparsers), local utils for color/picture mapping.
- **Integration role:** Converts GStreamer video frames to `EILPicture`, drives EIL encode, wraps output into Gst buffers, attaches LCEVC side data as SEI or `GstMeta`, sets output state/caps via subclass hooks.
- **Risks:**
  - `build_json_props` uses `strtok` on `priv->plugin_props` (mutates instance property string).
  - `try_parse_number` trailing-space logic advances `value` instead of `endptr` (parsing bug).
  - `gst_lcevc_encoder_handle_frame` unmaps even on map failure path.
  - Minimal validation for `output->user_data`/callback assumptions.
  - Latency math assumes valid FPS numerator/denominator.
- **Study notes:** Highest-value audit target is property parsing and frame/error lifecycle correctness under malformed input and EOS/flush edge cases.

### `gstlcevcencoder.h`
- **Purpose:** Public/derivable base class contract for LCEVC encoders.
- **Important symbols/config:** `GstLcevcEncoder` derivable type; subclass vfuncs `get_eil_plugin_name` and `get_output_caps`.
- **Dependencies:** `gst/gst.h`, `gst/video/gstvideoencoder.h`.
- **Integration role:** Defines extension points used by codec-specific child elements.
- **Risks:** Subclasses must implement expected hooks; missing hooks lead to runtime init failure.
- **Study notes:** Keep this API stable if external plugins subclass it.

### `gstlcevcencoderutils.c`
- **Purpose:** Utility mappings from GStreamer frame format/layout to EIL types and picture structs.
- **Important symbols/config:**
  - `gst_lcevc_encoder_utils_get_color_format`.
  - `gst_lcevc_encoder_utils_init_eil_picture`.
- **Dependencies:** GStreamer video frame API, `lcevc_eil` enums/structs.
- **Integration role:** Isolates format/plane conversion details from encoder core.
- **Risks:** Unsupported formats return `-1`; caller must guarantee caps prevent invalid format flow. Uses `frame->info.ABI.abi.field_order`, so ABI-sensitive access should track upstream API stability.
- **Study notes:** Validate all advertised caps formats map correctly to EIL expectations (bit depth/chroma packing).

### `gstlcevcencoderutils.h`
- **Purpose:** Utility API and supported-format declaration shared by encoder sources.
- **Important symbols/config:** `GST_LCEVC_ENCODER_UTILS_SUPPORTED_FORMATS` caps fragment; function prototypes for color/picture conversion.
- **Dependencies:** GStreamer core/video headers + `lcevc_eil.h`.
- **Integration role:** Single source of truth for sink-format support and helper contracts.
- **Risks:** Format list and implementation mapping can drift if not updated together.
- **Study notes:** Treat macro list as compatibility surface for negotiation/caps tests.

### `gstlcevch264enc.c`
- **Purpose:** Concrete H.264 LCEVC element wiring base class to EIL plugin name `"x264"` and H.264 src caps.
- **Important symbols/config:** `GST_LCEVC_H264_ENC_CAPS`; element registration `lcevch264enc`; vfunc bindings for plugin name/output caps.
- **Dependencies:** Base class `GstLcevcEncoder`, GStreamer element registration.
- **Integration role:** Exposes user-facing `lcevch264enc` element.
- **Risks:** Hardcoded plugin name assumes EIL has matching backend; capability mismatch appears at runtime init.
- **Study notes:** Verify caps (`byte-stream`, `au`, `lcevc=true`) align with downstream muxers/parsers used in examples.

### `gstlcevch264enc.h`
- **Purpose:** Type declaration and registration declaration for H.264 element.
- **Important symbols/config:** `GST_TYPE_LCEVC_H264_ENC`, `G_DECLARE_FINAL_TYPE`, `GST_ELEMENT_REGISTER_DECLARE`.
- **Dependencies:** Base encoder header.
- **Integration role:** Enables plugin/module compilation and symbol visibility.
- **Risks:** Low; mostly boilerplate.
- **Study notes:** None beyond consistency with `.c` registration name.

### `gstlcevch265enc.c`
- **Purpose:** Concrete H.265/HEVC LCEVC element using EIL plugin `"x265"`.
- **Important symbols/config:** `GST_LCEVC_H265_ENC_CAPS`; element `lcevch265enc`; subclass vfunc hookups.
- **Dependencies:** Base class + GStreamer registration.
- **Integration role:** Parallel codec-specific wrapper for HEVC output.
- **Risks:** Same hardcoded-backend runtime dependency risk as H.264 variant.
- **Study notes:** Check environment ships the corresponding EIL plugin and that downstream expects `video/x-h265` byte-stream/AU.

### `gstlcevch265enc.h`
- **Purpose:** Type/registration declarations for H.265 element.
- **Important symbols/config:** `GST_TYPE_LCEVC_H265_ENC`, final type macros.
- **Dependencies:** Base encoder header.
- **Integration role:** Header companion for HEVC element.
- **Risks:** Low boilerplate.
- **Study notes:** Keep naming aligned with plugin factory string `lcevch265enc`.

### `gstlcevch266enc.c`
- **Purpose:** Concrete H.266/VVC LCEVC element mapping to EIL plugin `"vvenc"`.
- **Important symbols/config:** `GST_LCEVC_H266_ENC_CAPS`; element `lcevch266enc`; vfunc hookups.
- **Dependencies:** Base class + GStreamer registration.
- **Integration role:** Adds VVC output variant within same shared encoding framework.
- **Risks:** Backend availability risk is higher (VVC ecosystems are less ubiquitous); caps negotiation compatibility may vary across downstream elements.
- **Study notes:** Validate end-to-end pipeline support for `video/x-h266` in target distro/plugin sets.

### `gstlcevch266enc.h`
- **Purpose:** Type/registration declarations for H.266 element.
- **Important symbols/config:** `GST_TYPE_LCEVC_H266_ENC`, final type declaration macros.
- **Dependencies:** Base encoder header.
- **Integration role:** Header companion for VVC element.
- **Risks:** Low.
- **Study notes:** Ensure plugin scanner exports the same factory name used in registration.

### `meson.build`
- **Purpose:** Build-system integration for the `lcevcencoder` plugin library.
- **Important symbols/config:**
  - Source/header lists for docs/plugin metadata.
  - `dependency('lcevc_eil', required: get_option('lcevcencoder'))`.
  - Conditional library build only when dependency is found.
- **Dependencies:** `gstvideo_dep`, `gstcodecparsers_dep`, external `lcevc_eil_dep`.
- **Integration role:** Gates compilation/install of `gstlcevcencoder` and registers plugin sources for documentation tooling.
- **Risks:** If option is enabled but pkg-config metadata is wrong/missing, feature disappears or build fails depending on option strictness.
- **Study notes:** Cross-check parent Meson option defaults and feature-summary output to avoid silent non-build in packagers’ environments.

### `plugin.c`
- **Purpose:** GStreamer plugin entrypoint that registers three encoder elements.
- **Important symbols/config:** `plugin_init`, `GST_ELEMENT_REGISTER(...)` for `lcevch264enc`, `lcevch265enc`, `lcevch266enc`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer plugin API and codec-specific headers.
- **Integration role:** Single shared `.so` plugin exposing multiple element factories.
- **Risks:** Uses `ret |= ...`; plugin can still report success if at least one registration succeeds, potentially masking partial registration failures.
- **Study notes:** If strict behavior desired, switch to explicit per-element checks and structured error logging.

