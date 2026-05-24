# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkvideosink.cpp

Source group: `group-024549-555dc0b1014e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstdecklinkvideosink.cpp`
- **Purpose:** Implements `decklinkvideosink` (`GstBaseSink`) to schedule video playout to Blackmagic DeckLink hardware, including timecode, HDR metadata, keying, and VANC insertion.
- **Important symbols/config:**
  - `GstDecklinkTimecode` wraps `GstVideoTimeCode` as `IDeckLinkTimecode` (BCD/components/flags; high-FPS field-mark handling).
  - `GstDecklinkVideoFrame` wraps either `GstVideoFrame` or `IDeckLinkMutableVideoFrame`, implements `IDeckLinkVideoFrame` + `IDeckLinkVideoFrameMetadataExtensions`, carries running time and sync buffer.
  - `GStreamerVideoOutputCallback` handles `ScheduledFrameCompleted` and stop notifications.
  - Key properties: `mode`, `device-number`, `persistent-id` (priority over device-number), `video-format`, `profile`, `timecode-format`, `keyer-mode`, `keyer-level`, `cc-line`, `afd-bar-line`, `mapping-format`, `output-vanc`.
- **Dependencies:** GStreamer base/video APIs, DeckLink COM interfaces (`IDeckLink*`), VBI helpers (`GstVideoVBIEncoder`), caption/AFD/ancillary metas, shared decklink core (`gstdecklink.h` utilities like mode/pixel-format mapping and device acquisition).
- **Integration role:** End-of-pipeline hardware sink; negotiates caps/mode, prepares frames, converts pipeline timing to DeckLink clock domain, schedules frames with `ScheduleVideoFrame`, coordinates startup with shared output state (and audio sink when present), and provides hardware clock.
- **Risks/edge cases:**
  - Reconfiguration is effectively blocked after enable unless format/size unchanged; framerate mismatch is explicitly noted as not fully considered.
  - Multiple `g_assert_not_reached()` paths on unexpected format/mode metadata can hard-fail.
  - PBO input path forces CPU copy (`GLMemoryPBO`), potential performance hit.
  - VANC handling has known limitations: no horizontal-offset preservation, comments note uncertain field placement for some CC.
  - Complex lock/clock/start-stop sequencing is concurrency-sensitive.
- **Study notes:** Focus on `gst_decklink_video_sink_prepare()`, `write_vbi()`, and `gst_decklink_video_sink_convert_to_internal_clock()` for timing/data-path correctness; then state transition/start-stop paths for lifecycle behavior.

## `gstdecklinkvideosink.h`
- **Purpose:** Declares `GstDecklinkVideoSink` type and state layout used by `gstdecklinkvideosink.cpp`.
- **Important symbols/config:** Struct fields mirror runtime controls/state: mode/format/profile/timecode/keyer, `output` handle, clock base correlation (`internal_base_time`/`external_base_time`), VBI encoder/cache (`vbiencoder`, `vanc_cache`), pending frame queue, HDR metadata caches, CC/AFD/VANC options.
- **Dependencies:** `gst/base`, `gst/video`, and shared DeckLink glue in `gstdecklink.h`.
- **Integration role:** ABI contract between class implementation and plugin framework; exposes registration and `gst_decklink_video_sink_convert_to_internal_clock()`.
- **Risks:** Struct is mutable shared state across streaming/control threads; correctness depends on consistent locking discipline in `.cpp`.
- **Study notes:** Track which fields are lock-protected vs. atomic/unsynchronized usage when auditing race conditions.

