# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkdeviceprovider.cpp

Source group: `group-024548-592b3178a069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklink.cpp`
- **Purpose:** Core DeckLink backend for the plugin family: type registration, mode/pixel-format/caps conversion, hardware enumeration, shared device acquire/release, input callback handling, memory allocator, and DeckLink-backed clock.
- **Important symbols/config:**
  - `gst_decklink_*_get_type()` functions register public enums (`mode`, `connection`, `video-format`, `profile-id`, `mapping-format`, `timecode`, `keyer`, audio enums).
  - Static tables: `modes[]`, `formats[]`, `tcformats[]`, `kmodes[]`, `connections[]`.
  - Device singleton state: `devices_once`, `devices` (`GPtrArray` of internal `Device`).
  - Input callback class: `GStreamerDecklinkInputCallback` (`VideoInputFormatChanged`, `VideoInputFrameArrived`).
  - Allocator class: `GStreamerDecklinkMemoryAllocator` with aligned pooled buffers.
  - Output clock type: `GstDecklinkClock`, backed by `IDeckLinkOutput::GetHardwareReferenceClock`.
  - Feature flags: format detection, HDR, colorspace, plus profile and SMPTE level A/B mapping configuration.
- **Dependencies:** GStreamer core/video/audio APIs, GLib threading primitives, DeckLink SDK COM-style interfaces (`IDeckLink*`), platform COM/string handling macros from `gstdecklink.h`.
- **Integration role:** Shared runtime used by `decklinkaudiosink/src`, `decklinkvideosink/src`, and `decklinkdeviceprovider`; all elements acquire shared `GstDecklinkInput/Output` objects from here.
- **Risks/edge cases:**
  - Multiple enum→array direct index paths assume valid enum values; some paths `g_assert_not_reached()` on unknown formats/modes.
  - Device discovery is one-shot (`g_once`), so runtime hotplug updates are not reflected.
  - Concurrency is lock-heavy and callback-driven; wrong lock ordering across src/sink/video paths could deadlock.
  - Windows COM lifecycle depends on dedicated thread; comment notes deinit is not fully handled.
  - Mapping/profile configuration may fail per-device; callers must handle unsupported/failure results.
- **Study notes:** Start by tracing `init_devices()`, then `gst_decklink_acquire_nth_{input,output}()`, then callback flow into audio/video srcs; this gives the full control/data path.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklink.h`
- **Purpose:** Shared public/internal header defining platform abstraction, enums, device structs, and cross-file API.
- **Important symbols/config:**
  - OS-specific DeckLink includes and COM string conversion/free macros (`CONVERT_COM_STRING`, `FREE_COM_STRING`, etc.).
  - Public enums for modes/connections/formats/profile/mapping/timecode/keyer/audio channels.
  - Core structs: `GstDecklinkMode`, `GstDecklinkOutput`, `GstDecklinkInput`, `GstDecklinkDevice`.
  - API surface for mode/caps/format conversion and device acquire/release.
- **Dependencies:** GStreamer base/video types, DeckLink API headers per OS (`win/osx/linux`).
- **Integration role:** Contract layer binding all decklink source/sink/provider implementations to common types and helper functions.
- **Risks/edge cases:**
  - Manual string ownership via macros is platform-sensitive; misuse can leak/free wrong allocator.
  - Struct fields are shared mutable state guarded by locks; misuse by callers can race.
- **Study notes:** Keep this file open while reading `.cpp` files; it defines the authoritative shared state layout and callback signatures.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkaudiosink.cpp`
- **Purpose:** `GstBaseSink` element sending audio samples to DeckLink output, synchronized with decklink video output.
- **Important symbols/config:**
  - Properties: `device-number`, `persistent-id`, `alignment-threshold`, `discont-wait`, `buffer-time`, `hw-serial-number`.
  - Caps: fixed 48kHz interleaved `S16LE/S32LE`, channels `{2,8,16}`.
  - Core flow: `open` acquires shared output; `set_caps` enables DeckLink audio output; `render` aligns/resamples/schedules samples with `ScheduleAudioSamples`.
  - Clock behavior: `provide_clock()` returns shared DeckLink output clock from core backend.
- **Dependencies:** `gstdecklink.h` shared output state, DeckLink output interface, `gst_audio_stream_align`, optional `gst_audio_resampler`, and coordination with `gstdecklinkvideosink`.
- **Integration role:** Audio playout half of the output pair; expects a corresponding video sink on same device for timing and scheduled playback start.
- **Risks/edge cases:**
  - Explicitly errors if no paired video sink exists.
  - Reconfiguration while enabled is rejected.
  - Timestamp-less buffers are fatal; late data may be dropped by max lateness logic.
  - Reverse playback path does in-place frame swapping and assumes bounded channel packing.
