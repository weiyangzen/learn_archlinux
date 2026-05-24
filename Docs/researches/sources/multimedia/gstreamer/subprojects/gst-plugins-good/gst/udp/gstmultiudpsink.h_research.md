# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstmultiudpsink.h

Source group: `group-025025-79414b3b5566`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/README`
- **Purpose:** Minimal statement of scope: UDP src/sink elements only handle UDP transport.
- **Integration role:** Intended to be paired with RTP elements, but kept modular as separate transport primitives.
- **Risk/notes:** No operational details here; behavior and constraints are entirely in code/properties.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstdynudpsink.c`
- **Purpose:** `dynudpsink` (`GstBaseSink` subclass) sends each buffer to a destination taken dynamically from `GstNetAddressMeta` on that buffer.
- **Important symbols/config:** Properties `socket`, `socket-v6`, `close-socket`, `bind-address`, `bind-port`; action signal `get-stats` exists but currently returns `NULL`.
- **Core flow:** `start()` prepares sockets/cancellable; `render()` reads `GstNetAddressMeta`, chooses v4/v6 socket, `g_socket_send_to()`; `stop()` closes/unrefs sockets; unlock path uses `GCancellable`.
- **Dependencies:** GStreamer base/net meta APIs, GLib/GIO sockets/resolver/cancellable.
- **Integration role:** Works with upstream producers that attach per-packet `GstNetAddressMeta` (e.g., selective forwarding/use-case-specific routing).
- **Risks:** `get-stats` unimplemented; strict dependency on metadata (buffers without meta are silently skipped); socket-family/property edge cases are easy to misconfigure.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstdynudpsink.h`
- **Purpose:** Declares `GstDynUDPSink` type and class contract.
- **Important symbols/config:** Stores configured sockets vs runtime-used sockets, bind config, cancellable state; class vfunc `get_stats`.
- **Dependencies:** `GstBaseSink`, `gio` socket types, shared UDP utils header.
- **Integration role:** Public ABI for the dynamic-destination UDP sink plugin.
- **Risks/notes:** Header promises stats API, but implementation currently returns no data.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstmultiudpsink.c`
- **Purpose:** `multiudpsink` (`GstBaseSink` subclass) fan-outs outgoing UDP packets to runtime-managed client list.
- **Important symbols/config:** Action signals `add/remove/clear/get-stats`; notifications `client-added/client-removed`; properties for socket management, client string, multicast behavior, TTL/loop, DSCP QoS, duplicate-send policy, bind/buffer settings.
- **Core flow:** Maintains `GstUDPClient` list under `client_lock`; render path maps buffers into `GOutputVector` arrays and sends batched `GstOutputMessage`s via `g_socket_send_messages`; updates per-client and aggregate byte/packet stats.
- **Dependencies:** GStreamer base, GLib lists/mutexes, GIO socket+resolver, optional platform socket opts (`SO_SNDBUF`, `SO_BINDTODEVICE`), `gst_net_utils_set_socket_tos`.
- **Integration role:** Main reusable UDP egress component; `udpsink` is a single-destination wrapper around this element.
- **Risks:** Complex concurrency around client mutation vs render loop; partial-send/error-skipping logic is subtle; platform option behavior varies by OS/capabilities; multicast auto-join defaults may surprise users.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstmultiudpsink.h`
- **Purpose:** Declares `GstMultiUDPSink`, `GstUDPClient`, and public methods/signals.
- **Important symbols/config:** Client ref/add counters, per-client stats fields, v4/v6 unique/all counters, preallocated vector/map/message scratch buffers.
- **Dependencies:** `GstBaseSink`, `gio`, UDP net utils.
- **Integration role:** ABI surface used by `udpsink` subclass and applications invoking action methods/signals.
- **Risks/notes:** Many mutable fields are runtime-hot; correct locking/ref discipline is essential for safe extensions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudp.c`
- **Purpose:** Plugin entrypoint for UDP module.
- **Important symbols/config:** `plugin_init()` registers `udpsink`, `multiudpsink`, `dynudpsink`, `udpsrc`; `GST_PLUGIN_DEFINE` metadata (`"transfer data via UDP"`).
- **Dependencies:** GStreamer plugin registration macros and per-element register declarations.
- **Integration role:** Bridges compiled library to runtime plugin discovery/registration.
- **Risks/notes:** Registration success is OR-aggregated; behavior depends on macro return semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpelement.c`
- **Purpose:** One-time shared init for UDP elements.
- **Important symbols/config:** `udp_element_init()` calls `gst_net_address_meta_get_info()` under `g_once_init_enter/leave`.
- **Dependencies:** GStreamer net meta API and GLib one-time init primitives.
- **Integration role:** Ensures `GstNetAddressMeta` type info is ready for multi-threaded use across UDP elements.
- **Risks/notes:** Small but critical thread-safety bootstrap hook.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpelements.h`
- **Purpose:** Shared declarations for UDP plugin internals.
- **Important symbols/config:** `udp_element_init()` declaration and `GST_ELEMENT_REGISTER_DECLARE(...)` for all four elements.
- **Dependencies:** GStreamer core headers/config.
- **Integration role:** Common include to keep element registration wiring consistent.
- **Risks/notes:** Low complexity; mostly compile-time glue.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpnetutils.c`
- **Purpose:** URI and multicast-source parsing helpers used by UDP src/sink code.
- **Important symbols/config:** `gst_udp_parse_uri()` validates `udp://`, extracts host/port and optional query `multicast-source`; `gst_udp_parse_multicast_source()` parses `+/-` source filters, currently only positive entries are stored.
- **Dependencies:** GStreamer URI API, GLib string/container utilities.
- **Integration role:** Centralizes URI normalization and multicast source list parsing for `udpsrc`/`udpsink`.
- **Risks:** Negative (`-`) filters are parsed but effectively ignored; malformed/ambiguous source strings may silently degrade to partial behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpnetutils.h`
- **Purpose:** Public prototypes for UDP net utility helpers.
- **Important symbols/config:** Declarations for `gst_udp_parse_uri` and `gst_udp_parse_multicast_source`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared contract between src/sink implementation units.
- **Risks/notes:** Header is straightforward; behavior caveats live in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpsink.c`
- **Purpose:** `udpsink` convenience element: single-host/single-port wrapper over `GstMultiUDPSink`.
- **Important symbols/config:** Properties `host`, `port`; URI handler (`udp://...`) support; initialization adds exactly one client to parent multi-sink list.
- **Dependencies:** Inherits multiudpsink behavior, uses UDP URI parser utility.
- **Integration role:** Simplifies common “send to one destination” pipelines while reusing multi-client transport logic.
- **Risks:** Property updates remove then re-add client; invalid URI or transient config order may briefly leave no destination.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpsink.h`
- **Purpose:** Declares `GstUDPSink` type extending `GstMultiUDPSink`.
- **Important symbols/config:** Stores `host`, `port`, cached `uri`.
- **Dependencies:** `gstmultiudpsink.h`, UDP net utils.
- **Integration role:** ABI for single-destination sink element.
- **Risks/notes:** Thin wrapper; most behavior/risk inherited from multiudpsink.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpsrc.c`
- **Purpose:** `udpsrc` live source that receives UDP packets (unicast/multicast), exposes sender metadata, timeout signaling, and optional socket timestamp-to-DTS mapping.
- **Important symbols/config:** Rich property set (`port`, `address`/deprecated `multicast-group`, `multicast-iface`, `socket`, `buffer-size`, `timeout`, `skip-first-bytes`, `reuse`, `loop`, `retrieve-sender-address`, `mtu`, `socket-timestamp`, `multicast-source`, etc.); URI handler for `udp://`.
- **Core flow:** `open()` allocates/uses socket, binds, configures buffer/socket options, joins multicast (including SSM via source list), enables pktinfo/timestamp cmsgs when available; `fill()` waits/receives with cancellable, validates multicast destination via control messages, resizes buffer, attaches `GstNetAddressMeta`; `close()` leaves groups and closes/unrefs resources.
- **Dependencies:** GStreamer pushsrc/base APIs, net address meta, GLib/GIO sockets/resolver/cancellable, extensive OS socket-option support macros.
- **Integration role:** Primary UDP ingress for RTP or custom payload pipelines; pairs naturally with `udpsink`/`multiudpsink` and downstream depayloaders/decoders.
- **Risks:** High platform variability (pktinfo/timestamp/socket opts), multicast interface/source configuration complexity, and subtle timebase assumptions for DTS adjustment from `SO_TIMESTAMPNS`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/gstudpsrc.h`
- **Purpose:** Declares `GstUDPSrc` type and socket timestamp enum API.
- **Important symbols/config:** Hot-path fields for socket/address/cancellable and receive behavior; configuration/state for multicast/source filtering, MTU pool sizing, extra memory, URI.
- **Dependencies:** `GstPushSrc`, GIO.
- **Integration role:** ABI surface for UDP source configuration and plugin API enum (`GstSocketTimestampMode`).
- **Risks/notes:** Structure includes many mutable runtime fields; modifications require careful lifecycle and threading review.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/udp/meson.build`
- **Purpose:** Build definition for UDP plugin library.
- **Important symbols/config:** Source/header lists, doc source aggregation into `plugin_sources`, feature gate `if get_option('udp').disabled()`, shared library target `gstudp`.
- **Dependencies:** Links against `gst_dep`, `gstbase_dep`, `gstnet_dep`, `gio_dep`; uses shared plugin install dir and common compile args.
- **Integration role:** Registers UDP module as one plugin artifact in `gst-plugins-good`.
- **Risks/notes:** Feature option controls full subdir skip; dependency/link changes here affect all UDP elements simultaneously.

**Cross-file study notes**
- `multiudpsink` is the core send engine; `udpsink` and `dynudpsink` are specialized front-ends.
- `udpsrc` and `dynudpsink` connect via `GstNetAddressMeta` for sender/destination-aware routing patterns.
- Most operational complexity is in socket lifecycle, multicast semantics, and cancellation behavior across state transitions.

