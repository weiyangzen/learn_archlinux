## CHUNK Notes — `sources/multimedia/gstreamer/girs/GstAudio-1.0.gir` (chunk `00003/00003`)

### Purpose
This chunk captures the latter half of the `GstAudio` GIR API surface: low-level ringbuffer/device control, sink/src base-class contracts, DSD support, stream-volume interface, audio metadata helpers, channel/reorder utilities, IEC61937 helpers, and introspection glue (`moved-to`, macros, meta API getters).

### Important symbols and configuration
- `AudioRingBuffer` lifecycle/state APIs: `open_device`, `acquire`/`release`, `start`/`pause`/`stop`, `set_flushing`, `set_errored`, `is_*`, `delay`, `samples_done`, segment counters (`get/set_segdone`, `get_segbase`).
- `AudioRingBufferClass` vfunc contract for subclass backends: `open_device`, `acquire`, `release`, `close_device`, `start/pause/resume/stop`, `delay`, `activate`, `commit`, optional `clear_all`.
- `AudioRingBufferSpec`: key runtime config (`caps`, `type`, `info`, `latency_time`, `buffer_time`, `segsize`, `segtotal`, `seglatency`), plus DSD-specific ABI field.
- `AudioRingBufferFormatType` and `AudioRingBufferState`: format/state enums including newer values (`DSD` since 1.24; segment APIs since 1.26).
- `AudioSink`/`AudioSrc` base classes: required device vmethods (`open`, `prepare`, `write/read`, `delay`, `unprepare`, `close`) and pause/resume/stop evolution (fallback/deprecation behavior around `reset`).
- `AudioStreamAlign` (since 1.14): discontinuity detection and timestamp/sample-position correction controls (`alignment_threshold`, `discont_wait`, `process`, `mark_discont`, `set_rate`).
- DSD model (since 1.24): `DsdFormat`, `DsdInfo`, `DsdPlaneOffsetMeta`, conversion/caps helpers, silence byte (`0x69`), rate macros.
- `StreamVolume` interface and `StreamVolumeFormat` (`linear`, `cubic`, `db`) with conversion and mute/volume properties.
- Many free functions are tagged `moved-to=...` (modern introspection/binding entry points), while C macros remain `introspectable="0"`.

### Dependencies
- Strongly tied to `Gst` core types: `GstBuffer`, `GstCaps`, `GstSegment`, `GstClockTime`, `GstMeta`, `GstStructure`, `GstFormat`.
- Uses `GLib/GObject` primitives: `GType`, `GCond`, `GThread`, `DestroyNotify`, interface/type macros.
- Audio data/model dependencies: `AudioInfo`, `AudioFormat`, `AudioLayout`, `AudioChannelPosition`, metadata APIs, channel-mask/order helpers.

### Integration role
- Defines the backend-facing contract for audio device plugins (`AudioSink`/`AudioSrc`/`AudioRingBufferClass` vfuncs).
- Defines app/plugin-facing utility layer for timestamping, clipping/truncation, channel-map conversion, downmix metadata, and DSD format/layout handling.
- Serves language bindings and tooling via GIR metadata (ownership, nullability, versions, deprecations, `moved-to` mapping).

### Risks and edge cases
- Ringbuffer sequencing is strict (open → acquire → start); misuse can fail silently or return generic boolean errors.
- Callback ownership/lifetime differs between `set_callback` and `set_callback_full`; wrong notify usage risks leaks/UAF.
- DSD planar metadata forbids overlapping channel ranges; docs indicate assertions on invalid offsets/out-of-bounds layouts.
- Channel reorder helpers assume matching channel sets/orders; invalid masks/positions can fail conversion.
- Some APIs are deprecated (`reset`, `audio_format_fill_silence`) or have version-sensitive behavior (`audio_format_to_string` on UNKNOWN changed in 1.26).

### Study notes
- Read by subsystem:
  1. `gstaudioringbuffer.h/.c` for threading/state semantics and commit/read timing.
  2. `gstaudiosink.h/.c` and `gstaudiosrc.h/.c` for backend implementation checklist.
  3. `gstaudiostreamalign.h/.c` for discontinuity policy tuning.
  4. `gstdsd.h/.c` + `gstdsdformat.h/.c` for DSD caps/layout/plane-offset handling.
  5. `gstaudiometa.h/.c` and `audio-channels.h/.c` for metadata + channel ordering contracts.
- Treat this GIR as an API contract map; implementation details and failure modes live in the referenced C files.
