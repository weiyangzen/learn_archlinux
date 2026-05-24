# Research: sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetcontrolmessagemeta.c

Source group: `group-025265-8334da986dd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnet.h`
- **Purpose:** Small umbrella header for core net clocking/address APIs.
- **Important symbols/config:** Includes `net-prelude.h` and public headers for address meta, client clock, time packet, time provider.
- **Dependencies:** `gst/net/*` headers.
- **Integration role:** Lets users include one header for common net-clock features without pulling full `net.h`.
- **Risks:** Minimal; mostly include-order/ABI exposure risk if underlying headers change.
- **Study notes:** Compare with `net.h` (broader include set including control message meta, utils, PTP).

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetaddressmeta.c`
- **Purpose:** Implements `GstNetAddressMeta` buffer metadata carrying a `GSocketAddress`.
- **Important symbols/config:** `gst_net_address_meta_api_get_type()`, `gst_net_address_meta_get_info()`, `gst_buffer_add_net_address_meta()`, `gst_buffer_get_net_address_meta()`.
- **Dependencies:** GStreamer meta API (`gst_meta_register`), GLib atomics (`g_once_init_*`), GIO `GSocketAddress`.
- **Integration role:** Network elements can preserve sender/receiver address alongside payload buffers.
- **Risks:** Requires valid `GSocketAddress`; transform always copies metadata, so propagation is broad by design.
- **Study notes:** Lifetime handled via `g_object_ref/unref`; transform ignores transform type intentionally.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetaddressmeta.h`
- **Purpose:** Public API/type declaration for address metadata.
- **Important symbols/config:** `struct _GstNetAddressMeta`, `GST_NET_ADDRESS_META_API_TYPE`, `GST_NET_ADDRESS_META_INFO`, add/get helper functions.
- **Dependencies:** `gst/gst.h`, `gio/gio.h`, `net-prelude.h`.
- **Integration role:** ABI contract used by plugins/elements to attach/query socket address metadata on `GstBuffer`.
- **Risks:** ABI-sensitive struct layout (public `GstMeta` struct extension).
- **Study notes:** API marks transfer-none returns; caller must not unref meta-owned address directly.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetclientclock.c`
- **Purpose:** Implements network-synchronized client clocks (`GstNetClientClock`, `GstNtpClock`) and internal shared polling clock logic.
- **Important symbols/config:**  
  - Internal type: `GstNetClientInternalClock` with socket/thread/cancellation state.  
  - Public types: `GstNetClientClock`, `GstNtpClock`.  
  - Properties: `address`, `port`, `round-trip-limit`, `minimum-update-interval`, `base-time`, `bus`, `qos-dscp`, internal-clock exposure.
  - Algorithms: RTT filtering, median prefilter, regression via `gst_clock_add_observation_unapplied`, discontinuity clamping.
  - Cache: global `ClockCache` list allowing reuse of one internal clock per `(address,port)`.
- **Dependencies:** GStreamer clock API/calibration, GIO UDP sockets/resolver/cancellable/threading, `gstnettimepacket`, private `gstntppacket`, `gstnetutils` DSCP setter.
- **Integration role:** Client-side time sync for pipelines; can sync against GStreamer net time provider or NTPv4 server; optional bus stats emission.
- **Risks:**  
  - Network jitter/asymmetry can degrade calibration despite filters.  
  - Shared internal clock state across multiple client instances can cause coupled behavior (limits/bus/qos merged in cache).  
  - Corruption path (`remote time reverted`) forces unsynced state.
- **Study notes:** Key behavior is “update only when plausibly synced” plus periodic forced update after skipped samples; inspect stats structure `gst-netclock-statistics` for diagnostics.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetclientclock.h`
- **Purpose:** Public declarations for `GstNetClientClock` and `GstNtpClock`.
- **Important symbols/config:** GType macros, constructors `gst_net_client_clock_new()` / `gst_ntp_clock_new()`, `gst_net_client_clock_deinit()` (test/support cleanup).
- **Dependencies:** `gstsystemclock`, `net-prelude.h`.
- **Integration role:** Main app-facing API for network clock sources.
- **Risks:** `deinit` impacts global cache; should be used carefully outside test contexts.
- **Study notes:** `GstNtpClock` typedef aliases the same underlying struct/class as net client clock.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetcontrolmessagemeta.c`
- **Purpose:** Implements metadata to carry ancillary socket control messages (`GSocketControlMessage`) with buffers.
- **Important symbols/config:** API type/info getters, `gst_buffer_add_net_control_message_meta()`, always-copy transform.
- **Dependencies:** GStreamer meta API, GIO socket control messages.
- **Integration role:** Enables socket sources/sinks to transmit/retain ancillary data (credentials, FDs, etc.) together with media buffers.
- **Risks:** Ancillary message validity/type must be handled by consuming element; transform copies unconditionally.
- **Study notes:** Similar design pattern to `gstnetaddressmeta.c`; no getter function besides macro in header.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetcontrolmessagemeta.h`
- **Purpose:** Public declaration of net control message metadata.
- **Important symbols/config:** `struct _GstNetControlMessageMeta`, API/INFO macros, `gst_buffer_add_net_control_message_meta`, macro getter `gst_buffer_get_net_control_message_meta`.
- **Dependencies:** `gst/gst.h`, `gio/gio.h`.
- **Integration role:** Public ABI for elements that handle ancillary socket metadata.
- **Risks:** Macro getter does unchecked cast from meta lookup; caller should validate presence.
- **Study notes:** Uses same “origin” meta tag pattern as other net metas.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnettimepacket.c`
- **Purpose:** Implements simple 16-byte UDP packet format for GStreamer net clock exchange.
- **Important symbols/config:** `GstNetTimePacket` boxed type; `new/copy/free/serialize/receive/send`; fixed size `GST_NET_TIME_PACKET_SIZE`.
- **Dependencies:** GLib/GIO sockets, GStreamer endian/time macros.
- **Integration role:** Wire format used by `GstNetTimeProvider` and non-NTP branch of `GstNetClientClock`.
- **Risks:**  
  - Assumes full datagram length; short packets are hard errors.  
  - `send` toggles socket blocking mode, which may interact with shared socket use patterns.
- **Study notes:** Contains FIXME about avoidable heap alloc on serialization path.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnettimepacket.h`
- **Purpose:** Public API/struct for net time packet.
- **Important symbols/config:** `GST_NET_TIME_PACKET_SIZE=16`, `struct _GstNetTimePacket{local_time,remote_time}`, send/receive/serialize functions.
- **Dependencies:** `gio/gio.h`, GStreamer types.
- **Integration role:** Reusable helper for custom net-clock-compatible components.
- **Risks:** Public struct exposes direct field writes; protocol compatibility depends on consistent 64-bit time assumptions.
- **Study notes:** Includes autoptr cleanup definition.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnettimeprovider.c`
- **Purpose:** Implements server-side time provider that exposes a `GstClock` over UDP.
- **Important symbols/config:** `GstNetTimeProvider` (`GInitable`), properties `address`, `port`, `clock`, `active`, `qos-dscp`; start/stop thread lifecycle.
- **Dependencies:** GIO sockets/thread/cancellable, `gstnettimepacket`, `gstnetutils`.
- **Integration role:** Counterpart to `GstNetClientClock`; responds to incoming packets with current clock time.
- **Risks:**  
  - Thread/socket lifecycle correctness is critical (stop must cancel/join).  
  - `active` false drops replies while socket still receives traffic.  
  - Address parsing errors fail init.
- **Study notes:** Supports IPv4/IPv6 parse by `g_inet_address_new_from_string`; updates actual bound address/port properties when kernel assigns port 0.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnettimeprovider.h`
- **Purpose:** Public API for net time provider object.
- **Important symbols/config:** GType macros and `gst_net_time_provider_new(clock,address,port)`.
- **Dependencies:** `gst/gst.h`, `net-prelude.h`.
- **Integration role:** App-level entry to publish pipeline/system clock over network.
- **Risks:** Constructed object may be `NULL` on init failure; caller must handle.
- **Study notes:** Object is opaque; operational control primarily via GObject properties.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetutils.c`
- **Purpose:** Utility for setting socket QoS DSCP/TOS bits.
- **Important symbols/config:** `gst_net_utils_set_socket_tos(GSocket*, gint qos_dscp)`.
- **Dependencies:** OS socket options (`IP_TOS`, optionally `IPV6_TCLASS`), GIO socket fd extraction.
- **Integration role:** Used by net client/provider to apply traffic class preferences dynamically.
- **Risks:** Platform-dependent availability; failure logs error but caller may continue unsafely assuming QoS set.
- **Study notes:** Masks to 6-bit DSCP then shifts into DS field (`<<2`).

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstnetutils.h`
- **Purpose:** Public declaration of net utility helper(s).
- **Important symbols/config:** Exported `gst_net_utils_set_socket_tos`.
- **Dependencies:** GLib/GIO + net prelude.
- **Integration role:** Shared utility API for net-related modules/plugins.
- **Risks:** Very thin API surface; behavior highly OS-dependent.
- **Study notes:** Since 1.18 per source docs.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstntppacket.c`
- **Purpose:** Private NTPv4 packet parse/serialize/send/receive helper for NTP clock mode.
- **Important symbols/config:** `GstNtpPacket` boxed type; NTP timestamp conversions; KOD handling (`DENY`, `RATE`, unknown), version check (`v4` only).
- **Dependencies:** GIO sockets, GStreamer time helpers, internal error quark `GST_NTP_ERROR`.
- **Integration role:** Used by `GstNetClientClock` in `is_ntp` mode to speak NTP wire protocol.
- **Risks:**  
  - Private API; compatibility expectations are internal only.  
  - Poll-interval interpretation is constrained (>=3 treated invalid).  
  - Same alloc/free serialization inefficiency as net time packet.
- **Study notes:** NTP packet size fixed at 48 bytes; handles Kiss-o’-Death semantics explicitly.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstntppacket.h`
- **Purpose:** Internal header for NTP packet support.
- **Important symbols/config:** `GST_NTP_PACKET_SIZE=48`, `GstNtpPacket` fields (`origin/receive/transmit/poll_interval`), internal-only function declarations and error enum.
- **Dependencies:** `gst/gst.h`, `gio/gio.h`.
- **Integration role:** Encapsulates NTP wire details for net clock internals.
- **Risks:** Header guard end comment mismatch (`__GST_NET_TIME_PACKET_H__`) is cosmetic but potentially confusing during audits.
- **Study notes:** Functions marked `G_GNUC_INTERNAL`; not part of public ABI.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstptpclock.c`
- **Purpose:** Full PTP (IEEE1588) client subsystem and `GstPtpClock` implementation, including helper-process orchestration and domain/master selection.
- **Important symbols/config:**  
  - Compile-time behavior flags: `USE_RUNNING_AVERAGE_DELAY`, `USE_MEASUREMENT_FILTERING`, `USE_OPPORTUNISTIC_CLOCK_SELECTION`, `USE_ONLY_SYNC_WITH_DELAY`, `USE_MEDIAN_PRE_FILTERING`.  
  - Global subsystem state: init/deinit, helper subprocess pipes, worker thread/mainloop.  
  - Message parsing: PTP header + ANNOUNCE/SYNC/FOLLOW_UP/DELAY_RESP.  
  - Domain model: `PtpDomainData`, `PtpPendingSync`, `PtpAnnounceSender`, best-master selection logic.  
  - Public API: `gst_ptp_init[_full]`, `gst_ptp_deinit`, `gst_ptp_clock_new`, statistics callback add/remove.
- **Dependencies:** GStreamer clock/base utilities, GLib async I/O/main loop/hooks/subprocess, platform-specific relocation/path logic (`dladdr`, Win32).
- **Integration role:** Provides precise network clock sync via privileged helper (ports <1024), plus per-domain clocks consumed by pipelines.
- **Risks:**  
  - High complexity and many asynchronous state machines (parser, pending sync queue, cleanup timers).  
  - Global mutable state with locks/conds can cause subtle lifecycle races if misused by callers (init/deinit timing).  
  - Behavior depends on helper process availability and environment vars (`GST_PTP_HELPER*`).
- **Study notes:** Statistics hook API is key observability surface; clock only syncs after domain clock availability and master selection maturity.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/gstptpclock.h`
- **Purpose:** Public API for PTP subsystem and `GstPtpClock`.
- **Important symbols/config:** init/deinit/support checks; clock constructor; `GST_PTP_CLOCK_ID_NONE`; statistics structure-name constants and callback API.
- **Dependencies:** `gstsystemclock`, `net-prelude.h`.
- **Integration role:** Entry point for applications requiring PTP domain synchronization.
- **Risks:** Global subsystem semantics mean caller ordering matters (init/deinit while clocks alive).
- **Study notes:** Callback can self-remove by returning `FALSE`; stats payload schema documented inline.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/meson.build`
- **Purpose:** Build/install/packaging definition for `gstnet` library.
- **Important symbols/config:**  
  - Sources/headers lists (`gst_net_sources`, `gst_net_headers`).  
  - Library build flags include `-DBUILDING_GST_NET` and `G_LOG_DOMAIN`.  
  - Dependencies: `gio_dep`, `gst_base_dep`, `dl_dep`, `network_deps`.  
  - pkg-config package: `gstreamer-net-1.0`.  
  - GIR generation config and override dependency.
- **Dependencies:** Meson, GStreamer core build vars/macros.
- **Integration role:** Produces shared lib `gstnet-<api_version>` and installs public headers/introspection metadata.
- **Risks:** Missing/conditional deps (e.g., `dl_dep`, network deps, GIR/static conditions) affect feature availability.
- **Study notes:** `net.h` and `net-prelude.h` are installed as part of public development surface.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/net-prelude.h`
- **Purpose:** Export/import macro prelude for `gst-net` symbols.
- **Important symbols/config:** `GST_NET_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_NET`, else `GST_API_IMPORT`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Centralizes visibility annotations across all net public headers.
- **Risks:** Incorrect compile definitions could break symbol visibility.
- **Study notes:** Standard GStreamer prelude pattern.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/net/net.h`
- **Purpose:** Top-level single-include header for full gst-net public API.
- **Important symbols/config:** Includes prelude + all major net headers (`gstnet`, metas, client/time/provider/utils/PTP).
- **Dependencies:** All public `gst/net/*.h` included.
- **Integration role:** Recommended include for consumers needing broad gst-net functionality.
- **Risks:** Broad include can increase compile coupling; API surface changes propagate quickly.
- **Study notes:** Complements narrower `gstnet.h`; `net.h` is the full convenience umbrella.

