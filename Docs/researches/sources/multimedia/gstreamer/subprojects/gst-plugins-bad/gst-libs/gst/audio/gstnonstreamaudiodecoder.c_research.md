# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/gstnonstreamaudiodecoder.c

Source group: `group-024368-e146e70087e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/audio-bad-prelude.h`
- **Purpose:** Export/import prelude for the `gstbadaudio` library API symbols.
- **Important symbols/config:**
  - `GST_AUDIO_BAD_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_AUDIO_BAD` is set, else `GST_API_IMPORT`.
  - Include guard `__GST_AUDIO_BAD_PRELUDE_H__`.
- **Dependencies:** `gst/gst.h` (for `GST_API_EXPORT` / `GST_API_IMPORT` macros).
- **Integration role:** Included by public headers (`gstnonstreamaudiodecoder.h`, `gstplanaraudioadapter.h`) to control symbol visibility across shared-library boundaries.
- **Risks:** Incorrect compile defines (especially missing `BUILDING_GST_AUDIO_BAD`) can cause wrong linkage visibility.
- **Study notes:** This is a standard GStreamer-style ABI boundary header; changes here affect all exported symbols.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/gstnonstreamaudiodecoder.c`
- **Purpose:** Implements `GstNonstreamAudioDecoder`, an abstract `GstElement` base class for full-file/non-streaming audio decoders (subsongs, looping, seek handling, decode task).
- **Important symbols/config:**
  - Properties: `current-subsong`, `subsong-mode`, `num-loops`, `output-mode`.
  - Enum GTypes: `GstNonstreamAudioOutputMode`, `GstNonstreamAudioSubsongMode`.
  - Lifecycle/state: `gst_nonstream_audio_decoder_change_state`, `*_set_initial_state`, `*_cleanup_state`.
  - Data path/event/query hooks: sink/src pad event/query functions, chain function, seek handling.
  - Loading paths: `load_from_buffer` (sinkpad mode) vs `load_from_custom` (custom source mode).
  - Output/negotiation: `gst_nonstream_audio_decoder_set_output_format*`, allocator negotiation, `gst_nonstream_audio_decoder_allocate_output_buffer`.
  - Playback task: `gst_nonstream_audio_decoder_output_task`.
- **Dependencies:** GStreamer core (`gst/gst.h`), base (`GstAdapter`, allocation/query/task/pad APIs), audio (`GstAudioInfo`, caps helpers, audio formats), tags/TOC/segment messaging.
- **Integration role:** Shared framework for concrete non-streaming decoders in `gst-plugins-bad`; centralizes common logic so subclasses mostly implement vfuncs (`decode`, load, subsong/loop behavior, supported output modes).
- **Risks:**
  - **Threading/locking complexity:** mutex + stream lock + pad task transitions can deadlock/regress if subclass callbacks violate locking expectations.
  - **Contract-heavy subclass API:** required vfuncs (`decode`, supported modes, load path) and optional callbacks must stay coherent; misimplementation breaks seeking/subsong switches.
  - **Negotiation/allocation timing:** format changes during decode rely on renegotiation paths; failures pause/abort streaming.
  - **Metadata/event sequencing:** TOC/tags/segment/flush ordering is critical for downstream behavior.
- **Study notes:** Read as a state machine plus callback contract. Focus on: load phase (`finish_load`), seek/subsong switch flush semantics, and how `cur_pos_in_samples` vs `num_decoded_samples` map to timestamps/segment base.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/gstnonstreamaudiodecoder.h`
- **Purpose:** Public API and subclassing contract for `GstNonstreamAudioDecoder`.
- **Important symbols/config:**
  - Enums: `GstNonstreamAudioOutputMode`, `GstNonstreamAudioSubsongMode`.
  - Instance struct fields (state, pads, adapter, timing, segment, allocator, mutex).
  - Class vfunc table defining required/optional behavior (`load_*`, `decode`, seek/tell, subsong/loop/output mode hooks, allocation hooks).
  - Public helper APIs: output format setters, downstream caps probing, loop handling, allocator/buffer helpers.
  - Export macro usage: `GST_AUDIO_BAD_API`.
