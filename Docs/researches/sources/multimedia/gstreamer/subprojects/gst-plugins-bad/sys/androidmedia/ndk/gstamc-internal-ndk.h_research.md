# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/ndk/gstamc-internal-ndk.h

Source group: `group-024529-da82807e5e99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/ndk/gstamc-codec-ndk.c`

- **Purpose**: NDK-backed `GstAmcCodec` implementation for Android MediaCodec operations, exposed through `GstAmcCodecVTable`.
- **Important symbols/config**:
  - `struct _GstAmcCodec`: wraps `AMediaCodec*`, encoder flag, and optional JNI-backed `GstAmcSurface`.
  - `a_media_codec`: runtime-loaded function table from `libmediandk.so` (`dlopen`/`dlsym`).
  - `_off_t_compat` macro: ABI compatibility for `AMediaCodec_queueInputBuffer` offset type on 32-bit + `_FILE_OFFSET64`.
  - Optional `AMediaCodec_setParameters` gates keyframe request and dynamic bitrate support (`"request-sync"`, `"video-bitrate"`).
- **Dependencies**:
  - Android NDK media/window APIs (`NdkMediaCodec`, `ANativeWindow`).
  - GStreamer AMC abstractions (`gstamc-codec.h`, `gstamc-format.h`) and JNI surface helpers (`gstamcsurface.h`, `gstjniutils.h`).
- **Integration role**:
  - Provides concrete backend ops (`configure/start/stop/flush`, buffer dequeue/queue/release, output format fetch, surface texture creation).
  - Registered via `gst_amc_codec_ndk_vtable` for backend-agnostic upper layers.
- **Risks / caveats**:
  - `buffer_set_position_and_limit()` is a no-op (`FIXME`) and may hide offset/limit assumptions.
  - `dequeue_output_buffer()` recurses on `AMEDIACODEC_INFO_OUTPUT_BUFFERS_CHANGED`; repeated signals could deepen stack.
  - Surface path supports JNI surface texture only (NDK `ASurfaceTexture` TODO).
  - Feature gap on Android < 26: no `setParameters` => no dynamic bitrate/keyframe request.
  - Minor diagnostic issue: release-output error message says “input buffer”.
- **Study notes**:
  - Compare parity with JNI codec backend for behavioral differences.
  - Verify ownership/lifetime of `AMediaFormat*` from `get_output_format()` across wrappers.
  - Check call sites for expectations around no-op buffer position/limit behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/ndk/gstamc-format-ndk.c`

- **Purpose**: NDK-backed `GstAmcFormat` implementation (`AMediaFormat` wrapper) exposed via `GstAmcFormatVTable`.
- **Important symbols/config**:
  - `a_media_format`: runtime-loaded `AMediaFormat_*` function table.
  - Constructors: `gst_amc_format_ndk_new_audio()` and `..._new_video()` using keys like `"mime"`, `"sample-rate"`, `"channel-count"`, `"width"`, `"height"`.
  - `gst_amc_format_ndk_from_a_media_format()`: wraps existing `AMediaFormat*`.
- **Dependencies**:
  - Android `NdkMediaFormat`.
  - GStreamer AMC format abstraction and GLib memory/error utilities.
- **Integration role**:
  - Supplies format creation, mutation, serialization (`to_string`), and typed key accessors to codec/control paths.
  - Used by codec layer for parameter setting and output format handoff.
- **Risks / caveats**:
  - Ownership contract for `from_a_media_format()` is implicit; misuse can cause double-free/leak.
  - Getter failures return generic errors without key/context detail.
  - Separate `dlopen` handle from codec module; repeated loader state is acceptable but duplicated.
- **Study notes**:
  - Track all `from_a_media_format()` call sites to confirm transfer semantics.
  - Validate buffer copy behavior (`get_buffer` uses `g_memdup2`) against expected zero-copy/copy costs.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/ndk/gstamc-internal-ndk.h`

- **Purpose**: Internal NDK format bridge header exposing concrete `GstAmcFormat` layout and helper constructors.
- **Important symbols/config**:
  - `struct _GstAmcFormat { AMediaFormat *ndk_media_format; }`
  - Prototypes: `gst_amc_format_ndk_new()`, `gst_amc_format_ndk_from_a_media_format()`.
- **Dependencies**:
  - Public AMC format header plus Android `NdkMediaFormat`.
- **Integration role**:
  - Enables NDK codec/format C units to share concrete struct internals while public API stays vtable-based.
- **Risks / caveats**:
  - Tight coupling to Android NDK type in internal struct limits portability of internals.
  - In provided snippet, no visible include guard; verify file-level protection in full source tree.
- **Study notes**:
  - Confirm this header is only consumed by NDK backend codepaths, not generic frontend layers.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/ndk/gstamc-ndk.h`

- **Purpose**: Public NDK backend entry header declaring exported vtables and static init functions.
- **Important symbols/config**:
  - `extern GstAmcCodecVTable gst_amc_codec_ndk_vtable;`
  - `extern GstAmcFormatVTable gst_amc_format_ndk_vtable;`
  - `gst_amc_format_ndk_static_init()`, `gst_amc_codec_ndk_static_init()`.
- **Dependencies**:
  - Backend-neutral AMC codec/format interface headers.
- **Integration role**:
  - Serves as registration/entry point for selecting NDK implementations at runtime.
- **Risks / caveats**:
  - Correct init sequencing is required before vtable use (function pointers depend on `dlsym` success).
  - In snippet, include guard not shown; verify in full file.
- **Study notes**:
  - Locate backend selection bootstrap to see fallback behavior when NDK static init fails (e.g., JNI path).

