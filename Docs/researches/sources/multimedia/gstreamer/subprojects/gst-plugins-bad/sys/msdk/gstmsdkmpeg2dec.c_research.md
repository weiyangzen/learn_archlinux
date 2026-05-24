# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmpeg2dec.c

Source group: `group-024578-d0c9a6511286`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh265enc.c`
- **Purpose:** Implements `msdkh265enc` (HEVC encoder) on top of `GstMsdkEnc` + Intel MSDK/oneVPL.
- **Important symbols/config:** large property surface (tiles, slice size, tune/low-power, transform-skip, pyramids, min/max QP per frame type, intra-refresh, deblock, pic-timing SEI); SEI insertion helpers for CEA-708 closed captions and HDR metadata; profile/level mapping and src caps construction.
- **Dependencies:** `gstmsdkenc` base helpers, H.265 parser/SEI APIs (`gsth265parser`), MFX plugin loading (`MFX_PLUGINID_HEVCE_HW/SW`), GstVideo caption/HDR caps APIs.
- **Integration role:** wires encoder virtuals (`set_format`, `configure`, `set_src_caps`, reconfig/ROI hooks, pre-push metadata injection) and registers element type.
- **Risks:** profile negotiation and runtime format mapping are complex; low-power/intra-refresh coupling can silently ignore user settings; several MFX-version-gated paths can diverge across SDK versions.
- **Study notes:** compare with `gstmsdkh264enc.c` for shared patterns; trace ROI path through `gst_msdkenc_get_roi_params()` and extra-param injection lifecycle.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh265enc.h`
- **Purpose:** Declares `GstMsdkH265Enc` state and registration API.
- **Important symbols/config:** per-feature fields for HEVC config, MFX ext buffers (tiles, HEVC param, coding option, ROI, HDR SEI structs), parser + cached CC SEI array.
- **Dependencies:** `gstmsdkenc.h`, `gsth265parser.h`, MFX structs.
- **Integration role:** shared state contract for class init/configure/property callbacks in `.c`.
- **Risks:** many mutable fields; consistency depends on property handlers and locking discipline.
- **Study notes:** use as map when auditing which properties end up in `mfxVideoParam` vs extra buffers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmjpegdec.c`
- **Purpose:** Implements `msdkmjpegdec`.
- **Important symbols/config:** `CodecId=MFX_CODEC_JPEG`; hardcoded `InterleavedDec=MFX_SCANTYPE_NONINTERLEAVED` workaround; optional decode error report ext buffer (`MFX_VERSION >= 2006`).
- **Dependencies:** `gstmsdkdec` base, `mfxjpeg.h`, optional pbutils, MFX decode APIs.
- **Integration role:** configures decoder params, exposes optional error-report property, installs caps/templates.
- **Risks:** hardcoded non-interleaved behavior is explicitly a workaround; may hide format-specific issues.
- **Study notes:** check runtime behavior with diverse JPEG chroma/interleave samples against `post_configure` color-format switching.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmjpegdec.h`
- **Purpose:** Minimal type declaration for MJPEG decoder.
- **Important symbols/config:** `GstMsdkMJPEGDec` wraps only `GstMsdkDec base`.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** class/type scaffold used by registration and class init in `.c`.
- **Risks:** no private fields, so all behavior lives in base + callbacks.
- **Study notes:** useful as baseline “thin wrapper” pattern in this subsystem.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmjpegenc.c`
- **Purpose:** Implements `msdkmjpegenc`.
- **Important symbols/config:** only custom property is `quality` (0–100, default 85); config sets JPEG codec, interleaved output, restart interval 0, fixed buffer size.
- **Dependencies:** `gstmsdkenc` base, MFX JPEG headers.
- **Integration role:** lightweight encoder front-end with format support filter and caps exposure (`image/jpeg`).
- **Risks:** few tunables; fixed `BufferSizeInKB` and basic defaults may limit edge-case tuning.
- **Study notes:** compare to richer encoders (H265/VP9) to understand what `gst_msdkenc_install_common_properties()` contributes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmjpegenc.h`
- **Purpose:** Declares MJPEG encoder type/state.
- **Important symbols/config:** adds `guint quality` to `GstMsdkEnc`.
- **Dependencies:** `gstmsdkenc.h`.
- **Integration role:** storage for property and configure path.
- **Risks:** none beyond value validation handled by GParamSpec.
- **Study notes:** tiny state object; good for learning plugin registration flow with minimal complexity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmpeg2dec.c`
- **Purpose:** Implements `msdkmpeg2dec`.
- **Important symbols/config:** sets `CodecId=MFX_CODEC_MPEG2`; exposes deprecated-ish `DecodedOrder` control via `output-order` property.
- **Dependencies:** `gstmsdkdec` base + MFX codec params.
- **Integration role:** MPEG-2 decode specialization with sink caps narrowed to `mpegversion=2, systemstream=false`.
- **Risks:** reliance on deprecated MSDK attribute (`DecodedOrder`) for low-latency behavior.
- **Study notes:** property state checks (`gst_msdkdec_prop_check_state`) are consistent with decoder wrappers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmpeg2dec.h`
- **Purpose:** MPEG-2 decoder type declaration.
- **Important symbols/config:** `output_order` field.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** backs property get/set and configure mapping.
- **Risks:** semantic correctness depends on downstream expectations for decode vs display order.
- **Study notes:** same structural pattern as VC1/VP8/VP9 decoder headers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmpeg2enc.c`
- **Purpose:** Implements `msdkmpeg2enc`.
- **Important symbols/config:** profile negotiation from downstream caps (`high/main/simple`), sets MPEG-2 codec + profile; uses common encoder properties.
- **Dependencies:** `gstmsdkenc` base, MFX MPEG2 profile enums.
- **Integration role:** MPEG-2 encoder specialization and caps emission (`video/mpeg, mpegversion=2`).
- **Risks:** `allowed_caps == template_caps` pointer comparison is fragile (not semantic caps equality); unknown profile path hits `g_assert_not_reached()`.
- **Study notes:** investigate whether pointer-identity check is intentional or legacy bug; compare with H265’s `gst_caps_is_equal()` approach.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkmpeg2enc.h`
- **Purpose:** MPEG-2 encoder type declaration.
- **Important symbols/config:** stores negotiated `profile`.
- **Dependencies:** `gstmsdkenc.h`.
- **Integration role:** profile state handoff between `set_format` and `configure`.
- **Risks:** if profile not set, codec uses default/zero behavior from MSDK.
- **Study notes:** simple header; behavior complexity is in caps negotiation logic in `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvc1dec.c`
- **Purpose:** Implements `msdkvc1dec` (VC1/WMV decode).
- **Important symbols/config:** profile string mapping (`simple/main/advanced`); advanced profile strips first ASF binding byte from `codec_data` and switches decoder to non-packetized input.
- **Dependencies:** `gstmsdkdec` base, adapter path for extra codec bytes, MFX VC1 profiles.
- **Integration role:** bridges container/codec-data quirks into MSDK-friendly bitstream.
- **Risks:** codec-data byte stripping assumes ASF advanced-profile layout; bad upstream data can break decode.
- **Study notes:** preinit rounds frame size to 16x32; inspect matching behavior in MSDK docs for VC1 alignment requirements.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvc1dec.h`
- **Purpose:** VC1 decoder type declaration.
- **Important symbols/config:** `output_order`.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** state container for decode-order property.
- **Risks:** same decode/display ordering caveats as other decoders.
- **Study notes:** structurally identical to MPEG2/VP8/VP9 decoder headers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvp8dec.c`
- **Purpose:** Implements `msdkvp8dec`.
- **Important symbols/config:** loads VP8 HW plugin (`MFX_PLUGINID_VP8D_HW`), sets codec/aligned dimensions, output-order property, PicStruct pre/post init workarounds.
- **Dependencies:** `mfxvp8.h`, MSDK plugin loader, base decoder infrastructure.
- **Integration role:** enables VP8 decode when plugin is available; handles known PicStruct issue.
- **Risks:** no software plugin fallback path here; HW plugin load failure aborts element config.
- **Study notes:** postinit workaround references historical upstream issue; keep when refactoring until runtime behavior is revalidated.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvp8dec.h`
- **Purpose:** VP8 decoder type declaration.
- **Important symbols/config:** `output_order`.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** backing storage for decoder property/state.
- **Risks:** none beyond base decoder semantics.
- **Study notes:** part of consistent per-codec wrapper pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvp9dec.c`
- **Purpose:** Implements `msdkvp9dec`.
- **Important symbols/config:** loads VP9 HW plugin (`MFX_PLUGINID_VP9D_HW`), supports wider output formats (8/10/12-bit variants), sets `force_reset_on_res_change = FALSE`, output-order property.
- **Dependencies:** `gstmsdkdec` base + plugin loader + MFX VP9 support.
- **Integration role:** VP9 decode path with memory-feature-aware caps.
- **Risks:** HW plugin dependency; resolution-change behavior relies on non-reset path correctness.
- **Study notes:** check compatibility between advertised caps and actual runtime format support per platform/driver.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvp9dec.h`
- **Purpose:** VP9 decoder type declaration.
- **Important symbols/config:** `output_order`.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** stores property for configure path.
- **Risks:** minimal.
- **Study notes:** mirror of other decoder headers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvp9enc.c`
- **Purpose:** Implements `msdkvp9enc`.
- **Important symbols/config:** optional HW plugin load (`MFX_PLUGINID_VP9E_HW`), forced `LowPower=ON`, VP9 ext buffer (`mfxExtVP9Param`, IVF headers off), profile selection by input FourCC, QP range 0..255.
- **Dependencies:** `gstmsdkenc` base, DMABuf allocator headers, MFX VP9 plugin/ext params.
- **Integration role:** VP9 encode specialization with common encoder controls + VP9-specific ext param.
- **Risks:** downstream profile parsed in `set_format` but configure recomputes profile from FourCC (possible negotiation mismatch); pointer-equality caps check appears fragile.
- **Study notes:** verify whether `thiz->profile` is intentionally unused in configure or an oversight.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvp9enc.h`
- **Purpose:** VP9 encoder state declaration.
- **Important symbols/config:** `profile` field and `mfxExtVP9Param ext_vp9`.
- **Dependencies:** `gstmsdkenc.h`.
- **Integration role:** state shared across negotiation/configuration.
- **Risks:** stale `profile` if not consumed by configure.
- **Study notes:** useful checkpoint when auditing VP9 profile negotiation buglets.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvpp.c`
- **Purpose:** Core `msdkvpp` video post-processing element (scaling/CSC/deinterlace/rotation/mirroring/denoise/detail/FRC/HDR tone mapping/crop).
- **Important symbols/config:** large property set + flags bitmap; context sharing/cloning logic; sink/src pool creation for VA/D3D11/system memory; async VPP loop with `MFXVideoVPP_RunFrameVPPAsync`; manual timestamp offseting (`PTS_OFFSET`) to avoid shared-surface conflicts; extensive ext-buffer filter setup.
- **Dependencies:** GstBaseTransform, MSDK context/util/caps/allocator helpers, platform-specific VA or D3D11 allocators, MFX VPP APIs.
- **Integration role:** central converter/filter element in msdk pipeline; negotiates memory features (DMABuf/VAMemory/D3D11Memory), manages pools and context coordination with neighboring msdk elements.
- **Risks:** high complexity around surface lifetime/locking and async loop; fallback CPU copy path is expensive; many compile/runtime version gates; property `async-depth` is effectively fixed to 1 by spec range.
- **Study notes:** trace lifecycle in order: `start -> set_caps -> initialize -> propose/decide_allocation -> transform -> stop`; scrutinize locked-surface lists for leak/deadlock scenarios.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvpp.h`
- **Purpose:** Declares `GstMsdkVPP` structure and flags.
- **Important symbols/config:** `GstMsdkVppFlags`, full runtime state (pad infos, buffer pools, context, mfx params/ext buffers, HDR metadata, alloc requests, locked surface lists, version).
- **Dependencies:** `gstmsdkcontext.h`, `msdk-enums.h`, `gstbasetransform`.
- **Integration role:** authoritative state layout used by `gstmsdkvpp.c` and utility helpers.
- **Risks:** broad mutable shared state increases coupling; correctness relies on strict init/reset discipline.
- **Study notes:** start here before reading VPP codepaths; fields map nearly 1:1 to feature blocks in `ensure_filters()` and initialization.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvpputil.c`
- **Purpose:** Utility logic for VPP caps fixating and deinterlace decision.
- **Important symbols/config:** `gst_msdkvpp_is_deinterlace_enabled`; output format fixation with memory-feature awareness (raw/DMABuf/VA/D3D11); DAR/PAR-preserving frame-size fixation; framerate/interlace/multiview/colorimetry propagation.
- **Dependencies:** `gstmsdkvpp.h`, `gstmsdkcaps.h`, DRM/VA or D3D11 helpers.
- **Integration role:** used by `gstmsdkvpp_fixate_caps` to choose stable src caps consistent with sink caps and user props.
- **Risks:** many negotiation branches; integer overflow paths are handled but still sensitive; behavior differs by memory feature and rotation/crop state.
- **Study notes:** this file explains most negotiation behavior that users observe as “msdkvpp chose unexpected output caps”.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkvpputil.h`
- **Purpose:** Public utility declarations for VPP caps fixate + deinterlace checks.
- **Important symbols/config:** `gst_msdkvpp_fixate_srccaps`, `gst_msdkvpp_is_deinterlace_enabled`.
- **Dependencies:** `gstmsdkvpp.h`.
- **Integration role:** small API boundary between main VPP element and utility implementation.
- **Risks:** none significant.
- **Study notes:** use as entry points when tracing negotiation from class callbacks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/meson.build`
- **Purpose:** Build orchestration for `gstmsdk` plugin and codec feature gating.
- **Important symbols/config:** source/header lists; platform split (VA vs D3D11); SDK detection order (`libmfx` then env fallback, then `vpl`); compile checks enabling VP9 dec/enc and AV1 dec/enc; defines like `USE_MSDK_VP9_ENC`.
- **Dependencies:** Meson deps (`gstbase`, `gstvideo`, `gstcodecparsers`, VA/D3D11, libdrm, gudev, mfx/vpl).
- **Integration role:** decides whether plugin builds at all and which codec sources are compiled into final module.
- **Risks:** feature matrix depends on both compile-time headers and runtime SDK versions; env-based fallback paths are fragile in CI/container setups.
- **Study notes:** this is the authoritative place for “why codec X is missing” during builds.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk-enums.c`
- **Purpose:** Registers GObject enum/flags types used by msdk element properties.
- **Important symbols/config:** decoder output order, encoder RC/tuning/transform/intra-refresh enums, VPP deinterlace/scaling/interpolation/FRC enums.
- **Dependencies:** `msdk-enums.h`, MFX constants, GLib type registration.
- **Integration role:** provides property type metadata consumed by `g_param_spec_enum/flags` across enc/dec/vpp elements.
- **Risks:** textual descriptions contain minor typos but semantics rely on numeric constants.
- **Study notes:** useful lookup for exact property string nicknames accepted in gst-launch.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/msdk-enums.h`
- **Purpose:** Enum/typedef declarations and type-function prototypes for msdk properties.
- **Important symbols/config:** custom enums (`GstMskdDecOutputOrder`, `GstMskdVPPDeinterlaceMode`), helper macros (`_MFX_TRELLIS_NONE`, `_MFX_DEINTERLACE_METHOD_NONE`, `_MFX_FRC_ALGORITHM_NONE`), conditional interpolation API.
- **Dependencies:** `msdk.h`, MFX version macros.
- **Integration role:** shared header included by codec/vpp implementations for property typing.
- **Risks:** API surface depends on `MFX_VERSION` guards; mismatched headers can hide properties.
- **Study notes:** pair with `.c` to map numeric MFX values to user-facing property strings.

