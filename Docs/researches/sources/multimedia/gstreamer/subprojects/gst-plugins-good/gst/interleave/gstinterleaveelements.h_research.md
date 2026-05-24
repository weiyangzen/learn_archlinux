# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/gstinterleaveelements.h

Source group: `group-024993-0006fc322b29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/deinterleave.c`
- **Purpose**: Implements `deinterleave` element that splits one interleaved `audio/x-raw` stream into N mono src pads (`src_%u`), one per channel.
- **Important symbols/config**:  
  - Pad templates: sink requires interleaved raw audio; src exposes mono (`channels=1`) with `{non-interleaved, interleaved}` layout in caps template.  
  - Property: `keep-positions` controls whether output mono caps keep original channel positions vs forced mono position.  
  - Core flow: `gst_deinterleave_sink_setcaps()`, `gst_deinterleave_add_new_pads()`, `gst_deinterleave_process()`, `gst_deinterleave_chain()`.  
  - Sample-width dispatch: `deinterleave_{8,16,24,32,64}` selected by `gst_deinterleave_set_process_function()`.  
  - Caps-change policy: `gst_deinterleave_check_caps_change()` only allows renegotiation if channel count and channel positions remain unchanged.
- **Dependencies**: GStreamer core (`gst/gst.h`), audio info/caps helpers (`GstAudioInfo`), local type definitions (`deinterleave.h`, `gstinterleaveelements.h`).
- **Integration role**: Runtime inverse of `interleave`; useful before per-channel processing branches and for channel reordering pipelines.
- **Risks**:  
  - Explicit TODOs: no support yet for runtime channel count/position changes requiring pad add/remove.  
  - Buffer framing assumes size aligns with `(channels * sample_width)`; malformed buffers could truncate frame math.  
  - Event deferral (`pending_events`) adds ordering complexity before src pads exist.  
  - Limited negotiation flexibility can reject dynamic upstream changes common in adaptive pipelines.
- **Study notes**: Focus on sticky-event replay during dynamic pad creation and byte-format query correction (duration/position divided by channel count).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/deinterleave.h`
- **Purpose**: Public/internal type declaration for `GstDeinterleave`.
- **Important symbols/config**:  
  - GObject type macros (`GST_TYPE_DEINTERLEAVE`, casts/checks).  
  - `GstDeinterleaveFunc` processing signature.  
  - `GstDeinterleave` state: `srcpads`, `sinkcaps`, `audio_info`, `keep_positions`, `sink`, selected `func`, `pending_events`.
- **Dependencies**: `gst/gst.h`, `gst/audio/audio.h`.
- **Integration role**: Shared contract consumed by `deinterleave.c` and plugin registration header.
- **Risks**: Struct fields are mutable runtime state; ordering/locking correctness is critical in event + chain paths.
- **Study notes**: Map each struct field directly to lifecycle transitions (`READY/PAUSED`, finalize, caps renegotiation).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/gstinterleaveelements.h`
- **Purpose**: Small umbrella header wiring interleave/deinterleave element declarations for plugin compilation.
- **Important symbols/config**: `GST_ELEMENT_REGISTER_DECLARE(interleave)` and `GST_ELEMENT_REGISTER_DECLARE(deinterleave)`.
- **Dependencies**: Includes `interleave.h`, `deinterleave.h`, `gst/gst.h`.
- **Integration role**: Central include used by `plugin.c` to register both elements.
- **Risks**: Minimal; mainly coupling point for declaration consistency.
- **Study notes**: Useful entry point to trace plugin-level registration path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/interleave.c`
- **Purpose**: Implements `interleave` element that merges multiple mono sink request pads (`sink_%u`) into one interleaved src stream.
- **Important symbols/config**:  
  - Pad templates: request sink pads (`channels=1`), always src pad (`channels=[1..MAX]`, interleaved layout).  
  - Custom `GstInterleavePad` subclass adds readable `channel` property (output slot index).  
  - Properties:  
    - `channel-positions` (explicit output layout as `GValueArray`)  
    - `channel-positions-from-input` (derive from mono input caps when possible).  
  - Uses `GstCollectPads` for synchronized pull from all sink pads; processing in `gst_interleave_collected()`.  
  - Sample-width dispatch: `interleave_{8,16,24,32,64}` via `gst_interleave_set_process_function()`.  
  - Negotiation model: sink caps effectively fixed after configured pads; output caps update when request pads are added/removed.  
  - Query/event handling: custom duration/position math for bytes/default/time, seek forwarding, pending segment conversion to TIME.
- **Dependencies**: GStreamer core, `gst/base/gstcollectpads.h`, audio channel/mask utilities (`gst/audio/audio.h`, enum types), glib compatibility helper.
- **Integration role**: Counterpart to `deinterleave`; enables channel recomposition and explicit channel mapping in multichannel workflows.
- **Risks**:  
  - TODOs indicate incomplete renegotiation/event/query coverage.  
  - Uses deprecated `GValueArray` API (explicit warning suppression), future maintenance risk.  
  - `plugin_init` aside, internal caps logic rejects many runtime format changes (`cannot_change_caps`).  
  - EOS behavior depends on collectpads availability semantics; starvation vs EOS handling is subtle.  
  - Channel-position correctness depends on valid per-pad metadata and mask construction.
- **Study notes**: Read alongside `gstcollectpads` behavior docs; verify lock scopes around pad add/remove and `collected()` path to understand concurrency safety.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/interleave.h`
- **Purpose**: Type and state declaration for `GstInterleave`.
- **Important symbols/config**:  
  - GObject type macros and `GstInterleaveFunc` signature.  
  - Runtime fields: `collect`, channel counters, negotiated `rate/width`, channel-position arrays/mask, `sinkcaps`, `configured_sinkpads_counter`, running `timestamp/offset`, `pending_segment`, output `src`, `send_stream_start`.