## `gstdecklinkvideosrc.cpp`
- **Purpose:** Implements `decklinkvideosrc` (`GstPushSrc`) for DeckLink capture, including mode autodetect, time mapping, HDR/timecode extraction, and VANC-to-meta export.
- **Important symbols/config:**
  - `CaptureFrame` queue unit (DeckLink frame ref + mapped timestamps + mode/format + metadata flags).
  - `gst_decklink_video_src_got_frame()` callback ingests driver frames, updates time mapping, handles no-signal behavior, parses frame metadata/timecode, and enqueues.
  - Adaptive stream-time→pipeline-time mapping via regression window (`gst_decklink_video_src_update_time_mapping()`), bounded per-update drift.
  - VANC extraction (`extract_vbi`, `extract_vbi_line`) to `GstAncillaryMeta`, CC metas, and AFD/Bar metas.
  - Key properties: `mode`, `connection`, `buffer-size`, `video-format`, `profile`, `timecode-format`, `output-stream-time`, `skip-first-time`, `drop-no-signal-frames`, `output-cc`, `output-afd-bar`, `output-vanc`, `signal`, `persistent-id`.
- **Dependencies:** DeckLink input interfaces, GStreamer pushsrc/base/video/meta APIs, VBI parser, colorimetry/HDR helpers, shared decklink mode/caps helpers.
- **Integration role:** Source-side counterpart to sink; pulls from hardware callback into internal queue, renegotiates caps on mode/format/colorimetry/HDR changes, emits timestamped buffers plus reference timestamp metas (`timestamp/x-decklink-stream`, `timestamp/x-decklink-hardware`).
- **Risks/edge cases:**
  - Likely bug in mastering-info caps tracking: compares/assigns against `caps_have_light_level` instead of `caps_have_mastering_info`.
  - `PROP_OUTPUT_VANC` is registered with `DEFAULT_OUTPUT_AFD_BAR` default value, not `DEFAULT_OUTPUT_VANC`.
  - Mode-specific VANC line ranges include TODO/untested branches for some high-res/high-fps modes.
  - Queue overflow intentionally drops old frames; downstream gets QoS warning but capture continuity may degrade under load.
- **Study notes:** Prioritize review of caps-change logic in `create()`, no-signal/drop behavior, and metadata conversion symmetry with videosink (HDR, timecode, VANC).

## `gstdecklinkvideosrc.h`
- **Purpose:** Declares `GstDecklinkVideoSrc` type and capture state.
- **Important symbols/config:** Includes negotiated/captured mode+format fields, signal tracking enum, buffering/queue primitives (`current_frames`, `buffer_size`), regression mapping state (`times`, window params, current/next mappings), VANC parser config, output flags for CC/AFD/VANC.
- **Dependencies:** GStreamer base/video headers and DeckLink shared header.
- **Integration role:** Defines persistent state used across callback thread, streaming thread, and state-change paths in `.cpp`.
- **Risks:** High shared-state density; lock usage (`lock` + `cond`) is central to avoid races/stale mapping.
- **Study notes:** Useful map for understanding which runtime behaviors in `.cpp` are configurable vs. derived.

## `meson.build`
- **Purpose:** Build wiring for the DeckLink plugin (`gstdecklink`) across Windows/Linux/macOS.
- **Important symbols/config:**
  - Source/header lists include audio/video src/sink + device provider + platform `DeckLinkAPIDispatch`.
  - `plugin_sources += {'decklink': ...}` publishes doc/source paths.
  - Build gating via `build_decklink`, `get_option('decklink')`, and host checks.
  - Linux/Darwin require `libdl` + pthread headers; Darwin adds `CoreFoundation` link arg.
  - MSVC path requires `comsuppw`; plugin builds with `-DGST_USE_UNSTABLE_API` and `cpp_std=c++11`.
- **Dependencies:** GStreamer deps (`gst`, `gstbase`, `gstvideo`, `gstaudio`), platform libs (`dl`, threads, CoreFoundation, comsuppw).
- **Integration role:** Ensures plugin is conditionally compiled only when platform/deps match DeckLink dispatch strategy.
- **Risks:** Platform dependency mismatch silently disables build (message-only path); runtime DeckLink SDK availability is separate from compile-time gating.
- **Study notes:** For build/debug issues, inspect `get_option('decklink')`, host branch taken, and whether required platform libs were found.