- **Study notes:** Focus on `gst_decklink_audio_sink_render()`; it contains the timing model and latency/drop policy.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkaudiosink.h`
- **Purpose:** Type/instance declaration for `GstDecklinkAudioSink`.
- **Important symbols/config:**
  - Instance state includes negotiated `GstAudioInfo`, shared `GstDecklinkOutput*`, stream aligner, optional resampler, and `persistent_id`.
  - Declares element registration and GType boilerplate.
- **Dependencies:** GStreamer base/audio headers plus shared DeckLink header.
- **Integration role:** Defines runtime state consumed by audiosink implementation.
- **Risks/edge cases:** State fields are accessed from render/state-change paths; synchronization correctness depends on `.cpp` locking discipline.
- **Study notes:** Use with `.cpp` to map property fields to scheduling behavior (`buffer_time`, resampler rates, aligner state).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkaudiosrc.cpp`
- **Purpose:** `GstPushSrc` element capturing audio packets from DeckLink input and emitting timestamped GStreamer buffers.
- **Important symbols/config:**
  - Properties: `connection`, `device-number`, `persistent-id`, `alignment-threshold`, `discont-wait`, `buffer-size`, `channels`, `hw-serial-number`.
  - Internal queue: `GstVecDeque` of `CapturePacket`; callback pushes packets, `create()` pops.
  - Start path negotiates sample depth from downstream caps and configures DeckLink audio input connection.
  - Timestamp handling: discontinuity detection, offset tracking, stream/hardware reference timestamp metadata attachment.
- **Dependencies:** Shared input backend (`gstdecklink.cpp` callback wiring), DeckLink input/config interfaces, GStreamer pushsrc/audio APIs.
- **Integration role:** Audio capture side paired with `decklinkvideosrc`; uses video-source timing context for accurate timestamps and skip/drop-no-signal behavior.
- **Risks/edge cases:**
  - Hard dependency on corresponding video src in READY→PAUSED, otherwise state change fails.
  - Queue overflow drops old packets and emits warnings/QoS signals.
  - Missing stream/hardware timestamps are extrapolated; can hide upstream packet loss details.
  - Fixed 48kHz path; format/rate flexibility is intentionally limited.
- **Study notes:** Read `gst_decklink_audio_src_got_packet()` and `gst_decklink_audio_src_create()` together; they define loss behavior, timestamp repair, and discontinuity policy.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkaudiosrc.h`
- **Purpose:** Type/instance declaration for `GstDecklinkAudioSrc`.
- **Important symbols/config:**
  - Instance fields include connection/channel selection, queue/lock/cond for callback-to-create handoff, jitter/discontinuity controls, counters (`processed`, `dropped`), and persistent-id selection.
- **Dependencies:** GStreamer pushsrc/audio + shared DeckLink definitions.
- **Integration role:** Defines state machine and buffering fields used by audiosrc capture implementation.
- **Risks/edge cases:** Packet queue and discontinuity counters are shared between callback and streaming thread; correctness depends on lock discipline.
- **Study notes:** Field names closely mirror algorithm stages in `create()` (offset tracking, discont timing, packet drop reporting).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkdeviceprovider.cpp`
- **Purpose:** GStreamer `GstDeviceProvider`/`GstDevice` integration for DeckLink discovery and element instantiation.
- **Important symbols/config:**
  - `gst_decklink_device_provider_probe()` delegates to shared `gst_decklink_get_devices()`.
  - `gst_decklink_device_create_element()` maps device flavor to one of four elements (`videosrc`, `audiosrc`, `videosink`, `audiosink`) and sets `persistent-id`.
- **Dependencies:** GStreamer device-provider framework and shared DeckLink backend/device type.
- **Integration role:** Makes DeckLink cards discoverable through standard GStreamer device APIs and ensures created elements target the right hardware.
- **Risks/edge cases:** Depends on core one-time enumeration behavior; probe freshness/hotplug behavior inherits backend limitations.
- **Study notes:** This file is thin by design; most behavior comes from `gstdecklink.cpp` device objects and properties.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkdeviceprovider.h`
- **Purpose:** Declarations for DeckLink device provider type and registration macro.
- **Important symbols/config:** `GstDecklinkDeviceProvider`/Class structs and `GST_DEVICE_PROVIDER_REGISTER_DECLARE`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Header glue for provider implementation and plugin registration.
- **Risks/edge cases:** Minimal; mostly boilerplate.
- **Study notes:** No runtime logic here; use as reference for provider type wiring.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/decklink/gstdecklinkplugin.cpp`
- **Purpose:** Plugin entrypoint registering DeckLink elements and device provider.
- **Important symbols/config:**
  - `plugin_init()` registers `decklinkaudiosink`, `decklinkvideosink`, `decklinkaudiosrc`, `decklinkvideosrc`, and `decklinkdeviceprovider`.
  - `GST_PLUGIN_DEFINE` metadata exposes plugin name `decklink`.
- **Dependencies:** GStreamer plugin API and all decklink element/provider headers.
- **Integration role:** Top-level module assembly; without this, individual element implementations are not visible to GStreamer.
- **Risks/edge cases:** Straight registration path; failures would usually come from lower-level type/element registration or missing DeckLink runtime support.
- **Study notes:** Useful as the “map” of exported components; start here when tracing plugin load behavior.

