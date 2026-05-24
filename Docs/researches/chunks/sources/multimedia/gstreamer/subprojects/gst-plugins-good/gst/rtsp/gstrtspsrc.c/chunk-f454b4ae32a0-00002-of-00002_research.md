### Chunk Notes: `gstrtspsrc.c` (`chunk-f454b4ae32a0-00002-of-00002`)

**Purpose**
- Implements the core RTSP control-plane lifecycle for `rtspsrc`: `SETUP` handling/fallback, SDP retrieval/parsing, `PLAY/PAUSE/TEARDOWN`, URI handling, RTSP parameter methods, worker-thread command loop, and verbose RTSP/SDP debug dumping.
- This chunk is the main stateful orchestration layer between network RTSP signaling and downstream RTP session/caps configuration.

**Important symbols and configuration**
- Session/setup flow: `gst_rtspsrc_setup_streams_start(...)`, transport retry logic, `pipelined_request_id` for RTSP 2.0 pipelined `SETUP`.
- Security/key mgmt: `gst_rtspsrc_stream_make_renew_keymgmt`, `set_mikey_parameter`, `manage_key` (`remove-key` / `invalidate-key` on `srtpdec`), `client_managed_mikey` SDP rewriting.
- Time/range/clock: `gst_rtspsrc_parse_range`, `gen_range_header`, `gst_rtspsrc_parse_gst_clock`, `gst_rtspsrc_get_float`.
- Playback metadata: `gst_rtspsrc_parse_rtpinfo` (RTSP 1.0 and 2.0 formats), `gst_rtspsrc_handle_rtcp_interval`, `clear_rtp_base`.
- Lifecycle/state: `gst_rtspsrc_open`, `gst_rtspsrc_close`, `gst_rtspsrc_play`, `gst_rtspsrc_pause`, `gst_rtspsrc_change_state`, `gst_rtspsrc_start/stop`, `gst_rtspsrc_thread`.
- URI interface: `gst_rtspsrc_uri_set_uri` supports both `rtsp://...` and `rtsp-sdp://...`.
- Control options touched in logic: ONVIF backchannel headers, `onvif_mode`, `onvif_rate_control`, trickmode flags, transport/protocol masks, seek style/range/speed/scale headers.

**Dependencies**
- GStreamer core/event/state APIs (`GstElement`, `GstTask`, `GstSegment`, messages/events).
- GStreamer RTSP/SDP APIs (`GstRTSPMessage`, headers/methods/status, `GstSDPMessage`).
- SRTP/MIKEY (`GstMIKEYMessage`, SDP key-mgmt generation).
- Network clock (`gst_net_client_clock_new`) for server-provided clock sync.
- GLib primitives (`GList`, `GQueue`, locks/conds, string utilities, `GDateTime`).

**Integration role**
- Bridges negotiated SDP/RTSP server behavior into concrete stream objects and caps (seq/time base, range, RTCP interval).
- Coordinates async command execution (`CMD_OPEN/PLAY/PAUSE/CLOSE/RECONNECT/GET_PARAMETER/SET_PARAMETER`) through a single task thread with lock/queue discipline.
- Handles server quirks and non-compliance via retries, protocol fallback, URL rewriting attempts, and graceful downgrades when advertised capabilities fail.

**Risks and edge cases**
- Complex fallback paths (`goto retry`, protocol mask iteration, redirect restart) can be regression-prone and hard to reason about.
- `RTP-Info` parser is hand-rolled and strict; malformed quoted/escaped values can fail parsing and lose timing/seq bootstrap.
- Concurrency sensitivity: stream lookup + key operations rely on `GST_OBJECT_LOCK`; ordering mistakes could cause races around state/key updates.
- Non-compliant server workarounds (control URL reconstruction, seekability reset) intentionally trade correctness assumptions for compatibility.
- Segment/range behavior differs for reverse playback and ONVIF clock ranges; subtle bugs can affect seek position/duration reporting.
- Large error-surface with many early exits; correctness depends on consistent `gst_rtsp_message_unset`, connection close, and state reset paths.

**Study notes**
- Read this chunk as three pipelines: signaling (`OPTIONS/DESCRIBE/SETUP/PLAY/PAUSE/TEARDOWN`), timing metadata (`Range/RTP-Info/RTCP-Interval`), and async command/state machine.
- For debugging real issues, enable `GST_LEVEL_LOG` to leverage `gst_rtspsrc_print_rtsp_message` and `gst_rtspsrc_print_sdp_message`; these functions expose exact wire-level headers/body and parsed SDP fields.
- Pay special attention to RTSP 2.0 branches (pipelined setup and RTP-Info format) vs RTSP 1.0 compatibility behavior.
