# Research: sources/multimedia/gstreamer/girs/GstBadBaseCameraBin-1.0.gir

Source group: `group-023714-d8e599caae7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/girs/GstBadAudio-1.0.gir`

**Purpose**
- GI metadata for `gstreamer-bad-audio-1.0` (`libgstbadaudio-1.0.so.0`), exposing non-streaming audio decode infrastructure and planar-audio buffering helpers to introspection consumers.
- Auto-generated from C headers/sources; authoritative behavior lives in `gst-plugins-bad/gst-libs/gst/audio/*`.

**Important symbols / configuration**
- **Core class:** `GstBadAudio.NonstreamAudioDecoder` (abstract `Gst.Element`).
- **Required subclass vfuncs:** `decode`, `get_supported_output_modes`, and either `load_from_buffer` (default flow) or `load_from_custom` (`loads_from_sinkpad = FALSE` path).
- **Playback model controls:** enums `NonstreamAudioOutputMode` (`LOOPING`, `STEADY`) and `NonstreamAudioSubsongMode` (`SINGLE`, `ALL`, `DECODER_DEFAULT`); properties `current-subsong`, `num-loops`, `output-mode`, `subsong-mode`.
- **Loop/segment correctness hook:** `handle_loop()` required in LOOPING mode after jumping back.
- **Negotiation/allocation hooks:** `negotiate`, `decide_allocation`, `propose_allocation`, `prepare_allocator` (since 1.30), `set_allocator`.
- **Output format APIs:** `set_output_format`, `set_output_format_simple`, plus downstream probing via `get_downstream_info`.
- **Planar helper class:** `PlanarAudioAdapter` (`GObject`) with `configure/push/get_buffer/take_buffer/flush/available` and timestamp/offset discontinuity tracking methods.
- **Threading contract:** decoder mutex macros and docs emphasize vfunc calls happen under lock.

**Dependencies**
- GIR includes: `Gst-1.0`, `GstAudio-1.0`, `GstBase-1.0`.
- Uses `GstBuffer`, `GstCaps`, `GstQuery`, `GstAllocator`, `GstAudioInfo`, `GstTagList`, `GstSegment`, `GstAdapter`, GLib mutex types.

**Integration role**
- Serves as base API for implementing game-music/module-style decoders that need whole-file load + subsong/loop semantics (not streaming `GstAudioDecoder` model).
- `PlanarAudioAdapter` supports elements handling non-interleaved PCM in pipelines needing adapter-like buffering.

**Risks / gotchas**
- Locking hazards: docs explicitly warn about potential deadlocks if posting messages/events while holding decoder mutex.
- Semantics are subtle: subsong count `0` vs `1`, loop count `-1/0/>0`, and differing segment/duration behavior in STEADY vs LOOPING.
- Timestamp/discontinuity correctness depends on subclass calling `handle_loop()` at the right time.
- Some macros/properties are non-introspectable; bindings may expose less than C API.

**Study notes**
- Read this GIR with `gstnonstreamaudiodecoder.h/.c` side-by-side to map metadata to real state transitions.
- Verify required vfunc implementation checklist before auditing any concrete decoder subclass.
- For planar paths, focus on sample-count semantics (not bytes) in adapter APIs.

---

## FILE: `sources/multimedia/gstreamer/girs/GstBadBaseCameraBin-1.0.gir`

**Purpose**
- GI metadata for `gstreamer-bad-base-camerabinsrc-1.0` (`libgstbasecamerabinsrc-1.0.so.0`), describing the base camera source bin API used by camerabin-style capture pipelines.

**Important symbols / configuration**
- **Core class:** `GstBadBaseCameraBin.BaseCameraSrc` (`Gst.Bin`, implements `Gst.ChildProxy`).
- **Subclass vfunc surface:** `construct_pipeline`, `setup_pipeline`, `set_mode`, `set_preview`, `set_zoom`, `start_capture`, `stop_capture`.
- **Pad naming contract:** constants define required src pad template names: `vfsrc`, `imgsrc`, `vidsrc`.
- **Capture control/state:** properties `mode`, `zoom`, `max-zoom`, `auto-start`, `post-previews`, `preview-caps`, `preview-filter`, `ready-for-capture`.
- **Signals:** action signals `start-capture`, `stop-capture`.
- **Preview helpers (non-introspectable functions/record):**
  - `camerabin_create_preview_pipeline`, `..._destroy_...`, `..._post`, `..._set_caps`, `..._set_filter`
  - backing struct `CameraBinPreviewPipelineData` (appsrc/filter/appsink/vscale, locks/cond, pending caps).

**Dependencies**
- GIR includes: `Gst-1.0`, `GstApp-1.0`.
- Uses `GstBin`, `GstElement`, `GstCaps`, `GstSample`, GLib `GMutex`/`GCond`.

**Integration role**
- Defines the plugin-side contract camera source implementations must satisfy so `GstCameraBin2` can switch between still/video modes and consume three distinct source outputs.
- Encapsulates preview-message posting pipeline used for bus-level preview delivery.

**Risks / gotchas**
- Concurrency caveat in docs: reacting to `ready-for-capture` notify by directly triggering `start-capture` can deadlock; must defer (e.g., idle callback/thread).
- API naming inconsistency: both `CameraBin2Mode` and `CameraBinMode` appear; mode property uses `CameraBin2Mode` while vfuncs/methods use `CameraBinMode`.
- Several preview helpers are `introspectable="0"`; language bindings may miss critical helper paths.
- Subclasses must add and correctly name pad templates themselves; misnaming breaks camerabin integration.

**Study notes**
- Treat this GIR as ABI map; validate behavior in `gstbasecamerasrc.c` and `gstcamerabinpreview.c`.
- When auditing subclasses, first check pad template names, mode switching, and preview pipeline wiring/locking.


