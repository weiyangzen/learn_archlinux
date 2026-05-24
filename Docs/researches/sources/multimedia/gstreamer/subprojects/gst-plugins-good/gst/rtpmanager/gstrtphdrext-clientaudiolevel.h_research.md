# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-clientaudiolevel.h

Source group: `group-025015-6a1f4e07384c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpbin.c`
- **Purpose:** Implements `rtpbin`, a high-level RTP/RTCP orchestration element that combines session management, SSRC/PT demuxing, jitter buffering, sync, auxiliary/FEC/SRTP hooks, and dynamic pad exposure.
- **Important symbols/config:** Core structs are `GstRtpBinPrivate`, `GstRtpBinSession`, `GstRtpBinStream`, `GstRtpBinClient`. Key pad templates include `recv_rtp_sink_%u`, `recv_rtcp_sink_%u`, `send_rtp_sink_%u`, `send_rtcp_src_%u`, `recv_rtp_src_%u_%u_%u`, plus FEC pads. Large signal table (`request-*`, `on-*`, `get-*`, `clear-*`) defines its extension API.
- **Dependencies:** Uses `rtpsession`, `rtpssrcdemux`, `rtpjitterbuffer`, `rtpptdemux`, `rtpstorage`, and optional requested encoder/decoder/AUX/FEC elements; depends on `gstrtpbuffer`, `gstrtcpbuffer`, GLib/GObject locking/signals.
- **Integration role:** Central RTP manager in pipelines; creates per-session/per-SSRC subgraphs on demand, forwards RTPSession events, exposes typed output pads, and synchronizes multi-stream playout using RTCP SR, inband NTP-64, and/or RTP-Info.
- **Risks:** High concurrency complexity (bin/session/dynamic/shutdown locks), many dynamic links and lifetimes, partial capability behavior when custom jitterbuffers miss expected properties/signals, and subtle sync-offset behavior (`max/min-ts-offset`, smoothing, `rtcp-sync-interval`) that can cause drift/glitches if misconfigured.
- **Study notes:** Trace `gst_rtp_bin_request_new_pad()` → `create_*()` → `complete_session_*()` for graph construction; then `gst_rtp_bin_handle_sync()`/`gst_rtp_bin_associate()` for lip-sync logic; property propagation paths (`gst_rtp_bin_propagate_property_*`) are key to runtime tuning.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpbin.h`
- **Purpose:** Public type/API declaration for `GstRtpBin`.
- **Important symbols/config:** `GstRTCPSync` enum (`ALWAYS`, `INITIAL`, `RTP_INFO`, `NTP`, `NEVER`) and the main instance/class structs with signal vfuncs and runtime fields (latency, sync, retransmission, FEC factories, stream/session lists).
- **Dependencies:** Pulls in `rtpsession.h`, `gstrtpsession.h`, `rtpjitterbuffer.h`; aligns with the plugin’s RTP session internals.
- **Integration role:** ABI contract used by plugin registration and applications connecting to `rtpbin` signals/properties.
- **Risks:** Struct exposes many internals marked private-ish; callers should prefer properties/signals over assuming field stability.
- **Study notes:** Cross-map class vfuncs here with `g_signal_new()` registrations in `gstrtpbin.c` to understand extension points.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpdtmfmux.c`
- **Purpose:** Specialized RTP mux that prioritizes DTMF RTP packets over regular RTP packets during tone windows.
- **Important symbols/config:** Adds request pad template `priority_sink_%u`; overrides `accept_buffer_locked` to track `last_priority_end` and drop regular-pad packets while priority packets are active.
- **Dependencies:** Subclasses `GstRTPMux`; uses `GstRTPMuxPadPrivate` (`priority` flag, segment conversion).
- **Integration role:** Used where DTMF RTP should replace/suppress normal media temporarily (e.g., telephony signaling over audio stream).
- **Risks:** Suppression depends on valid PTS/duration and segment time conversion; invalid timestamps/durations reduce enforcement and can leak regular packets.
- **Study notes:** Behavior is entirely in `gst_rtp_dtmf_mux_accept_buffer_locked()`; `request_new_pad` only marks pad priority, `src_event` enriches upstream `dtmf-event` with `last-stop`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpdtmfmux.h`
- **Purpose:** Type declaration for `GstRTPDTMFMux`.
- **Important symbols/config:** Extends `GstRTPMux` with `last_priority_end` state; class has `locking`/`unlocked` signal slots.
- **Dependencies:** Depends on `gstrtpmux.h`.
- **Integration role:** Header contract for element registration/use.
- **Risks:** Macro typo risk: `GST_IS_RTP_DTMF_MUX_CLASS(obj)` references `klass` in macro body.
- **Study notes:** Most functional logic lives in `.c`; header mostly structural.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpfunnel.c`
- **Purpose:** RTP-aware funnel for BUNDLE scenarios; combines multiple RTP sink pads into one src while preserving SSRC-aware upstream routing and TWCC handling.
- **Important symbols/config:** Properties `common-ts-offset` and `forward-unknown-ssrc`; pad subclass stores `ssrc` and `has_twcc`; maintains `ssrc_to_pad` map; updates/sends sticky events per active input pad.
- **Dependencies:** Uses RTP buffer/header-extension APIs (`gstrtpbuffer`, `gstrtphdrext`), extmap parsing helpers, and core pad/event/query chain hooks.
- **Integration role:** Sits between multiple payloaders/streams and a single RTP session path; ensures upstream custom events with `ssrc` reach the correct originating sink pad.
- **Risks:** Unknown-SSRC handling can silently drop upstream control events when `forward-unknown-ssrc=false`; TWCC code currently assumes one-byte extension update path (two-byte marked TODO); correctness depends on caps carrying SSRC/extmap metadata.
- **Study notes:** Critical paths are `gst_rtp_funnel_sink_event()` (SSRC/extmap discovery), `gst_rtp_funnel_src_event()` (SSRC-directed upstream routing), and `gst_rtp_funnel_set_twcc_seqnum()` (transport-wide CC sequence stamping).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtpfunnel.h`
- **Purpose:** Public declarations for `GstRtpFunnel` and `GstRtpFunnelPad`.
- **Important symbols/config:** Minimal cast/type macros and `get_type()`/register declarations.
- **Dependencies:** Only `gst/gst.h`; implementation details are intentionally opaque.
- **Integration role:** ABI surface for plugin and internal type usage.
- **Risks:** Very thin API; behavior must be inferred from `.c`.
- **Study notes:** Use `.c` for semantics; `.h` is mostly registration plumbing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-clientaudiolevel.c`
- **Purpose:** Implements RFC6464 Client-to-Mixer Audio Level RTP header extension.
- **Important symbols/config:** URI `...ssrc-audio-level`; readable `vad` property; attributes parser supports `vad=on`, `vad=off`, empty string. `write()` reads `GstAudioLevelMeta` and serializes level/voice activity.
- **Dependencies:** `GstRTPHeaderExtension` base class and `gst/audio/audio.h` meta API.
- **Integration role:** Auto-instantiated by payloaders/depayloaders when extmap caps and auto-header-extension are enabled.
- **Risks:** If no `GstAudioLevelMeta`, extension is omitted (`write` returns 0); levels >127 are clamped; docs/property-default wording should be checked against `DEFAULT_VAD` behavior.
- **Study notes:** One-byte and two-byte formats share same payload semantics here; second byte is padding for two-byte mode.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-clientaudiolevel.h`
- **Purpose:** Final-type declaration for the RFC6464 header extension element.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(...)` and element registration declaration.
- **Dependencies:** `gst/rtp/gstrtphdrext.h`.
- **Integration role:** Compile-time interface for plugin/type system.
- **Risks:** None obvious; standard final-type header pattern.
- **Study notes:** Runtime behavior is entirely in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-mid.c`
- **Purpose:** Implements RFC8843 MID RTP header extension for BUNDLE media identification.
- **Important symbols/config:** URI `...sdes:mid`; `mid` property read/write; validation enforces alphanumeric bytes only; supports one-byte vs two-byte header extension depending on MID length (`<=16` vs longer).
- **Dependencies:** `GstRTPHeaderExtension` and RTP buffer helpers.
- **Integration role:** Adds/reads MID from RTP headers and injects `a-mid` into caps via `set_caps_from_attributes`.
- **Risks:** Invalid MID values are rejected with warning (state unchanged); write path skips if MID too long for one-byte mode; caps update fails if `a-mid` already present.
- **Study notes:** Useful for debugging bundle demux/routing; read path updates internal `mid` and emits property notify when value changes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-mid.h`
- **Purpose:** Final-type declaration for MID header extension element.
- **Important symbols/config:** Type macro and `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** `gst/rtp/gstrtphdrext.h`.
- **Integration role:** Public declaration for registration and instantiation.
- **Risks:** None obvious.
- **Study notes:** Semantics live in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/gstrtphdrext-ntp.c`
- **Purpose:** Implements RFC6051 64-bit NTP RTP header extension (`rtphdrextntp64`) for rapid synchronization metadata.
- **Important symbols/config:** Properties `interval` and `every-packet`; writes 8-byte NTP timestamp derived from `GstReferenceTimestampMeta` with caps `timestamp/x-ntp`; tracks `last_pts` to throttle insertion.
- **Dependencies:** `GstRTPHeaderExtension`, RTP buffer utilities, reference timestamp meta.
- **Integration role:** Bridges sender reference clock info into RTP header extensions and reconstructs it on receive by adding reference timestamp meta back to buffers.
- **Risks:** If source buffer lacks NTP reference meta, it writes zero timestamp bytes; insertion cadence logic is stateful (`last_pts`) and sensitive to discontinuity/PTS patterns.
- **Study notes:** Key gating condition in `write()` combines `every-packet`, first-seen timestamp, discont, and `interval`; `read()` always decodes 8 bytes into reference timestamp meta.

