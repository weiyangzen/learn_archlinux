## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspsrc.c` (chunk 1/2)

### Purpose
Implements `rtspsrc`, a `GstBin` RTSP client source element that negotiates RTSP sessions, builds per-stream RTP/RTCP pipelines, and exposes dynamic `stream_%u` source pads. This chunk covers class/property/signal setup, stream creation/configuration, transport wiring (UDP/multicast/TCP/interleaved), auth/connect/send-receive plumbing, seek/event/query handling, and part of SETUP orchestration.

### Important Symbols and Configuration
- Type/registration:
  - `G_DEFINE_TYPE_WITH_CODE (GstRTSPSrc, ..., GST_TYPE_BIN)` with `GstURIHandler`.
  - Element registered as `"rtspsrc"`.
- Core enums/types:
  - Timeout cause (`GstRTSPSrcTimeoutCause`), buffer mode, NTP time source, backchannel mode, NAT method.
- Command state machine:
  - `CMD_OPEN/PLAY/PAUSE/CLOSE/WAIT/RECONNECT/LOOP/GET_PARAMETER/SET_PARAMETER`.
  - Loop control via `pending_cmd`, `busy_cmd`, `gst_rtspsrc_loop_send_cmd*`.
- Major properties (large surface area):
  - Transport/protocol/timeouts: `protocols`, `timeout`, `tcp-timeout`, `udp-reconnect`, `latency`.
  - Clock/sync: `ntp-sync`, `ntp-time-source`, `rfc7273-sync`, `max-ts-offset*`, `tcp-timestamp`.
  - Security: `tls-validation-flags`, `tls-database`, `tls-interaction`, `accept-certificate` signal.
  - Interop/compat: `ignore-x-server-reply`, `force-non-compliant-url`, `default-rtsp-version`.
  - ONVIF/backchannel: `onvif-mode`, `backchannel`, `backchannel-http-method`, push-backchannel signals.
  - MIKEY/SRTP: `client-managed-mikey`, `request-rtp-key`, `request-rtcp-key`, `set-mikey-parameter`, `remove-key`, `invalidate-key`, `soft-limit`, `hard-limit`.
- Validation helpers:
  - `validate_set_get_parameter_name()` blocks whitespace/control chars in RTSP parameter names.
- Per-stream structures:
  - PT map (`PtMapItem`) via `GArray`, SDP-derived caps/profile/bandwidth/connection/control URL.
- SDP processing:
  - Parses bandwidth (`AS/RR/RS`), connection (IP4/IP6/multicast), payload formats, key-mgmt (MIKEY), global+media attributes into caps.

### Dependencies
- GStreamer subsystems:
  - RTSP (`GstRTSPMessage`, `GstRTSPConnection`, auth/transport parsing),
  - SDP/MIKEY,
  - RTP stack (`rtpbin` manager behavior),
  - core pads/events/queries/tasks/flow combiner.
- Runtime elements created dynamically:
  - `udpsrc`, `udpsink`, `appsrc`/`fakesrc`, `srtpdec`, `srtpenc`, `rtprtxreceive`, `fakesink`, transport manager (`rtpbin`-like).
- GLib/GIO:
  - mutexes/conds/rec-mutex, URI/IP parsing, TLS objects and callbacks.

### Integration Role
- Acts as orchestration layer between RTSP control plane and RTP data plane:
  - RTSP request/response loop (`gst_rtspsrc_loop_{udp,interleaved}`),
  - stream lifecycle from SDP -> SETUP -> PLAY -> dynamic pads/events,
  - forwards/rewrites events (notably stream-start IDs and seek seqnums),
  - connects manager signals (`pad-added`, `request-pt-map`, session callbacks).
- Exposes app extension hooks:
  - stream selection, SDP mutation (`on-sdp`), outgoing request interception (`before-send`), server-request handling, custom cert policy, SRTP key management.

### Risks and Edge Cases
- Concurrency complexity:
  - multiple locks (`state_rec_lock`, stream lock, connection send/recv locks, flow combiner lock); race/deadlock risk if callbacks perform state changes (docs warn against this).
- Transport fallback behavior:
  - UDP timeout -> TCP reconnect path depends on `need_activate` and protocol masks; subtle state transitions.
- Compatibility toggles:
  - `force-non-compliant-url`, `ignore-x-server-reply`, ONVIF/HTTP tunnel backchannel fallback can fix broken servers but may hide protocol issues.
- Security footguns:
  - relaxing TLS validation flags is dangerous; cert-accept signal can override failed validation.
- SRTP keying:
  - client-managed MIKEY path is complex; missing/invalid caps or mixed MKI/non-MKI can break decryption/rekeying.
- Dynamic pad behavior:
  - ignores `GST_FLOW_NOT_LINKED` before `no-more-pads`; intentional but can mask downstream linking mistakes during startup.

### Study Notes
- This is a partial file (chunk ends mid `gst_rtspsrc_setup_streams_start()` loop at `goto next_pr...`), so final SETUP negotiation, PLAY/PAUSE/CLOSE request construction, and remaining state machine details are in chunk 2.
- To continue analysis, focus next on:
  - completion of transport retry logic and protocol downgrade order,
  - DESCRIBE/SETUP/PLAY request assembly and response parsing,
  - state transitions (`change_state`, open/play/pause/close implementations),
  - teardown/cleanup behavior during errors and reconnects.
