# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-onvif-backchannel.c

Source group: `group-025146-8c15ef00c18c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/meson.build`
- **Purpose**: Builds RTSP server example executables when `examples` is enabled and build is not static.
- **Important symbols/config**: `examples` list drives per-file `executable()` generation; shared compile settings via `rtspserver_args`, `rtspserver_incs`; optional `cgroup_dep` gates `test-cgroups`.
- **Dependencies**: Core build deps are `gst_dep`, `gstapp_dep`, `gstnet_dep`, `gst_rtsp_server_dep`; optional `libcgroup >= 0.26`.
- **Integration role**: Central registration point for the examples suite; effectively defines which demos are part of CI/build artifacts.
- **Risks**: `test-video-disconnect.c` appears in sources but not in this list, so it may be unbuilt/unexercised by default.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-appsrc.c`
- **Purpose**: Minimal RTSP server using `appsrc` to generate synthetic raw frames (alternating black/white), then encode to H.264.
- **Important symbols/config**: `MyContext` (`white`, `timestamp`), `need_data()` pushes timed buffers, `media_configure()` sets `appsrc` caps/format; launch line uses `appsrc name=mysrc ! videoconvert ! x264enc ! rtph264pay`.
- **Dependencies**: GStreamer core + RTSP server; runtime plugins like `videoconvert`, `x264enc`, `rtph264pay`.
- **Integration role**: Canonical example for injecting application-owned media into RTSP pipeline.
- **Risks/study notes**: Uses blocking push path with no flow-control handling beyond return capture; generated stream is simple and may hide real-world timestamp/backpressure issues.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-appsrc2.c`
- **Purpose**: Bridges a local generator pipeline (`appsink`s) to RTSP `appsrc`s for H264 video + raw audio.
- **Important symbols/config**: `MyContext` stores generator and sink/src elements; `need_data()` pulls samples, normalizes PTS/DTS to running-time; `media_configure()` builds generator pipeline and wires both streams.
- **Dependencies**: `gst/app/app.h` (`appsink` APIs), RTSP server, runtime encoders/parsers (`x264enc`, `h264parse`, `rtpL24pay` path).
- **Integration role**: Demonstrates producer-consumer decoupling and timestamp translation between independent pipelines.
- **Risks/study notes**: Pulling in `need-data` can block under starvation; timestamp rewriting is correct pattern but fragile if segment/caps mismatches occur.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-auth-digest.c`
- **Purpose**: RTSP server auth example using **Digest** auth, role-based permissions, and optional htdigest import.
- **Important symbols/config**: CLI options `--htdigest-path`, `--realm`; roles (`user`, `admin`, `admin2`, `anonymous`) mapped via `gst_rtsp_media_factory_add_role`; periodic session cleanup and forced removal.
- **Dependencies**: RTSP auth/token APIs (`gst_rtsp_auth_add_digest`, `gst_rtsp_auth_parse_htdigest`), GLib option parsing.
- **Integration role**: Reference for multi-role access control and digest credential provisioning.
- **Risks/study notes**: Hardcoded demo credentials; mixing role visibility/construct permissions can produce 401 vs 404 behavior that must be intentionally understood.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-auth.c`
- **Purpose**: Same access-control pattern as digest variant, but with **Basic** auth headers.
- **Important symbols/config**: `gst_rtsp_auth_make_basic` + `gst_rtsp_auth_add_basic`; default anonymous token; two mount points with different role access semantics.
- **Dependencies**: RTSP auth/token/session APIs.
- **Integration role**: Baseline example for simple username/password protection.
- **Risks/study notes**: Basic auth is weak without TLS; role model is illustrative but not production-safe as-is.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-cgroups.c`
- **Purpose**: Custom `GstRTSPThreadPool` that assigns worker threads to Linux CPU cgroups based on authenticated user class.
- **Important symbols/config**: `GstRTSPCGroupPool` subtype; `default_configure_thread()` reads token key `"cgroup.pool.media.class"`; `default_thread_enter()` calls `cgroup_attach_task`.
- **Dependencies**: `libcgroup`, RTSP thread pool extension points, auth tokens with custom fields.
- **Integration role**: Demonstrates policy-driven resource isolation/QoS at RTSP thread level.
- **Risks/study notes**: Linux/cgroup setup and permissions are external prerequisites; misconfigured groups fail at runtime; uses legacy cgroup tooling assumptions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-launch.c`
- **Purpose**: Generic RTSP launcher: serve arbitrary gst-launch pipeline via CLI.
- **Important symbols/config**: Options `--port`, `--mount`, `--disable-rtcp`; `gst_rtsp_media_factory_set_shared(TRUE)`; periodic DOT graph dumping via `media-constructed`.
- **Dependencies**: RTSP server + whatever elements are in user launch line.
- **Integration role**: Quick manual test harness for arbitrary payloading pipelines.
- **Risks/study notes**: Expects `argv[1]` launch line (no guard beyond option parsing); debug graph timer retains weak-ref object wrapper without explicit cleanup path.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-mp4.c`
- **Purpose**: Streams MP4 file over RTSP with separate H264/AAC RTP payloaders.
- **Important symbols/config**: Launch string with `filesrc ! qtdemux name=d`, branches to `rtph264pay` and `rtpmp4apay`; hooks `prepared` state to inspect RTCP session stats (`on-ssrc-active`).
- **Dependencies**: MP4 demux + RTP payload plugins; RTSP stream/session APIs.
- **Integration role**: File-on-demand example plus instrumentation for RTP source stats.
- **Risks/study notes**: Assumes MP4 contains compatible tracks (H264 + MP4A path); stats hooks are diagnostic and not robust error handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-multicast.c`
- **Purpose**: Serves shared media strictly over UDP multicast.
- **Important symbols/config**: `gst_rtsp_address_pool_add_range("224.3.0.0".."224.3.0.10", ports 5000-5010)`; factory protocols set to `GST_RTSP_LOWER_TRANS_UDP_MCAST`.
- **Dependencies**: RTSP address-pool/protocol APIs; network multicast support.
- **Integration role**: Reference for server-managed multicast allocation.
- **Risks/study notes**: Multicast routing/firewall/IGMP environment sensitive; limited address/port range can constrain concurrent sessions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-multicast2.c`
- **Purpose**: Per-stream multicast assignment instead of one shared factory-level pool.
- **Important symbols/config**: `media-constructed` callback iterates streams and creates unique address pools per stream index.
- **Dependencies**: RTSP media/stream APIs and address pools.
- **Integration role**: Demonstrates finer-grained transport resource control (stream-specific multicast endpoints).
- **Risks/study notes**: Address formula is simplistic (`224.3.0.x` from index); collisions or exhaustion possible with different stream counts/topologies.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-netclock-client.c`
- **Purpose**: RTSP client synced to external network clock for multi-receiver timing alignment.
- **Important symbols/config**: `gst_net_client_clock_new`, `gst_clock_wait_for_sync`; `source-setup` config sets `latency`, `ntp-time-source`, `buffer-mode`, `ntp-sync`; pipeline latency set to 500ms.
- **Dependencies**: `gst-net` clock APIs and `playbin`/RTSP source behavior.
- **Integration role**: Consumer-side counterpart to network-clocked RTSP server.
- **Risks/study notes**: Argument check appears inconsistent (`argc < 2` but uses `argv[2]/argv[3]`); bad CLI input can crash.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-netclock.c`
- **Purpose**: RTSP server exporting a network clock and forcing RTP NTP timestamps from that clock.
- **Important symbols/config**: Custom `TestRTSPMedia` overrides `setup_rtpbin` to set `ntp-time-source=3`; `gst_net_time_provider_new(global_clock, "0.0.0.0", 8554)`; factory uses shared custom media type + explicit clock.
- **Dependencies**: `gstnettimeprovider`, RTSP media subclassing hooks.
- **Integration role**: Producer-side time authority for synchronized clients.
- **Risks/study notes**: Uses same numeric port for RTSP service and net clock provider in code; deployment must avoid port conflicts depending on stack behavior/configuration.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-ogg.c`
- **Purpose**: Streams OGG file tracks (Theora + Vorbis) over RTSP.
- **Important symbols/config**: Launch string `filesrc ! oggdemux name=d`, branches to `rtptheorapay` and `rtpvorbispay`; optional `--port`.
- **Dependencies**: OGG demux and RTP payloader plugins.
- **Integration role**: Non-H264/AAC container example for RTSP factory launch usage.
- **Risks/study notes**: No validation for missing `argv[1]` after option parsing; assumes expected stream types inside file.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-onvif-backchannel.c`
- **Purpose**: ONVIF RTSP server with standard A/V downstream plus audio backchannel receive path.
- **Important symbols/config**: Uses `gst_rtsp_onvif_server_new` and `gst_rtsp_onvif_media_factory_set_backchannel_launch`; media type set to `GST_TYPE_RTSP_ONVIF_MEDIA`, non-shared factory.
- **Dependencies**: ONVIF RTSP server extensions and RTP depayload path (`rtppcmudepay`).
- **Integration role**: Demonstrates ONVIF two-way audio topology.
- **Risks/study notes**: Backchannel currently sinks to `fakesink`; example validates plumbing, not full bidirectional audio application logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-onvif-client.c`
- **Purpose**: Interactive ONVIF RTSP client supporting range/speed/reverse/trickmode commands.
- **Important symbols/config**: `SeekParameters`, command table (`help/pause/play/reverse/range/speed/frames/rate-control/s`), seek translation via `gst_rtsp_range_parse`, dynamic pad decode chain with `rtponvifparse`.
- **Dependencies**: RTSP core + ONVIF-aware parser elements; GLib I/O watch for stdin command loop.
- **Integration role**: Rich client testbed for ONVIF replay controls and timestamped rendering.
- **Risks/study notes**: Complex state transitions (async seeks, prompt gating, sink sync toggling) are race-prone; many runtime plugin requirements.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-onvif-server.c`
- **Purpose**: Advanced ONVIF replay server simulating a long archive by looping MP4 content with synthetic discontinuities and timestamp remapping.
- **Important symbols/config**: Custom `ReplayBin` intercepts seeks/segments/buffers; `INTERVAL` gaps; ONVIF timestamp custom events; custom `OnvifFactory` overrides `create_element`.
- **Dependencies**: Deep GStreamer pad-probe/event/query APIs, ONVIF media factory/media type, MP4 demux/H264 payloader chain.
- **Integration role**: Reference architecture for implementing ONVIF replay semantics beyond simple live streaming.
- **Risks/study notes**: High complexity and many edge paths (forward/reverse seek math, segment-done loops, timestamp offsets); useful for study but risky as direct production copy.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-onvif-server.h`
- **Purpose**: Type declarations for `ReplayBin` and `OnvifFactory` used by `test-onvif-server.c`.
- **Important symbols/config**: `G_DECLARE_FINAL_TYPE` for both classes; `OnvifFactory` declared as `GstRTSPOnvifMediaFactory` subtype.
- **Dependencies**: GObject type macros + RTSP server headers.
- **Integration role**: Keeps class declarations separate from implementation for clarity/reuse.
- **Risks/study notes**: Header is minimal; behavior entirely in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-readme.c`
- **Purpose**: Minimal “README-level” RTSP server example.
- **Important symbols/config**: Single shared factory at `/test` with `videotestsrc is-live=1 ! x264enc ! rtph264pay`.
- **Dependencies**: Basic RTSP server + H264 RTP pipeline plugins.
- **Integration role**: Smallest end-to-end bootstrap sample for newcomers.
- **Risks/study notes**: No auth, no cleanup timer, no error checks; intentionally barebones.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-record-auth.c`
- **Purpose**: RTSP **record** mode server with authentication (and optional TLS) for ingesting client-pushed streams.
- **Important symbols/config**: `gst_rtsp_media_factory_set_transport_mode(...RECORD)`, latency 2000ms, profiles switch for TLS/non-TLS, anonymous vs user role permissions.
- **Dependencies**: RTSP auth/token APIs; optional GTls certificate provisioning.
- **Integration role**: Secure ingest example for `rtspclientsink` senders.
- **Risks/study notes**: Embedded demo certificate/private key (for test only); TLS path compile-time gated and not hardened for production.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-record.c`
- **Purpose**: Basic RTSP record-mode server without auth.
- **Important symbols/config**: CLI launch line expected to contain `depay%d`; transport mode set to `RECORD`; prints sample sender command.
- **Dependencies**: RTSP server record transport + chosen depayload chain.
- **Integration role**: Simplest ingest endpoint demo.
- **Risks/study notes**: Open unauthenticated ingest; relies on caller-provided pipeline correctness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-replay-server.c`
- **Purpose**: Generic replay RTSP server with looping support (`num-loops`), dynamic payloader selection, and segment-based replay control.
- **Important symbols/config**: Custom `GstReplayBin` and `GstRTSPMediaFactoryReplay`; registry scan for demuxers/decoders/payloaders; sink probe drops client seeks and reports non-seekable downstream; loops via `SEGMENT_DONE`.
- **Dependencies**: Extensive GStreamer plugin registry, dynamic pad linking, RTSP media factory subclassing.
- **Integration role**: More general replay framework than ONVIF-specific server, focused on repeated URI playback.
- **Risks/study notes**: Complex dynamic autoplugging and thread coordination (`g_mutex`, async calls); replay semantics intentionally limit client seek support.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-replay-server.h`
- **Purpose**: Type declarations for replay server custom classes.
- **Important symbols/config**: `GST_TYPE_REPLAY_BIN`, `GST_TYPE_RTSP_MEDIA_FACTORY_REPLAY`, both declared final.
- **Dependencies**: GObject type system + RTSP media factory base type.
- **Integration role**: Public type surface for `test-replay-server.c`.
- **Risks/study notes**: No behavior in header; lifecycle and property semantics are implementation-defined in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-sdp.c`
- **Purpose**: Streams media described by an SDP file via `sdpdemux`.
- **Important symbols/config**: Launch string `( filesrc location=%s ! sdpdemux name=dynpay0 )`; marks media reusable in `media_configure`.
- **Dependencies**: SDP demux support and RTSP reusable media path.
- **Integration role**: Example for pre-described RTP session replay through RTSP server.
- **Risks/study notes**: SDP correctness and referenced payload expectations are external; little defensive validation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-uri.c`
- **Purpose**: Uses `GstRTSPMediaFactoryURI` to restream an input URI/file as RTSP.
- **Important symbols/config**: `--port`; input normalization via `gst_uri_is_valid` or `gst_filename_to_uri`; optional `use-gstpay` comment path.
- **Dependencies**: `rtsp-media-factory-uri` helper API and source/plugin support for input URI.
- **Integration role**: High-level alternative to manual launch strings for URI-based restreaming.
- **Risks/study notes**: Fails fast on invalid input, but runtime success still depends on demux/decode/payloader availability.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-video-disconnect.c`
- **Purpose**: RTSP server that removes mount + disconnects all clients 10 seconds after first client connects.
- **Important symbols/config**: `client-connected` signal triggers `shutdown_timeout`; `gst_rtsp_server_client_filter(...REMOVE)` disconnects active clients.
- **Dependencies**: RTSP client filter APIs; optional compile-time auth/TLS blocks.
- **Integration role**: Operational control example for forced teardown and admission stop.
- **Risks/study notes**: Abrupt client drop behavior; useful for lifecycle tests, not graceful shutdown patterns.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-video-rtx.c`
- **Purpose**: Standard A/V RTSP stream with AVPF + RTP retransmission (RTX) support.
- **Important symbols/config**: `gst_rtsp_media_factory_set_profiles(...AVPF)` and `set_retransmission_time(400ms)`.
- **Dependencies**: RTP session features supporting NACK/RTX handling.
- **Integration role**: Demonstrates server-side configuration for packet-loss resilience.
- **Risks/study notes**: Retransmission buffer depth is fixed and workload-dependent; too low/high impacts quality/memory.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/examples/test-video.c`
- **Purpose**: Baseline RTSP A/V server example, optionally with compile-time auth/TLS.
- **Important symbols/config**: `WITH_AUTH`, `WITH_TLS` toggles; default test pipeline `videotestsrc + audiotestsrc`; periodic session cleanup.
- **Dependencies**: Core RTSP server/auth APIs; optional TLS certificate handling.
- **Integration role**: Primary reference implementation for simple authenticated/unauthenticated streaming setup.
- **Risks/study notes**: TLS/auth disabled by default; embedded cert in TLS block is demo-only and outdated for real deployment.

