# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gststreamcombinerpad.h

Source group: `group-024798-511f56a75d42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodebasebin.c`
- **Purpose:** Core implementation of `GstEncodeBaseBin`, the shared engine behind `encodebin`/`encodebin2`; builds per-stream encoding pipelines from `GstEncodingProfile`(s), including muxing, conversion, passthrough, and optional smart re-encoding.
- **Important symbols/configuration:**  
  - `StreamGroup` is the key runtime unit (ghost sink pad + splitter/combiner + conversion + encoder/parser/timestamper + outfilter/formatter/outqueue).  
  - Properties: `profile`, queue sizing (`queue-*`), `audio-jitter-tolerance`, `avoid-reencoding`, `flags` (`NO_AUDIO_CONVERSION`, `NO_VIDEO_CONVERSION`).  
  - Action signals: `request-pad`, `request-profile-pad`.  
  - Raw-cap detection via `DEFAULT_RAW_CAPS` and cached `raw_video_caps`/`raw_audio_caps`.
- **Dependencies:** GStreamer core (`GstBin`, pads/events/caps/query), pbutils `GstEncodingProfile`, registry/factory filtering APIs, internal helpers (`gstsmartencoder`, `gststreamsplitter`, `gststreamcombiner`), and standard elements (`queue`, `capsfilter`, `videoconvert`, `videoscale`, `videorate`, `audioconvert`, `audioresample`, `audiorate`, parsers, muxers/formatters).
- **Integration role:** Orchestrates plugin discovery and stream-graph construction; selects muxer/encoder/parser/timestamper by caps/profile; exposes request sink pads and either fixed/dynamic src pads (depending on subclass); posts missing-plugin messages on failures.
- **Risks:**  
  - Complex partial-failure cleanup path (`FIXME` comments acknowledge incomplete cleanup rigor in `_create_stream_group`).  
  - Dynamic caps enforcement callbacks (`notify::caps`) can be subtle and easy to break.  
  - Smart re-encoding path has stricter codec assumptions and can fail if required parser/convert elements are missing.  
  - Profile changes while active are blocked; callers must manage lifecycle correctly.
- **Study notes:** Read in this order: profile setup/teardown (`set_profile`, `setup_profile`, `create_elements_and_pads`) -> stream allocation (`next_unused_stream_profile`, `request_pad_for_stream`) -> graph builder (`_create_stream_group`) -> teardown (`stream_group_free`) -> state transitions.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodebasebin.h`
- **Purpose:** Declares `GstEncodeBaseBin` ABI and class contract.
- **Important symbols/configuration:**  
  - Type macros and class structs.  
  - `GstEncodeBaseBinFlags` (`NO_AUDIO_CONVERSION`, `NO_VIDEO_CONVERSION`).  
  - Public instance fields show internal state model: active profile, stream list, plugin feature caches, queue/tolerance/reencoding controls.
- **Dependencies:** `gst/gst.h`, `gst/pbutils/pbutils.h`.
- **Integration role:** Shared base class for concrete elements (`GstEncodeBin`, `GstEncodeBin2`), including action-signal vfunc hooks for pad requests.
- **Risks:** Struct is visible in header (not opaque), so internal-layout assumptions can leak into out-of-tree users.
- **Study notes:** Pair with `.c` to map each field to lifecycle ownership and teardown logic.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodebin.c`
- **Purpose:** Concrete `encodebin` element implementation (legacy fixed src-pad variant).
- **Important symbols/configuration:**  
  - Registers `encodebin`.  
  - Adds always-available `src` pad template.  
  - In `init`, creates `src` ghost pad without target; base class later retargets it to muxer/outqueue output.
