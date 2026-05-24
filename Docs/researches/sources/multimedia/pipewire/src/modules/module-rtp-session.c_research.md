# Research: sources/multimedia/pipewire/src/modules/module-rtp-session.c

Source group: `group-025623-aa8a965a3d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-raop-sink.c`
- **Purpose:** Implements an AirPlay/RAOP sink module that pushes PipeWire audio to a remote RAOP endpoint via RTSP control + RTP media.
- **Important symbols/configuration:** `struct impl` (full session/runtime state), protocol/encryption/codec enums (`PROTO_*`, `CRYPTO_*`, `CODEC_*`), RTSP flow (`rtsp_do_connect` → `OPTIONS`/auth → `ANNOUNCE` → `SETUP` → `RECORD`), packet path (`stream_send_packet`, `write_codec_pcm`, `aes_encrypt`), auth helpers (`rtsp_add_raop_auth_header`, `MD5_hash`), properties like `raop.ip`, `raop.port`, `raop.transport`, `raop.encryption.type`, `raop.password`, `raop.latency.ms`.
- **Dependencies:** PipeWire core/stream APIs, `module-raop/rtsp-client.h`, RTP stream helpers, OpenSSL EVP/RSA/AES/MD5, network parsing utilities.
- **Integration role:** Network sink backend for RAOP devices; usually paired with RAOP discovery, but also supports manual instantiation via module args.
- **Risks:** Uses legacy Digest-MD5 auth path and fixed RSA public-key flow; ALAC path currently reuses PCM writer path; network/control paths are failure-sensitive and may destroy module on setup/record errors; credential material is handled carefully on free but still resident in process memory during runtime.
- **Study notes:** Sync/timing packets are actively maintained (UDP control/timing sockets), volume is mapped to RAOP dB semantics, and `rtp_stream` callbacks drive connection lifecycle and packetization.

## `sources/multimedia/pipewire/src/modules/module-roc-sink.c`
- **Purpose:** Creates a PipeWire sink that captures local audio and transmits it through ROC sender endpoints.
- **Important symbols/configuration:** `module_roc_sink_data`, `roc_sink_setup`, `capture_process`, options `remote.ip`, `remote.source.port`, `remote.repair.port`, `remote.control.port`, `fec.code`, `sink.props`, `audio.position`.
- **Dependencies:** ROC toolkit (`roc_context`, `roc_sender`, `roc_endpoint`), PipeWire stream/core APIs, `module-roc/common.h` conversion helpers.
- **Integration role:** Outbound network sink for ROC ecosystems; acts as a virtual sink node in PipeWire.
- **Risks:** Port values are parsed as ints with minimal validation; failures in ROC writes only warn per buffer iteration; multitrack workaround (`packet_length` adjustment) reflects known ROC packet-size limitations.
- **Study notes:** Stereo uses built-in ROC stereo packet encoding; multichannel registers custom encoding ID and tunes packet length to avoid oversized packets.

## `sources/multimedia/pipewire/src/modules/module-roc-source.c`
- **Purpose:** Creates a PipeWire source that receives ROC audio and outputs it to the graph.
- **Important symbols/configuration:** `module_roc_source_data`, `roc_source_setup`, `playback_process`, bind/unbind lifecycle (`start_receiving`, `stop_receiving`), resampler/tuner properties (`roc.resampler.*`, `roc.latency-tuner.*`), `sess.latency.msec`, `fec.code`.
- **Dependencies:** ROC receiver APIs (`roc_receiver_*`), PipeWire playback stream APIs, ROC helper parsing from `module-roc/common.h`.
- **Integration role:** Inbound ROC bridge endpoint, exposing received network audio as a PipeWire source.
- **Risks:** `roc_receiver_read` failure tears module down immediately; negative/invalid latency input can propagate poorly because it is cast into unsigned target-latency field; endpoint bind failures during stream state transitions are fatal.
- **Study notes:** Receiver bind is deferred until stream enters `PW_STREAM_STATE_STREAMING`, reducing premature network binding.

