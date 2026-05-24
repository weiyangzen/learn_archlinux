# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamcsurfacetexture-jni.c

Source group: `group-024528-ed2d08e62a79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamc-codec-jni.c`
- **Purpose:** JNI-backed `GstAmcCodec` implementation around `android.media.MediaCodec`, including lifecycle, buffer I/O, format negotiation, surface wiring, and runtime encoder controls.
- **Important symbols/config:** `_GstAmcCodec`; cached JNI tables (`media_codec`, `media_codec_buffer_info`, `bundle_class`, `java_nio_buffer`); parameter keys `request-sync` and `video-bitrate`; `gst_amc_codec_jni_vtable`.
- **Dependencies:** `gstjniutils` helpers for JNI calls/error mapping/ref mgmt; internal `RealBuffer` type; `GstAmcSurface`/`GstAmcSurfaceTextureJNI`; `gstamc-constants.h` return codes.
- **Integration role:** Provides concrete codec backend selected by `gst_amc_static_init()`, exposing unified vtable used by higher AMC abstraction.
- **Risks:** API-fragmentation paths (`getInputBuffer`/`getOutputBuffer` vs legacy arrays) are complex; recursive re-dequeue on `INFO_OUTPUT_BUFFERS_CHANGED` depends on wrapper correctness; heavy reliance on direct buffers/global refs requires strict lifecycle discipline.
- **Study notes:** Good example of compatibility layering (optional methods via `ExceptionClear`), plus encoder runtime controls via `setParameters(Bundle)` for API>=19.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamc-codeclist-jni.c`
- **Purpose:** Enumerates codecs and capabilities from `MediaCodecList`/`MediaCodecInfo`, including types, color formats, profile-levels, and video ranges.
- **Important symbols/config:** Opaque handles (`GstAmcCodecInfoHandle`, `GstAmcCodecCapabilitiesHandle`, `GstAmcVideoCapabilitiesHandle`); cached class/method tables; API-gated `isHardwareAccelerated` (API>=29).
- **Dependencies:** JNI utility wrappers; Android classes `MediaCodecList`, `MediaCodecInfo`, `CodecCapabilities`, `VideoCapabilities`, `Range`, `Integer`.
- **Integration role:** Discovery phase backend feeding codec selection/feature filtering before codec creation.
- **Risks:** Likely typo bug in init check after fetching `getCodecInfoAt` (`if (!media_codeclist.get_codec_count)` instead of checking `get_codec_info_at`); potential local-ref leakage in range helper (`lower`/`upper` not explicitly released).
- **Study notes:** Range extraction intentionally intersects defaults with platform-reported bounds, avoiding over-trusting device reports.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamc-format-jni.c`
- **Purpose:** JNI-backed `GstAmcFormat` wrapper for `android.media.MediaFormat` construction and key-value access (int/float/string/bytebuffer).
- **Important symbols/config:** cached `media_format` methods; constructors for audio/video format; `gst_amc_format_jni_vtable`.
- **Dependencies:** JNI helper layer, `RealBuffer` + buffer position/limit helper from internal header.
- **Integration role:** Format marshalling between GStreamer-side codec config and Java `MediaFormat` expected by `MediaCodec.configure`.
- **Risks:** `get_buffer` uses `limit` as copy length from `data + position` (appears to ignore `limit - position`, potential overread/corrupt sizing); `set_buffer` explicitly documents lifetime hazard (`NewDirectByteBuffer` points to caller memory that must outlive codec use).
- **Study notes:** String/key conversion on each call is simple but hot-path callers should avoid repeated set/get churn where possible.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamc-internal-jni.h`
- **Purpose:** Internal JNI bridge types shared across JNI implementation files.
- **Important symbols/config:** `_GstAmcFormat` stores global `jobject`; `RealBuffer` couples raw pointer/size with global Java buffer ref; declaration of `gst_amc_buffer_get_position_and_limit`.
- **Dependencies:** Public AMC codec/format headers; JNI types.
- **Integration role:** Common ABI contract enabling codec/format modules to pass direct buffers consistently.
- **Risks:** `RealBuffer` contains raw pointer with implicit validity tied to Java object and codec state; misuse can produce stale pointers.
- **Study notes:** This header is central to understanding buffer ownership semantics across files.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamc-jni.c`
- **Purpose:** Backend selector and static initializer for AMC implementation (JNI vs NDK when compiled with `HAVE_NDKMEDIA`).
- **Important symbols/config:** `GST_AMC_PREFERED_IMPL` env override (`ndk`/`jni`); `should_prefer_ndk()` API-level heuristic (prefer NDK at >=26, keep JNI for 21–25 due to `setParameters` feature gap).
- **Dependencies:** JNI codec/format/codeclist/surface-texture init functions; optional NDK backend init and vtables.
- **Integration role:** Single entry-point wiring global `gst_amc_format_vtable`/`gst_amc_codec_vtable`.
- **Risks:** Misspelled env var name (`PREFERED`) is part of interface now; changing it would be compatibility-sensitive.
- **Study notes:** Clear example of feature-driven backend selection, not just newest API preference.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamc-jni.h`
- **Purpose:** Public JNI-backend declarations: vtables and per-module static init entry points.
- **Important symbols/config:** `extern` vtables for codec/format JNI; init prototypes.
- **Dependencies:** GLib + AMC public codec/format headers.
- **Integration role:** Glue header used by orchestrator (`gstamc-jni.c`) and possibly other JNI-side modules.
- **Risks:** Minimal; mostly declaration synchronization risk if signatures drift.
- **Study notes:** Small but critical to keep backend swap compile-time clean.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamcsurface.c`
- **Purpose:** `GObject` wrapper for `android.view.Surface`, created from `SurfaceTexture` and exposing validity/release helpers.
- **Important symbols/config:** `GstAmcSurface` type; class-level cached JNI methods (`<init>`, `isValid`, `release`, `describeContents`); dispose hook.
- **Dependencies:** JNI utils + `GstAmcSurfaceTextureJNI`.
- **Integration role:** Supplies `Surface` object to codec configure path for surface input/output mode.
- **Risks:** `dispose` calls `release` and logs errors but continues; repeated release behavior relies on Java side tolerating it.
- **Study notes:** Class caches JNI metadata once, instance stores Java object + owning texture ref.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamcsurface.h`
- **Purpose:** Type definition/API for `GstAmcSurface`.
- **Important symbols/config:** GObject type macros; instance fields (`jobject`, `texture`); exported methods for create/validate/release/describe.
- **Dependencies:** `glib-object`, JNI, `gstamcsurfacetexture-jni.h`.
- **Integration role:** Interface consumed by codec JNI module during configure/render pipelines.
- **Risks:** Exposes raw `jobject` in struct; internal misuse outside intended module boundaries is possible if included broadly.
- **Study notes:** Conventional pre-`G_DECLARE_*` style macros indicate older/compatible code style.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamcsurfacetexture-jni.c`
- **Purpose:** JNI implementation of `GstAmcSurfaceTexture`, wrapping `android.graphics.SurfaceTexture` operations and frame-available callback bridging.
- **Important symbols/config:** `_GstAmcSurfaceTextureJNI` fields (`jobject`, `texture_id`, listener/callback); cached `surface_texture` methods; native callback `native_onFrameAvailable`; class vfunc overrides.
- **Dependencies:** JNI utils; base `GstAmcSurfaceTexture`; app class `org.freedesktop.gstreamer.androidmedia.GstAmcOnFrameAvailableListener`.
- **Integration role:** Provides GL texture interop path and event callback source used by surface-based codec flows.
- **Risks:** Error path in static init calls `gst_amc_jni_object_unref(env, surface_texture.constructor)` (appears type-mismatched, likely unintended cleanup target); callback context is raw pointer cast through `jlong`, requiring strict lifetime ordering.
- **Study notes:** Listener setup uses `RegisterNatives` + Java helper object with explicit context setter; removal path nulls context before unref for safety.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/jni/gstamcsurfacetexture-jni.h`
- **Purpose:** Public header for JNI surface texture subtype.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE` for `GstAmcSurfaceTextureJNI`; constructor and getter for underlying Java object.
- **Dependencies:** Base `gstamcsurfacetexture.h`.
- **Integration role:** Enables other JNI modules (notably surface/codec wrappers) to construct and pass Java `SurfaceTexture`.
- **Risks:** Getter exposes raw Java object; caller must respect ownership/lifetime assumptions.
- **Study notes:** Minimal API surface, intentionally keeping most behavior in virtual methods of the base class.