- **Dependencies:** `gstencodingelements.h`, `gstencodebin.h`, base class.
- **Integration role:** Thin wrapper around `GstEncodeBaseBin`; primarily defines pad model and metadata.
- **Risks:** Fixed `src` model is less flexible for muxing sinks/multi-output use cases.
- **Study notes:** Compare with `gstencodebin2.c` to understand API evolution.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodebin.h`
- **Purpose:** Final-type declaration for `GstEncodeBin`.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE(..., GstEncodeBaseBin)`.
- **Dependencies:** `gstencodebasebin.h`.
- **Integration role:** Public header for applications creating/using `encodebin`.
- **Risks:** None notable; minimal wrapper.
- **Study notes:** Behavior is almost entirely inherited from base bin.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodebin2.c`
- **Purpose:** `encodebin2` concrete element with request/sometimes-style dynamic src pads (`src_%u`), introduced for more flexible output scenarios.
- **Important symbols/configuration:** Registers `encodebin2`; defines `src_%u` pad template (`GST_PAD_SOMETIMES`).
- **Dependencies:** `gstencodingelements.h`, `gstencodebasebin.h`, `gstencodebin2.h`.
- **Integration role:** Reuses base-bin graph logic but changes external output contract (dynamic source pads).
- **Risks:** Clients must handle dynamic src pad appearance/removal correctly.
- **Study notes:** Base class checks `ebin->srcpad` to switch between fixed-pad (`encodebin`) and dynamic-pad (`encodebin2`) behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodebin2.h`
- **Purpose:** Final-type declaration for `GstEncodeBin2`.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE(..., GstEncodeBaseBin)`.
- **Dependencies:** `gstencodebasebin.h`.
- **Integration role:** Public API header for dynamic-src-pad encodebin.
- **Risks:** None intrinsic.
- **Study notes:** Functional differences live in `.c` + base class branching.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodingelements.c`
- **Purpose:** Shared one-time initialization helper for encoding plugin elements.
- **Important symbols/configuration:** `encoding_element_init()` with `g_once_init_enter/leave`; optional NLS textdomain binding when `ENABLE_NLS`.
- **Dependencies:** GStreamer core, GLib i18n.
- **Integration role:** Called from element registration macros in `encodebin`/`encodebin2` to ensure locale binding is initialized once.
- **Risks:** Very low; only init-side effects.
- **Study notes:** Utility module; no pipeline/runtime behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstencodingelements.h`
- **Purpose:** Shared declarations for encoding plugin registration/init.
- **Important symbols/configuration:** `encoding_element_init()` and `GST_ELEMENT_REGISTER_DECLARE(encodebin|encodebin2)`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Bridge between plugin entrypoint (`plugin.c`) and element implementation files.
- **Risks:** None notable.
- **Study notes:** Keep synchronized with registered elements in `plugin.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstsmartencoder.c`
- **Purpose:** Implements `GstSmartEncoder`, a bin that conditionally re-encodes only GOPs crossing segment boundaries while passthrough-pushing compatible GOPs untouched.
- **Important symbols/configuration:**  
  - `ALLOWED_CAPS` limits supported compressed video formats.  
  - GOP buffering state: `pending_gop`, `gop_start/gop_stop`, segment tracking (`input/output/internal`).  
  - Internal re-encode path dynamically builds `decodebin -> encoder -> capsfilter` and uses internal pads/events/condvar to drain EOS.  
  - Caps normalization logic removes fields like `codec_data`, VPx `streamheader`, etc., to tolerate dynamic renegotiation.
- **Dependencies:** GStreamer video APIs/events, parser elements (`h264parse`, `h265parse`, `vp9parse`), `decodebin`, encoder element injected by caller.
- **Integration role:** Used by `GstEncodeBaseBin` when `avoid-reencoding` is enabled; inserted on passthrough branch before combiner.
- **Risks:**  
  - Complex state/event synchronization (flush, segment, EOS, condition variable waits).  
  - Limited format handling by hardcoded caps/parser assumptions.  
  - Re-encode pipeline creation/runtime failures can degrade to errors.
- **Study notes:** Trace control flow via `smart_encoder_sink_event` + `gst_smart_encoder_chain` + `gst_smart_encoder_push_pending_gop` + `gst_smart_encoder_reencode_gop`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gstsmartencoder.h`
- **Purpose:** Declares `GstSmartEncoder` type and internal state layout.
- **Important symbols/configuration:** Public struct includes segment tracking, GOP queue, internal decoder/encoder pads, and synchronization primitives.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** API surface for base bin to inject encoder via `gst_smart_encoder_set_encoder()`.
- **Risks:** Exposed internal struct increases ABI fragility if external code touches internals.
- **Study notes:** Field names mirror the state machine in `gstsmartencoder.c`; useful for debugging logs.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gststreamcombiner.c`
- **Purpose:** Implements `GstStreamCombiner`, merging splitter branches back to one stream and handling branch-drain events.
- **Important symbols/configuration:**  
  - Request sink pads (`sink_%u`) of custom type `GstStreamCombinerPad` tracking `is_eos`.  
  - `draining_encoder` flag logic consumes/discards EOS/flush events during branch switching cleanup.  
  - Source pad forwards events/queries to current or first sink pad.
- **Dependencies:** GStreamer core/video event helpers, `gststreamcombinerpad.h`.
- **Integration role:** Downstream counterpart to `GstStreamSplitter`; in encode base bin it merges passthrough and encoded branches.
- **Risks:** `FIXME` markers in chain/event paths indicate incomplete/naive stream-selection behavior; potential correctness issues around active-branch enforcement and event routing.
- **Study notes:** Validate real behavior under branch switches; current code mostly forwards buffers directly to src without explicit current-pad gating.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gststreamcombiner.h`
- **Purpose:** Declares `GstStreamCombiner` type/state.
- **Important symbols/configuration:** Lock-protected `current`, `sinkpads`, `cookie`, and `draining_encoder` semantics.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared state contract for combiner runtime.
- **Risks:** Public struct again exposes internal mutable details.
- **Study notes:** Comments document lock coverage and draining protocol expectations.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gststreamcombinerpad.h`
- **Purpose:** Declares custom combiner sink pad subclass with EOS bookkeeping.
- **Important symbols/configuration:** `GstStreamCombinerPad` adds `is_eos`.
- **Dependencies:** GStreamer core/video/base headers.
- **Integration role:** Lets combiner track per-branch EOS and emit EOS only after all branches end.
- **Risks:** Minimal.
- **Study notes:** Simple extension; behavior is implemented in combiner event handler.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gststreamsplitter.c`
- **Purpose:** Implements `GstStreamSplitter`, routing one sink stream to one of multiple requested src pads based on caps compatibility and current active branch.
- **Important symbols/configuration:**  
  - Request src pads `src_%u`; one always sink pad.  
  - `current` selected by `gst_stream_splitter_sink_setcaps()` via downstream peer caps intersection.  
  - Pending serialized events queue (`pending_events`) is replayed on active branch before buffers.  
  - Branch-switch drain protocol: sends custom `"start-draining-encoder"` + EOS + flush start/stop on previous branch.