- **Dependencies**: `gst/gst.h`, `gst/base/gstcollectpads.h`.
- **Integration role**: Shared ABI contract for `interleave.c` and registration layer.
- **Risks**: Mixed atomic counters + object locks require careful invariants, especially during dynamic request-pad churn.
- **Study notes**: Track which fields are per-negotiation vs per-buffer mutable to reason about race boundaries.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/meson.build`
- **Purpose**: Build definition for the `gstinterleave` plugin module.
- **Important symbols/config**:  
  - Source set: `plugin.c`, `interleave.c`, `deinterleave.c`.  
  - Headers collected into `plugin_sources` metadata for docs/introspection tooling.  
  - Feature gate: `if get_option('interleave').disabled() subdir_done()`.  
  - Library target: `library('gstinterleave', ...)`, installed into plugin dir.
- **Dependencies**: `gstbase_dep`, `gstaudio_dep`, common include dirs and plugin compile args.
- **Integration role**: Connects element implementation to gst-plugins-good build system and install artifact.
- **Risks**: Feature option can silently exclude plugin in builds; ensure option state in distro/package configs.
- **Study notes**: Confirm where `get_option('interleave')` is declared and defaulted when auditing build outputs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/interleave/plugin.c`
- **Purpose**: Plugin entrypoint registering `interleave` and `deinterleave` elements into GStreamer.
- **Important symbols/config**:  
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(interleave, plugin)` and `GST_ELEMENT_REGISTER(deinterleave, plugin)`.  
  - `GST_PLUGIN_DEFINE(...)` metadata: plugin name `interleave`, description “Audio interleaver/deinterleaver”.
- **Dependencies**: `gstinterleaveelements.h` (element declarations + register macros), `config.h` if present.
- **Integration role**: Required runtime discovery/registration shim loaded by GStreamer plugin system.
- **Risks**: `ret` is built with `|=` from initial `FALSE`; this reports success if either registration succeeds, potentially masking partial registration failures.
- **Study notes**: Worth checking whether this OR pattern is intentional across this codebase or a latent robustness bug.

