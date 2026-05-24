# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-v4l2-H263p-alsasrc-AMR.sh

Source group: `group-025093-047327ef0166`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H263p-AMR.sh`
- **Purpose:** Two-stream RTP client (H263-1998 video + AMR-NB audio) with RTCP feedback via `rtpbin`.
- **Key config:** Static caps (`VIDEO_CAPS`, `AUDIO_CAPS`), depayload/decoder chains (`rtph263pdepay ! avdec_h263`, `rtpamrdepay ! amrnbdec`), ports `5000/5001` (video RTP/RTCP), `5002/5003` (audio RTP/RTCP), return RTCP to `5005/5007`.
- **Dependencies/integration:** Requires `gst-launch-1.0`, `rtpbin`, depayloaders/decoders from GStreamer + libav, and matching server scripts in this folder.
- **Risks/study notes:** No host set on RTCP `udpsink` (defaults apply); hardcoded ports/codecs mean strict sender compatibility.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H263p-PCMA.sdp`
- **Purpose:** Out-of-band SDP descriptor for H263 video + PCMA audio session.
- **Key config:** `m=video 5000 RTP/AVP 96` + `a=rtpmap:96 H263-1998/90000`; `m=audio 5002 RTP/AVP 8` (PCMA static PT).
- **Dependencies/integration:** Used by SDP-aware clients/players; matches corresponding `.sh` scripts’ port/payload assumptions.
- **Risks/study notes:** Bound to `127.0.0.1`; no RTCP attributes or advanced fmtp details.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H263p-PCMA.sh`
- **Purpose:** RTP client for H263 video + PCMA audio with bidirectional RTCP.
- **Key config:** `DEST` for RTCP return host; configurable `LATENCY`; explicit caps and depay/decoder chains.
- **Dependencies/integration:** Pairs with H263+PCMA sender variants; uses `rtpbin` session 0 (video) and 1 (audio).
- **Risks/study notes:** Assumes fixed ports and payload mapping; missing negotiation/error handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H263p.sdp`
- **Purpose:** SDP for single H263 RTP video stream.
- **Key config:** Dynamic PT 96 mapped to `H263-1998/90000` on port `5000`.
- **Dependencies/integration:** Companion metadata for `client-H263p.sh`/matching server.
- **Risks/study notes:** Loopback-only address; minimal SDP fields.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H263p.sh`
- **Purpose:** Single-stream H263 RTP receiver with RTCP reporting.
- **Key config:** `VIDEO_CAPS`, `DEST`, `LATENCY`, receive RTP/RTCP on `5000/5001`, send RTCP to `5005`.
- **Dependencies/integration:** Requires H263 depayload/decoder plugins (`rtph263pdepay`, `avdec_h263`).
- **Risks/study notes:** Hardcoded transport and codec assumptions; no fallback if plugins are unavailable.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H264-PCMA.sdp`
- **Purpose:** SDP for H264 video + PCMA audio RTP broadcast.
- **Key config:** Video PT 96 with `a=rtpmap:96 H264/90000`; audio PT 8 on port `5002`.
- **Dependencies/integration:** Designed to align with `client-H264-PCMA.sh`.
- **Risks/study notes:** Lacks H264 fmtp (e.g., SPS/PPS signaling), so receiver often relies on in-band config.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H264-PCMA.sh`
- **Purpose:** Reference dual-stream RTP client for H264 + PCMA.
- **Key config/symbols:** `DEST`, `LATENCY`, caps, `VIDEO_DEC="rtph264depay ! avdec_h264"`, `AUDIO_DEC="rtppcmadepay ! alawdec"`, two RTP/RTCP sessions in one `rtpbin`.
- **Dependencies/integration:** Core interoperability example with matching sender scripts; comments document full topology.
- **Risks/study notes:** Explicit note that launch-line flow may not deliver SPS/PPS out-of-band; decoding can fail depending on sender/payloader behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H264-rtx.sh`
- **Purpose:** H264 RTP client demonstrating retransmission/NACK reception path.
- **Key config:** `rtp-profile=avpf`, `do-retransmission=1`, RTCP return to sender host `DEST`.
- **Dependencies/integration:** Must be paired with AVPF + retransmission-capable sender (`server-VTS-H264-rtx.sh` or equivalent).
- **Risks/study notes:** Retransmission only works when PT mapping/rtx payload setup matches sender; otherwise behaves like normal receiver.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H264.sdp`
- **Purpose:** SDP for single-stream H264 RTP.
- **Key config:** `m=video 5000 RTP/AVP 96`, `a=rtpmap:96 H264/90000`.
- **Dependencies/integration:** Metadata companion for `client-H264.sh`.
- **Risks/study notes:** Minimal SDP; no fmtp/profile-level-id packetization hints.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-H264.sh`
- **Purpose:** Baseline H264 RTP receiver with RTCP sender reports backchannel.
- **Key config:** Loopback `DEST`, `LATENCY=200`, fixed video RTP/RTCP ports `5000/5001`, RTCP back on `5005`.
- **Dependencies/integration:** Uses `rtph264depay` + `avdec_h264`, intended with H264 test senders in same directory.
- **Risks/study notes:** Same SPS/PPS caveat as related scripts; hardcoded network layout.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-PCMA.c`
- **Purpose:** Programmatic C example of PCMA RTP receiving via `rtpbin`, including RTCP stats inspection.
- **Important symbols/config:** `AUDIO_CAPS`, `DEST_HOST`, callbacks `pad_added_cb`, `on_ssrc_active_cb`, `print_source_stats`; dynamic pad requests (`recv_rtp_sink_0`, `recv_rtcp_sink_0`, `send_rtcp_src_0`).
- **Dependencies/integration:** Links against `gst`, `gstrtp`, GLib main loop; runtime elements: `udpsrc/udpsink`, `rtppcmadepay`, `alawdec`.
- **Risks/study notes:** Heavy `g_assert` usage (aborts on runtime issues), limited error bus handling, and commented note that `internal-source` path is broken in `rtpbin`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-PCMA.py`
- **Purpose:** Python GI equivalent of the PCMA RTP client pipeline.
- **Key symbols/config:** Constants for caps/ports; `pad_added_cb` for dynamic linking from `rtpbin` to depayloader.
- **Dependencies/integration:** Requires PyGObject + GStreamer 1.0 introspection; functional parity with C/sh examples.
- **Risks/study notes:** Uses deprecated-ish request-pad access style and minimal error checking/bus monitoring.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-PCMA.sdp`
- **Purpose:** SDP for single PCMA audio RTP stream.
- **Key config:** `m=audio 5002 RTP/AVP 8` at loopback address.
- **Dependencies/integration:** Matches `client-PCMA.*` receivers and `server-alsasrc-PCMA.*` senders.
- **Risks/study notes:** Very minimal; no RTCP/fmtp/session extensions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-PCMA.sh`
- **Purpose:** Shell RTP receiver for PCMA audio with RTCP return path.
- **Key config:** `AUDIO_CAPS`, decode chain `rtppcmadepay ! alawdec`, sink chain `audioconvert ! audioresample ! autoaudiosink`, RTCP destination `DEST`.
- **Dependencies/integration:** Works as the simplest command-line counterpart to C/Python client examples.
- **Risks/study notes:** Fixed ports and payload assumptions; no resilience to packet/caps mismatch.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-VP8-OPUS.sh`
- **Purpose:** Dual-stream receiver for VP8 video + Opus audio.
- **Key config:** `SRC`/`DEST` host split, RTP caps for VP8/OPUS, decode chains `rtpvp8depay ! vp8dec` and `rtpopusdepay ! opusdec`, shared `LATENCY`.
- **Dependencies/integration:** Complements `server-VTS-VP8-ATS-OPUS.sh`; tests non-H26x/non-PCMA stack.
- **Risks/study notes:** Assumes sender clock rates/payloads match exactly; explicit `address` on `udpsrc` can block non-matching source addresses.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/client-rtpaux.c`
- **Purpose:** Advanced client showing multi-session RTP with RFC4588 retransmission receive (`rtprtxreceive`) integration in `rtpbin`.
- **Important symbols/config:** `SessionData` (session metadata, PT/RTX PT, caps, output bin), `request_aux_receiver`, `request_pt_map`, `join_session`, `handle_new_stream`; AVPF + `do-retransmission`.
- **Dependencies/integration:** Requires RTP aux plugins (`rtprtxreceive`), Theora + PCMA depayload/decode elements, GLib bus callbacks.
- **Risks/study notes:** Port math is implicit (`5000 + session*6`); comments include a likely typo around audio RTP port text, so trust code over prose.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/meson.build`
- **Purpose:** Builds C RTP example executables in this test/examples subtree.
- **Key config:** `rtp_progs` list includes `server-alsasrc-PCMA`, `client-PCMA`, `client-rtpaux`, `server-rtpaux`; links `gstrtp_dep`, `gst_dep`, `libm`; `install: false`.
- **Dependencies/integration:** Hooks examples into Meson test/example build graph without installing binaries.
- **Risks/study notes:** Only C samples listed; shell/Python examples are runtime-only and not build-validated here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-VTS-H263p-ATS-PCMA.sh`
- **Purpose:** Test-pattern sender for H263p video + PCMA audio RTP with RTCP feedback channels.
- **Key config:** `videotestsrc` + `avenc_h263p ! rtph263ppay`; `audiotestsrc samplesperbuffer=1000` + `alawenc ! rtppcmapay`; ports align with matching clients.
- **Dependencies/integration:** Pairs with H263p+PCMA clients; pure `gst-launch` integration test script.
- **Risks/study notes:** No `is-live=1` on sources here; timing behavior may differ from live capture scripts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-VTS-H263p.sh`
- **Purpose:** Single-stream H263p sender from videotestsrc with RTCP handling.
- **Key config:** `DEST`, optional timestamp offsets (`VOFFSET`, `AOFFSET`), pipeline string assembled in variable then executed.
- **Dependencies/integration:** Intended peer for `client-H263p.sh`.
- **Risks/study notes:** Uses session index `2` (`send_rtp_sink_2` etc.) instead of `0`; valid but non-default and easy to mismatch with clients expecting session 0.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-VTS-H264-rtx.sh`
- **Purpose:** H264 sender with packet loss simulation and retransmission-ready RTP profile.
- **Key config:** `rtp-profile=avpf`, `rtprtxqueue`, `identity drop-probability=0.1`, `x264enc ... ! rtph264pay config-interval=2`.
- **Dependencies/integration:** Meant to exercise clients with `do-retransmission=1`; periodic SPS/PPS via `config-interval=2`.
- **Risks/study notes:** Artificial loss and low bitrate can produce unstable visual quality; requires compatible RTX/NACK receiver pipeline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-VTS-VP8-ATS-OPUS.sh`
- **Purpose:** RTP sender for VP8 video + Opus audio using local test sources.
- **Key config:** `SRC`/`DEST`, `vp8enc ! rtpvp8pay`, `opusenc ! rtpopuspay`, dual-session RTCP wiring.
- **Dependencies/integration:** Direct counterpart to `client-VP8-OPUS.sh`.
- **Risks/study notes:** Minimal encoder tuning, so latency/bitrate behavior is default-driven.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-alsasrc-PCMA.c`
- **Purpose:** C RTP audio sender (PCMA) with periodic RTCP/session stats dumping.
- **Important symbols/config:** `DEST_HOST`, `AUDIO_SRC` (currently `audiotestsrc`), `print_stats` using deprecated `GValueArray`, manual pad requests/links for `rtpbin`.
- **Dependencies/integration:** Built by Meson target; demonstrates sender-side `rtpbin` API usage and stats introspection.
- **Risks/study notes:** Uses deprecated GLib API (warnings suppressed), assert/error-heavy flow, and no structured bus error loop handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-alsasrc-PCMA.py`
- **Purpose:** Python GI sender equivalent for PCMA RTP + RTCP.
- **Key config:** Constantized ports/host, explicit request-pad linking to `rtpbin`, source defaults to `audiotestsrc`.
- **Dependencies/integration:** Mirrors C/sh sender behavior for scripting/prototyping.
- **Risks/study notes:** No bus watch/error callbacks; request-pad API style is older.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-alsasrc-PCMA.sh`
- **Purpose:** Minimal `gst-launch` PCMA sender with RTCP reception.
- **Key config:** `DEST`, source toggle via `AELEM` (`audiotestsrc` default), encode/pay chain `alawenc ! rtppcmapay`.
- **Dependencies/integration:** Quick CLI peer for `client-PCMA.*`.
- **Risks/study notes:** Hardcoded ports; source defaults may hide real-device capture issues unless switched to live source.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-decodebin-H263p-AMR.sh`
- **Purpose:** Transcoding RTP server: arbitrary decodable URI -> H263p video + AMR audio streams.
- **Key config:** Requires URI argument, uses `uridecodebin name=decode`, conversion chains (`VCONV`, `ACONV`), payloaders and two RTP sessions.
- **Dependencies/integration:** Good end-to-end example for file-to-RTP; intended receiver is `client-H263p-AMR.sh`.
- **Risks/study notes:** `AOFFSET`/`VOFFSET` appear applied to opposite media paths in final command, worth validating if intentional or swapped.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-rtpaux.c`
- **Purpose:** Advanced multi-session RTP sender with RFC4588 retransmission send (`rtprtxsend`) as `rtpbin` aux sender.
- **Important symbols/config:** `SessionData`, `make_audio_session`, `make_video_session`, `request_aux_sender`, `add_stream`; PT map `8->98`, `96->99`; random loss via `identity drop-probability`.
- **Dependencies/integration:** Companion to `client-rtpaux.c`; demonstrates dynamic per-session port mapping and retransmission architecture.
- **Risks/study notes:** Dynamic callbacks and ownership (`session_ref/unref`) are correct but subtle; PT map must remain synchronized with receiver `request-pt-map`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-v4l2-H263p-alsasrc-AMR.sh`
- **Purpose:** Live capture RTP server: `v4l2src` video to H263p and `autoaudiosrc` audio to AMR.
- **Key config:** `DEST`, offsets, video caps normalization (`352x288@15`), dual-session RTP/RTCP with queues on RTP egress.
- **Dependencies/integration:** Real-device counterpart to testsrc variants; target receiver is H263p/AMR client script.
- **Risks/study notes:** Device availability/caps negotiation can fail on many hosts; no explicit source `is-live` controls beyond element defaults.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtp/server-v4l2-H264-alsasrc-PCMA.sh`
- **Purpose:** Live dual-stream sender: v4l2 H264 video + autoaudiosrc PCMA audio with RTCP for both sessions.
- **Key config:** H264 chain (`x264enc tune=zerolatency byte-stream=true bitrate=300 ! rtph264pay`), audio chain (`alawenc ! rtppcmapay`), optional source toggles, offset controls, explicit per-session sink/src names.
- **Dependencies/integration:** Primary real-input counterpart for `client-H264-PCMA.sh`; uses standard port layout across examples.
- **Risks/study notes:** Hardware source behavior and latency are environment-dependent; no `config-interval` on `rtph264pay` here, so parameter-set delivery robustness depends on defaults/sender behavior.

