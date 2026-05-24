# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudioclient.h

Source group: `group-024945-ef73d309ba06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjack.c`
- **Purpose:** Plugin entrypoint for JACK integration; registers type metadata and plugin elements.
- **Important symbols/config:** `gst_jack_connect_get_type()`, `gst_jack_transport_get_type()`, boxed `JackClient` type, `plugin_init()`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** `gstjack.h`, `gstjackloader.h`, GObject type system, GStreamer plugin registration macros.
- **Integration role:** Loads JACK dynamically via `gst_jack_load_library()` then registers `jackaudiosrc`/`jackaudiosink`; if JACK missing, plugin still loads but elements likely unavailable at runtime.
- **Risks:** `plugin_init()` returns `TRUE` when JACK load fails (warning only), which can hide functional unavailability until element creation time.
- **Study notes:** Type registration is thread-safe (`g_once_init_enter/leave`) and transport is modeled as flags (`MASTER`, `SLAVE`) not exclusive enum.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjack.h`
- **Purpose:** Public JACK plugin header defining shared enums/types and element registration declarations.
- **Important symbols/config:** `GstJackConnect`, `GstJackTransport`, `sample_t`, `GST_JACK_FORMAT_STR`, `GST_TYPE_JACK_*`.
- **Dependencies:** GStreamer audio headers and loader typedefs (`jack_default_audio_sample_t`).
- **Integration role:** Central contract used by sink/src/client code for property types and sample format expectations.
- **Risks:** Behavioral details (e.g., connect modes) are policy-critical; mismatches with element implementations can create confusing caps/connection behavior.
- **Study notes:** `GST_JACK_CONNECT_EXPLICIT` and `port-names` mode were added later (`Since: 1.20`), so older behavior assumptions may be wrong.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudioclient.c`
- **Purpose:** Shared JACK client/connection manager used by both src and sink elements.
- **Important symbols/config:** `GstJackAudioConnection`, global `connections` list, `jack_process_cb`, `jack_shutdown_cb`, `gst_jack_audio_client_new/free/set_active`, transport-state bridging.
- **Dependencies:** GLib threading (`GMutex`, `GCond`, global locks), JACK wrapper API, GStreamer state/message APIs.
- **Integration role:** Multiplexes multiple logical plugin clients onto JACK callbacks; dispatches source clients first then sink clients; propagates JACK transport to GStreamer state requests.
- **Risks:** Connection reuse logic appears inconsistent with function docs (`found != NULL && jclient != NULL` gate). Callback return code is overwritten per client, so earlier errors can be lost. Shutdown/sample-rate/buffer-size changes trigger hard failure path.
- **Study notes:** Startup-thread tracking intentionally downgrades expected JACK-connect failures to warnings during initial autoplug attempts.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudioclient.h`
- **Purpose:** API surface for shared JACK audio client lifecycle and helper parsing.
- **Important symbols/config:** `GstJackClientType`, `gst_jack_audio_client_new()`, `gst_jack_audio_client_set_active()`, `gst_jack_audio_client_get_port_names_from_string()`.
- **Dependencies:** `gst/gst.h`, JACK wrapper callback typedefs.
- **Integration role:** Consumed by sink/src ringbuffer implementations to open/activate/deactivate shared JACK connectivity.
- **Risks:** API assumes caller handles lifecycle ordering correctly (remove/free ports before client free); misuse can race with callbacks.
- **Study notes:** `port-names` parser validates both existence and expected JACK flags, making explicit-connect mode strict by design.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudiosink.c`
- **Purpose:** JACK-backed `GstAudioBaseSink` element implementation (`jackaudiosink`).
- **Important symbols/config:** Ringbuffer vfuncs (`open_device/acquire/release/...`), JACK RT callback `jack_process_cb`, properties (`connect`, `server`, `client-name`, `port-pattern`, `transport`, `low-latency`, `port-names`), caps logic.
- **Dependencies:** GStreamer audio base classes/ringbuffer API, shared client manager, JACK wrappers, glib i18n/error reporting.
- **Integration role:** Deinterleaves GStreamer interleaved float audio into JACK per-port buffers; can auto-connect, forced-connect, or explicit-connect output ports.
- **Risks:** Runtime JACK sample-rate or buffer-size changes are unsupported and treated as errors. Port auto-connect failures are fatal in acquire path. RT callback correctness depends on ringbuffer segment-size invariants.
- **Study notes:** `low-latency=true` forces minimal periods (`segtotal=2`) regardless of configured buffer/latency time.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudiosink.h`
- **Purpose:** Struct/type declaration for `GstJackAudioSink`.
- **Important symbols/config:** Final type declaration, stored properties/cached caps/client pointer/port arrays.
- **Dependencies:** `GstAudioBaseSink`, JACK types, shared client abstractions.
- **Integration role:** Defines persistent state used by sink implementation and ringbuffer callbacks.
- **Risks:** Raw pointers (`jclient`, ports, buffers) require strict ownership/lifecycle discipline in `.c`.
- **Study notes:** `transport` stored as `guint` to carry bitflags from `GstJackTransport`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudiosrc.c`
- **Purpose:** JACK-backed `GstAudioBaseSrc` element implementation (`jackaudiosrc`).
- **Important symbols/config:** Ringbuffer vfuncs, RT callback `jack_process_cb` (interleaves JACK port buffers into Gst ringbuffer), same property surface as sink.
- **Dependencies:** Same stack as sink plus `gstjackutil.h` for channel-layout mapping.
- **Integration role:** Captures from JACK input ports, negotiates caps against JACK server rate and discovered/explicit ports, optional transport master behavior.
- **Risks:** Same hard-failure handling for JACK runtime rate/buffer-size change and shutdown. Explicit mode requires valid `port-names`; invalid strings raise element errors.
- **Study notes:** Calls `gst_jack_set_layout()` during acquire so caps/channel positions are normalized for <=8 channels.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackaudiosrc.h`
- **Purpose:** Struct/type declaration for `GstJackAudioSrc`.
- **Important symbols/config:** Final type declaration, properties, cached caps, JACK client/ports/buffer pointers.
- **Dependencies:** `GstAudioBaseSrc`, shared JACK/client headers.
- **Integration role:** Shared state container for src element control path and JACK callback path.
- **Risks:** Same pointer/lifecycle risks as sink header; incorrect cleanup ordering can leak/unregister ports improperly.
- **Study notes:** Header mirrors sink structure closely, enabling symmetric behavior between capture and playback elements.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackloader.c`
- **Purpose:** Runtime dynamic loader/shim for libjack symbols (avoids hard link-time dependency).
- **Important symbols/config:** `GstJackVTable`, `LOAD_SYMBOL` macro, `gst_jack_load_library()`, wrapper functions `gst_jack_*`.
- **Dependencies:** `gmodule` (`g_module_open/symbol/close`), JACK ABI symbol names, GST logging/asserts.
- **Integration role:** Single indirection layer used by all other files for JACK calls; centralizes platform library name selection.
- **Risks:** `gst_jack_check_api_version()` logs unsupported versions but still returns success. `gst_jack_client_open()` wrapper drops variadic args, which may break `JackServerName` usage. Missing symbol handling is fatal only for mandatory symbols.
- **Study notes:** PipeWire JACK strings are explicitly accepted; version policy is informational rather than enforced in current code.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackloader.h`
- **Purpose:** Local JACK ABI/type/function declarations used by loader and callers.
- **Important symbols/config:** JACK typedefs/enums (`jack_options_t`, `jack_status_t`, port flags, transport states), wrapper function prototypes.
- **Dependencies:** stdint + GStreamer core headers.
- **Integration role:** Decouples plugin build from system JACK headers while keeping ABI-compatible call signatures.
- **Risks:** Header self-include (`#include "gstjackloader.h"`) is redundant and suspicious; guarded, so harmless at compile time but indicates maintenance debt.
- **Study notes:** Exposes enough JACK surface for this plugin only; it is not a full JACK header replacement.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackringbuffer.h`
- **Purpose:** Shared ringbuffer subclass definition/macros for JACK sink/src implementations.
- **Important symbols/config:** `GstJackRingBuffer` fields (`sample_rate`, `buffer_size`, `channels`), vfunc declarations, `ring_parent_class`.
- **Dependencies:** GStreamer `GstAudioRingBuffer` type hierarchy.
- **Integration role:** Provides common state layout and method signatures reused in both `jackaudiosink.c` and `jackaudiosrc.c`.
- **Risks:** Contains `static` declarations/variables in header; each translation unit gets separate copies, which is intentional here but fragile and atypical.
- **Study notes:** Type registration (`gst_jack_ring_buffer_get_type`) is implemented independently in src/sink C files against this shared struct contract.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackutil.c`
- **Purpose:** Utility for assigning/normalizing channel layouts in JACK source ringbuffer specs.
- **Important symbols/config:** `default_positions[8][8]`, `gst_jack_set_layout()`.
- **Dependencies:** GStreamer audio channel-position helpers/caps conversion.
- **Integration role:** Ensures predictable channel position metadata for <=8 channels; marks larger channel counts as unpositioned.
- **Risks:** Layout assumptions (e.g., 3-channel uses LFE) may not match all studio conventions; could affect downstream channel interpretation.
- **Study notes:** Function mutates `spec->caps` by rebuilding from updated `GstAudioInfo`, so callers must treat caps as replaced.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/gstjackutil.h`
- **Purpose:** Declaration for JACK utility layout helper.
- **Important symbols/config:** `gst_jack_set_layout(GstAudioRingBuffer*, GstAudioRingBufferSpec*)`.
- **Dependencies:** GStreamer core/audio headers.
- **Integration role:** Imported by `gstjackaudiosrc.c` during acquire path.
- **Risks:** Minimal; correctness depends on caller-provided `spec` consistency.
- **Study notes:** Small, single-purpose API boundary for channel metadata policy.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/jack/meson.build`
- **Purpose:** Build definition for JACK plugin library in `gst-plugins-good`.
- **Important symbols/config:** `jack_sources`, `jack_headers`, `jack_option`, `library('gstjack', ...)`, dependencies (`gst_dep`, `gstbase_dep`, `gstaudio_dep`, `gmodule_dep`).
- **Dependencies:** Meson feature option `jack`; no direct link to JACK due runtime loader design.
- **Integration role:** Adds plugin source docs metadata and builds/installs `gstjack` into GStreamer plugin dir when option enabled.
- **Risks:** Since JACK is dlopened at runtime, build can succeed without JACK present; runtime behavior must be tested separately.
- **Study notes:** `subdir_done()` cleanly disables this plugin when JACK option is off.