## `sources/multimedia/pipewire/src/modules/module-rt.c`
- **Purpose:** Provides realtime scheduling support and exposes `spa_thread_utils` for creating/acquiring RT threads, with fallback to Portal/RTKit when direct RT privileges are unavailable.
- **Important symbols/configuration:** `struct impl` scheduling fields (`nice_level`, `rt_prio`, `rt_time_*`, `uclamp_*`), privilege probe (`check_realtime_privileges`), apply paths (`set_nice`, `set_rlimit`, `acquire_rt_sched`), thread-utils vtable (`impl_thread_utils`), DBus backend setup (`rtkit_get_bus`, `do_rtkit_setup`).
- **Dependencies:** pthread/scheduler/rlimit syscalls, optional DBus (`xdg-desktop-portal` realtime or RTKit), PipeWire context object registry for `SPA_TYPE_INTERFACE_ThreadUtils`.
- **Integration role:** Core runtime service module used by other PipeWire components that need low-latency thread scheduling.
- **Risks:** Temporarily changes process `RLIMIT_RTTIME` during probing; DBus “make realtime/high priority” calls are fire-and-forget style; Linux uclamp uses raw `sched_setattr` syscall path and may fail on unsupported kernels.
- **Study notes:** Decision order is direct RT first, then portal/RTKit fallback; invalid `nice.level` is explicitly tolerated (no change applied).

## `sources/multimedia/pipewire/src/modules/module-rtp-sap.c`
- **Purpose:** Announces local RTP sessions via SAP/SDP and listens for SAP announcements to auto-create receiving RTP streams.
- **Important symbols/configuration:** `struct sdp_info`, `struct session`, `struct impl`, `start_sap`, `send_sap`, `make_sdp`, `parse_sap/parse_sdp`, rule actions (`announce-stream`, `create-stream`), `sap.cleanup.sec`, `sap.max-sessions`, `sap.preamble-extra`, `sap.end-extra`, optional `ptp.management-socket`.
- **Dependencies:** PipeWire registry/rules/matching, RTP SAP/PTP headers, network utils, dynamic module loading (`libpipewire-module-rtp-source`).
- **Integration role:** Discovery/control plane module between PipeWire streams and SAP-advertised RTP ecosystem.
- **Risks:** Untrusted SAP announcements can trigger module creation (bounded by `sap.max-sessions`); SDP parser is permissive and line-oriented; startup race with network interfaces (`ENODEV`) is handled by retry timer, but repeated failures can defer functionality.
- **Study notes:** Includes multicast recovery logic (leave/rejoin group on inactivity deadline) and optional PTP GM tracking for `ts-refclk` publication.

## `sources/multimedia/pipewire/src/modules/module-rtp-session.c`
- **Purpose:** Peer session module using mDNS/zeroconf discovery plus Apple-MIDI control protocol to establish bidirectional RTP streams (midi/audio/opus).
- **Important symbols/configuration:** `struct session` state machine (`SESSION_STATE_*`), Apple-MIDI command handlers (`IN/OK/NO/CK/BY/RS`), zeroconf callbacks (`on_zeroconf_added/removed`), stream event hooks (`send_stream_events`, `recv_stream_events`), options around `sess.media`, `sess.name`, `sess.ts-*`, `control.ip/port`.
- **Dependencies:** `zeroconf-utils/zeroconf.h`, RTP stream layer, Apple-MIDI protocol structs, PipeWire loop/core APIs.
- **Integration role:** Service discovery + session orchestration layer that creates paired send/receive RTP streams per remote peer.
- **Risks:** No strong authentication of remote control packets/service metadata; IPv6 address comparison helper `cmp_ip` appears incorrect (`s6_addr` pointer comparison instead of content compare), likely breaking IPv6 session matching; session keepalive/check timing logic is stateful and sensitive to packet ordering.
- **Study notes:** Uses separate control/data UDP ports (`port` and `port+1`) and separate data loop; discovery compatibility checks enforce media/format alignment before session creation.

## `sources/multimedia/pipewire/src/modules/module-rtp-sink.c`
- **Purpose:** Implements a PipeWire sink that packetizes media via `rtp_stream` and sends RTP to a configured destination.
- **Important symbols/configuration:** `struct impl`, socket builder `make_socket`, stream lifecycle callbacks (`stream_open_connection`, `stream_send_packet`, `stream_close_connection`), dynamic prop handler `stream_props_changed`, options `destination.ip/port`, `source.ip`, `net.ttl`, `net.loop`, `net.dscp`, `sess.*`, `aes67.driver-group`.
- **Dependencies:** PipeWire core + `module-rtp/stream.h`, network-utils, SPA ratelimit for log suppression.
- **Integration role:** Outbound RTP transport module; commonly paired with discovery/announcement modules.
- **Risks:** `SO_BINDTODEVICE` can fail and abort open on restricted systems; DSCP handling uses IPv4 `IP_TOS` path only; runtime param updates are narrow (only selected keys) and reconfiguration errors can be partial.
- **Study notes:** Defaults to randomized even RTP destination port in 46000-range, computes `net.header` by IP family for packet sizing, and rate-limits repeated send failure logs.

