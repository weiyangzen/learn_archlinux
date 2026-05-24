# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp9enc.h

Source group: `group-024611-664e073e2860`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp9enc.c`
- **Purpose**: Implements `vavp9enc`/`vavp9lpenc`, a VA-API VP9 hardware encoder element built on `GstVaBaseEnc`.
- **Important symbols/config**:  
  `GstVaVp9Enc`, `GstVaVp9EncFrame`, `GstVaVp9GFGroup`; GOP/Golden-frame pyramid flags (`FRAME_FLAG_*`), RC defaults (`DEFAULT_BASE_QINDEX`, `DEFAULT_LOOP_FILTER_LEVEL`), limits (`MAX_GF_GROUP_SIZE`, `MAX_KEY_FRAME_INTERVAL`), properties (`bitrate`, `rate-control`, `qp`, `ref-frames`, `hierarchical-level`, etc.).
- **Core behavior**:  
  Builds and manages VP9 golden-frame groups with optional backward refs/ALT frames (`_vp9_start_gf_group`, `_set_multi_layer`, push/pop/finish helpers), assigns VP9 ref slots (`_vp9_assign_ref_index`), updates DPB-like ref list, configures VA sequence/picture params, encodes, and emits VP9 super-frames/repeat headers.
- **Dependencies**:  
  GStreamer video encoder base classes, VA helpers (`gstvaencoder`, `gstvabaseenc`, `gstvaprofile`, `gstvapluginutils`), `gstvp9bitwriter`, libva VP9 structs.
- **Integration role**:  
  Registered from `plugin.c` per device/entrypoint; caps negotiation/profile choice is runtime-dependent on downstream caps and VA driver capabilities.
- **Risks / notable points**:  
  `pic_param->ref_flags.bits.ref_frame_ctrl_l0` is assigned twice in `_vp9_fill_frame_param` (likely second write intended for `l1`). Packed VP9 headers are explicitly unsupported (driver must generate headers). Reorder/ref logic is complex and assert-heavy, so edge-case regressions are likely around flush/keyframe boundaries.
- **Study notes**:  
  Focus first on reorder/GF pipeline (`gst_va_vp9_enc_reorder_frame`), then RC normalization (`_vp9_ensure_rate_control`), then output path (`prepare_output` + super-frame assembly).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp9enc.h`
- **Purpose**: Public declaration for VP9 encoder registration entrypoint.
- **Important symbols/config**:  
  `gst_va_vp9_enc_register(plugin, device, sink_caps, src_caps, rank, entrypoint)`.
- **Dependencies**:  
  `gstvadevice.h`, GStreamer plugin/device/caps types.
- **Integration role**:  
  Used by `plugin.c` when VA profile/entrypoint discovery says VP9 encode is available.
- **Risks / study notes**:  
  Thin API surface; behavior is entirely in `gstvavp9enc.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavpp.c`
- **Purpose**: Implements `vapostproc`, a VA-API video postprocessing transform (`GstVaBaseTransform`) for scaling, colorspace conversion, orientation, crop handling, optional HDR tone mapping, and optional color-balance interface.
- **Important symbols/config**:  
  `GstVaVpp`, `op_flags` bitmask (`VPP_CONVERT_*`), passthrough logic, filter rebuild flag, border computation for DAR preservation, caps transform/fixation helpers, color-balance channel mapping.
- **Core behavior**:  
  Dynamically builds VA filter parameter buffers (denoise/sharpen/skintone/color balance/HDR), negotiates/fixates caps with format scoring, adjusts navigation event coordinates for rotation+scaling, controls metadata propagation/dropping based on transformations.
- **Dependencies**:  
  `gstvafilter`, `gstvacaps`, `gstvabasetransform`, VAProc filter APIs, GStreamer video/caps/meta/navigation/color-balance APIs.
- **Integration role**:  
  Registered by `plugin.c` if `VAEntrypointVideoProc` exists; also conditionally registers deinterlace/compositor siblings.
- **Risks / notable points**:  
  Caps fixation and PAR/DAR math paths are intricate (overflow guards exist, but negotiation complexity is high). HDR mapping is disabled when incompatible with format conversion. Pseudo-passthrough path for VA→raw feature-only conversion can be subtle during downstream assumptions.
- **Study notes**:  
  Read in order: passthrough/op_flags model, caps transform/fixate flow, then transform/meta/event paths.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavpp.h`
- **Purpose**: Public declaration for VA postproc element registration.
- **Important symbols/config**:  
  `gst_va_vpp_register(plugin, device, has_colorbalance, rank)`.
- **Dependencies**:  
  `gstvadevice.h`.
- **Integration role**:  
  Called by `plugin.c` after probing VA filter capabilities.
- **Risks / study notes**:  
  Header is minimal; capability decisions happen in `plugin.c`/`gstvavpp.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/meson.build`
- **Purpose**: Build manifest for the VA plugin shared library (`gstva`) and feature gating.
- **Important symbols/config**:  
  Source/header lists; platform split (`gstvadevice_linux.c` vs `gstvadevice_win32.cpp`); feature gates by libva version (`>=1.15` AV1 enc, `>=1.22` H266 dec); compile defs (`LIBVA_DRIVERS_PATH`, `GST_USE_UNSTABLE_API`).
- **Dependencies**:  
  `gstcodecs_dep`, `gstva_dep`, `gstpbutils_dep`, `libm`, optional `gudev-1.0`.
- **Integration role**:  
  Controls which VA elements compile into plugin and what docs/source map is exported via `plugin_sources`.
- **Risks / notable points**:  
  Runtime feature availability is still probed at plugin init; compile-time inclusion does not guarantee runtime registration.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/plugin.c`
- **Purpose**: VA plugin entrypoint and dynamic per-device element registration.
- **Important symbols/config**:  
  `plugin_init`, `plugin_register_elements`, registration dispatch for decoders/encoders/VPP; i965 encode blocklist unless `GST_VA_ALL_DRIVERS`; dependency tracking on `/dev/dri`, env vars, and VA driver path.
- **Core behavior**:  
  Enumerates devices, queries VA profiles/entrypoints, groups profiles by codec, derives caps from profiles, registers only supported elements and entrypoints (`VLD`, `EncSlice`, `EncSliceLP`, `EncPicture`, `VideoProc`).
- **Dependencies**:  
  All codec/postproc register headers plus `gstvadevice`, `gstvafilter`, `gstvacaps`, libva query APIs.
- **Integration role**:  
  Central wiring layer connecting runtime VA capabilities to GStreamer element factory registration.
- **Risks / notable points**:  
  Capability-driven registration means behavior differs by driver/device/environment. Blocklist policy can surprise users if they expect encoder availability on i965 without override.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/vacompat.h`
- **Purpose**: Placeholder compatibility header for VA module (currently empty except GLib decl guards).
- **Important symbols/config**:  
  `G_BEGIN_DECLS` / `G_END_DECLS`.
- **Dependencies**:  
  `glib.h`.
- **Integration role**:  
  Included by VP9 encoder source; likely reserved for cross-version/compat macros.
- **Risks / study notes**:  
  No active logic today; safe to treat as scaffolding.