- **Dependencies:** GObject/GStreamer base types, `gstadapter`, audio API, unstable prelude header.
- **Integration role:** ABI surface consumed by plugin decoders implementing non-streaming formats; exposes reusable helpers while preserving common behavior in `.c`.
- **Risks:**
  - Public struct includes many mutable internals; ABI sensitivity is high.
  - Vfunc comments include critical behavioral contracts; divergence causes runtime bugs that may not fail at compile-time.
- **Study notes:** Treat this as the authoritative spec for subclass authors; cross-check each vfunc implementation against comment guarantees.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/gstplanaraudioadapter.c`
- **Purpose:** Implements `GstPlanarAudioAdapter`, a queue/adapter for **non-interleaved (planar)** audio, analogous to `GstAdapter` but sample/plane-aware.
- **Important symbols/config:**
  - Internal queue: `GSList *buflist`, `samples`, `skip`, `count`.
  - Metadata tracking across flushes: PTS/DTS/OFFSET plus distances and discont markers.
  - Core ops: `configure`, `push`, `flush`, `get_buffer`, `take_buffer`, `available`, and timestamp/offset query helpers.
  - Buffer assembly strategies in `get_buffer`:
    - direct ref (exact head match),
    - copy-region + truncate (read-only optimization),
    - per-plane memory concatenation (general case).
- **Dependencies:** GObject, GStreamer buffer/meta APIs, `GstAudioMeta`, `GstAudioInfo`, planar layout assumptions.
- **Integration role:** Utility object for elements operating on planar audio in fixed-size sample chunks without forcing upstream/downstream buffer alignment.
- **Risks:**
  - Requires valid `GstAudioMeta` and exact audio-info match on pushed buffers; misuse triggers runtime assertions.
  - Not obviously thread-safe; concurrent producer/consumer use would be unsafe without external locking.
  - Sample accounting (`skip` + distances) must remain consistent; subtle bugs could corrupt timing/offset reporting.
- **Study notes:** Key mental model: queue of planar buffers with partial-head consumption; timestamp/offset “previous seen + distance” is maintained as samples are flushed.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/gstplanaraudioadapter.h`
- **Purpose:** Public unstable API declaration for `GstPlanarAudioAdapter`.
- **Important symbols/config:**
  - Unstable API warnings gated by `GST_USE_UNSTABLE_API`.
  - Type macros and constructor.
  - API for configure/push/flush/get/take/available and timing-offset introspection.
  - Autoptr cleanup macro: `G_DEFINE_AUTOPTR_CLEANUP_FUNC(GstPlanarAudioAdapter, gst_object_unref)`.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio-info.h`, `audio-bad-prelude.h`.
- **Integration role:** External-facing helper API for bad-audio users/elements needing planar sample adaptation.
- **Risks:** Explicitly unstable API; downstream code should expect signature/behavior changes across releases.
- **Study notes:** Pair with `.c` for behavior details; header alone is straightforward but contract relies on `configure()` + planar layout precondition.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/audio/meson.build`
- **Purpose:** Build/install/packaging definition for the `gstbadaudio` library.
- **Important symbols/config:**
  - Sources: `gstnonstreamaudiodecoder.c`, `gstplanaraudioadapter.c`.
  - Headers installed under `gstreamer-1.0/gst/audio`.
  - Library target: `gstbadaudio-${api_version}` with compile defs:
    - `-DGST_USE_UNSTABLE_API`
    - `-DBUILDING_GST_AUDIO_BAD`
    - `-DG_LOG_DOMAIN="GStreamer-AudioBad"`.
  - Dependencies: `gstaudio_dep`, `gstbase_dep`; pkg-config package `gstreamer-bad-audio-1.0`.
  - GIR generation under `build_gir`.
- **Dependencies:** Meson + GStreamer subproject build variables (`api_version`, `libversion`, `libsinc`, etc.).
- **Integration role:** Connects code to installable shared library, pkg-config, and introspection metadata; also ensures export macro define is set during library build.
- **Risks:**
  - Build flags directly influence ABI/export and unstable-API warning behavior.
  - GIR/static-build branches can diverge packaging outputs if misconfigured.
- **Study notes:** This file confirms intended public surface and that these components are shipped as a separate bad-audio library, not only internal utilities.