- **Dependencies:** GStreamer core/video, interaction contract with `GstStreamCombiner`.
- **Integration role:** Upstream fork in each `StreamGroup` (passthrough vs encoding branch) before recombination.
- **Risks:**  
  - Concurrency complexity (`cookie` resync loops, lock/unlock around peer queries).  
  - If no compatible branch, buffers fail with `GST_FLOW_ERROR`.  
  - Event ordering around flush/segment/EOS is subtle and easy to regress.
- **Study notes:** Key functions: `sink_setcaps`, `sink_event`, `chain`; understand together with combiner drain-handling logic.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/gststreamsplitter.h`
- **Purpose:** Declares `GstStreamSplitter` type and state.
- **Important symbols/configuration:** Lock-protected `current`, src pad list, `pending_events`, duplicate key-unit suppression (`keyunit_seqnum`).
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Header for splitter element consumed by base bin.
- **Risks:** Exposed state layout.
- **Study notes:** Comments explain lock ownership and pending event semantics.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/meson.build`
- **Purpose:** Build definition for `gstencoding` plugin library.
- **Important symbols/configuration:**  
  - `encoding_sources` includes base bin, bin variants, smart encoder, splitter/combiner, plugin entrypoint, init helper.  
  - Dependencies: `pbutils_dep`, `video_dep`, `gst_base_dep`.  
  - Conditional build via `get_option('encoding').disabled()`.
- **Dependencies:** Meson build system + parent project vars (`gst_plugins_base_args`, include dirs, install dirs).
- **Integration role:** Produces shared plugin library installed into GStreamer plugins directory; also contributes doc source list metadata.
- **Risks:** Missing optional dependency/plugins at runtime still possible despite successful build.
- **Study notes:** Useful map of module boundaries and compile units.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/encoding/plugin.c`
- **Purpose:** GStreamer plugin entrypoint for `encoding` plugin.
- **Important symbols/configuration:**  
  - `plugin_init` registers `encodebin` and `encodebin2`.  
  - `GST_PLUGIN_DEFINE` metadata: name `encoding`, description, version/license/package fields.
- **Dependencies:** GStreamer plugin API, `gstencodingelements.h`.
- **Integration role:** Makes elements discoverable via registry.
- **Risks:** No registration of internal helper elements (`smartencoder`, splitter/combiner) as standalone plugin elements; they are instantiated internally only.
- **Study notes:** Runtime failures are more likely from missing downstream codec/mux/parser plugins than from this entrypoint.

