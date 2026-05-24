# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-thread-pool.h

Source group: `group-025152-f94c87edf28a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-stream.c`

- **Purpose**
  - Core implementation of `GstRTSPStream`: owns RTP/RTCP sender+receiver plumbing for one media stream, across UDP unicast, UDP multicast, and TCP interleaved transport.
  - Manages lifecycle (`join_bin`/`leave_bin`), transport add/remove, socket allocation, SRTP/MIKEY, RTX/ULPFEC helpers, and stream blocking/unblocking behavior.

- **Important symbols / configuration**
  - `GstRTSPStreamPrivate`: very large state holder (pads, sockets, sinks/sources, transport list/cache, SRTP keys, RTX/FEC config, blocking state, thread sync primitives).
  - Defaults: `DEFAULT_PROTOCOLS` (`UDP|UDP_MCAST|TCP`), `DEFAULT_ENABLE_RTCP=TRUE`, `DEFAULT_MAX_MCAST_TTL=255`, rate-control enabled.
  - Transport flow control:
    - TCP: per-transport backlog via `GstRTSPStreamTransport`, send thread (`send_func`), `send_cookie`+`send_cond`.
    - Cached TCP transport array via `tr_cache`/cookie.
  - Network config APIs: MTU, DSCP (`qos-dscp`), multicast iface, max TTL, bind multicast address, address pool reservation/acquisition.
  - RTP state APIs: `get_rtpinfo`, rate/applied-rate, seqnum offset/current seqnum, sockets getters.
  - Security/reliability: SRTP encoder/decoder requests, MIKEY keymgmt parsing, retransmission (`rtprtxsend/receive`), ULPFEC encoder/decoder setup.
  - Blocking probes: `rtp_pad_blocking`, `rtcp_pad_blocking`, one-shot `drop_probe`, early RTCP block/unblock.

- **Dependencies**
  - GLib/GObject/GIO (`GMutex`, `GCond`, `GThread`, `GSocket`, `GThreadPool`, `GHashTable`).
  - GStreamer core + app + RTP (`appsink/appsrc`, `gstrtpbuffer`, pad probes, sticky events, segment queries).
  - RTSP server internals (`rtsp-stream-transport`, address pool, session/media integration).

- **Integration role**
  - Sits between media pipeline (`payloader` + pads + `rtpbin`) and RTSP transport/session layer.
  - Consumed by `GstRTSPMedia`/server setup path to materialize per-stream transport endpoints and runtime transport switching.
  - Emits SRTP-related signals so higher layers can customize crypto elements.

- **Risks / caveats**
  - Complexity + concurrency: multiple locks (`lock`, `send_lock`) and async callbacks; lock-order mistakes are a maintenance hazard.
  - Lifecycle sensitivity: many APIs assume `joined_bin != NULL`; misuse can return errors or no-ops.
  - Backpressure handling drops slow TCP transports when backlog push fails; can disconnect lagging clients by design.
  - Address allocation FIXME notes indicate known multicast/unicast reservation gap.
  - Header/API mismatch to verify: `gst_rtsp_stream_get_ulpfec_enabled()` is declared in header but not visible in provided `.c` excerpt.

- **Study notes**
  - Read in slices: lifecycle (`join/leave`), transport update path (`update_transport`), TCP send path (`handle_new_sample`/`send_func`), then socket allocation (`alloc_ports_one_family`).
  - Pay attention to “must be called with lock / without lock” comments; they encode critical invariants.


## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-stream.h`

- **Purpose**
  - Public API for `GstRTSPStream` object configuration, transport management, querying, and auxiliary RTP features.

- **Important symbols / configuration**
  - Type macros and opaque structs (`GstRTSPStream`, class/private).
  - API surface includes:
    - Transport/profile/protocol control.
    - Address pool + multicast APIs.
    - Join/leave bin lifecycle.
    - RTP/RTCP receive injection for TCP interleaving.
    - Socket getters (unicast/multicast).
    - Blocking/seek/position/stop/rate/rtpinfo queries.
    - SRTP key update and keymgmt handling.
    - RTX/ULPFEC/rate-control settings.
    - Transport filter callback typedef (`GstRTSPStreamTransportFilterFunc`).

- **Dependencies**
  - GStreamer core, RTSP types, GIO sockets, and peer RTSP-server headers (`transport`, `address-pool`, `session`, `media`).

- **Integration role**
  - Contract used by RTSP media/session/server code and external embedders to manipulate per-stream transport behavior.

- **Risks / caveats**
  - Broad API with many state-dependent calls; callers must respect preconditions (often “joined” and valid transport family).
  - Declared `gst_rtsp_stream_get_ulpfec_enabled()` needs implementation confirmation in corresponding sources.

- **Study notes**
  - Map each API to implementation clusters in `rtsp-stream.c` to understand required call ordering.


## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-thread-pool.c`

- **Purpose**
  - Implements reusable RTSP server thread infrastructure:
    - `GstRTSPThread` miniobject (context+loop).
    - `GstRTSPThreadPool` object for issuing/reusing client/media threads.

- **Important symbols / configuration**
  - `GstRTSPThreadImpl`: wraps `GstRTSPThread`, adds atomic `reused` counter and idle `GSource` for quit.
  - `DEFAULT_MAX_THREADS=1`; pool property `max-threads`:
    - `0`: no client threads.
    - `-1`: unlimited.
    - `>0`: bounded client thread reuse queue.
  - `default_get_thread()`:
    - Client threads may be recycled from queue using `gst_rtsp_thread_reuse`.
    - Media threads are always newly created.
  - Lazy static class `GThreadPool *pool` initialization in `gst_rtsp_thread_pool_get_thread()`.
  - `do_loop()` handles thread enter/leave hooks and queue removal on loop exit.

- **Dependencies**
  - GLib mainloop/threadpool primitives, GObject, GStreamer miniobject utilities.

- **Integration role**
  - Shared infra used by RTSP client/media handling to provide per-purpose `GMainContext` execution environments.

- **Risks / caveats**
  - Global class-level `GThreadPool` means process-wide shared execution backend for this type; cleanup ordering matters in tests (`gst_rtsp_thread_pool_cleanup`).
  - Reuse counter correctness is critical; bad stop/reuse pairing can leak running loops or retire threads unexpectedly.

- **Study notes**
  - Follow refcount transitions (`new` → `reuse` → `stop`) to understand lifetime; this is the core correctness axis.


## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-thread-pool.h`

- **Purpose**
  - Public declarations for thread miniobject + thread-pool object and subclass hooks.

- **Important symbols / configuration**
  - `GstRTSPThreadType` enum: `CLIENT`, `MEDIA`.
  - `GstRTSPThread` fields are public (`type`, `context`, `loop`) though managed via miniobject ref/unref.
  - `GstRTSPThreadPoolClass` virtuals:
    - `get_thread`, `configure_thread`, `thread_enter`, `thread_leave`.
  - Exposed control/query APIs: `set/get_max_threads`, `get_thread`, `cleanup`.

- **Dependencies**
  - Includes `rtsp-client.h` for `GstRTSPContext`, GStreamer core.

- **Integration role**
  - Extension point for custom scheduling/thread policy in RTSP server subclasses.

- **Risks / caveats**
  - Subclass overrides must preserve base threading/refcount semantics; broken overrides can destabilize pool lifecycle.

- **Study notes**
  - Compare each vfunc contract with `rtsp-thread-pool.c` default behavior before extending.


## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-token.c`

- **Purpose**
  - Implements `GstRTSPToken`, a miniobject-backed authorization container around `GstStructure`.

- **Important symbols / configuration**
  - `GstRTSPTokenImpl` embeds `GstRTSPToken` + `GstStructure *`.
  - Copy/free semantics:
    - Deep-copy structure in `_gst_rtsp_token_copy`.
    - `gst_structure_set_parent_refcount` ties writability/lifetime to miniobject refcount.
  - Constructors: `new_empty`, variadic `new`, `new_valist`.
  - Mutation/access helpers:
    - `set_string`, `set_bool`, `writable_structure`.
    - `get_structure`, `get_string`, `is_allowed` (boolean field check).

- **Dependencies**
  - GStreamer miniobject + `GstStructure`; consumed by RTSP auth/permissions layer.

- **Integration role**
  - Token instance is attached to authenticated requests and queried by auth policy code for role/permission fields.

- **Risks / caveats**
  - Mutators require writable token; callers holding shared refs must use copy-on-write conventions.
  - Field schema is policy-defined externally, so semantic validation is outside this module.

- **Study notes**
  - Treat this as a typed dictionary with miniobject lifetime guarantees, not as a policy engine.


## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-token.h`

- **Purpose**
  - Public API for opaque `GstRTSPToken` creation, refcounting, and field access.

- **Important symbols / configuration**
  - Miniobject type macros and inline `ref/unref`.
  - Constructors and getters/setters for structure/string/bool permissions.
  - `gst_rtsp_token_is_allowed()` is the convenience check used by higher-level auth logic.

- **Dependencies**
  - Includes `rtsp-auth.h` to align with authentication integration.

- **Integration role**
  - Defines the stable token contract for auth components (`GstRTSPAuth`, permissions checks).

- **Risks / caveats**
  - API is intentionally generic; inconsistent field naming across auth policies can cause subtle authorization mismatches.

- **Study notes**
  - Cross-reference with `rtsp-auth` and `rtsp-permissions` to understand real field conventions (roles/capabilities).

