# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspelements.h

Source group: `group-025021-633aabd55d4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/COPYING.MIT`
- **Purpose:** Declares MIT license terms for code in this RTSP subtree unless otherwise indicated.
- **Important symbols/configuration:** No code symbols; legal requirements are inclusion of copyright/permission notice and “AS IS” warranty disclaimer.
- **Dependencies:** None (legal text only).
- **Integration role:** Governs redistribution/compliance for parts of the plugin sources and docs.
- **Risks:** Mixed-license headers in code (LGPL + MIT notice blocks) can confuse downstream compliance if not tracked carefully.
- **Study notes:** Verify repository-level `LICENSE`/packaging metadata to confirm precedence and per-file overrides.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/README`
- **Purpose:** Protocol and pipeline walkthrough for RTSP client (`rtspsrc`) and minimal RTSP server behavior.
- **Important symbols/configuration:** RTSP flow (`OPTIONS`/`DESCRIBE`/`SETUP`/`PLAY`/`TEARDOWN`), SDP parsing, transport negotiation (`RTP/AVP/UDP`, multicast, `RTP/AVP/TCP` interleaved), RTP/RTCP port pairing.
- **Dependencies:** RTSP (RFC2326-style framing), SDP, RTP/RTCP, GStreamer elements (`udpsrc`, `udpsink`, RTP session/decoder components).
- **Integration role:** Design/reference spec for how the code should create sessions, allocate ports, and wire RTP/RTCP paths.
- **Risks:** Document appears historical; implementation may have diverged. Some typos/older naming (`rtpdec`/`rtpsess`) can mislead if used as exact API reference.
- **Study notes:** Use as behavior model, but confirm current behavior in `gstrtspsrc.c` and runtime traces.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/URLS`
- **Purpose:** Legacy sample RTSP endpoints for manual interoperability testing.
- **Important symbols/configuration:** Categorized examples by codec/container and transport behavior (including interleaved AAC case).
- **Dependencies:** External public servers.
- **Integration role:** Ad-hoc test corpus for client robustness across formats/servers.
- **Risks:** Most URLs likely stale/unreachable; unsuitable as deterministic CI inputs.
- **Study notes:** Replace with local reproducible fixtures for automated testing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtpdec.c`
- **Purpose:** Implements internal `rtpdec` element: lightweight RTP/RTCP session manager used by `rtspsrc`.
- **Important symbols/configuration:**
  - `GstRTPDecSession` tracks per-session pads, SSRC/PT, caps, activity.
  - Request pads: `recv_rtp_sink_%u`, `recv_rtcp_sink_%u`, `rtcp_src_%u`; dynamic src: `recv_rtp_src_%u_%u_%u`.
  - Property: `latency` (default 200ms); signals such as `request-pt-map`, SSRC lifecycle notifications.
  - Chains: `gst_rtp_dec_chain_rtp()` maps RTP, detects SSRC/PT, creates output pad lazily, pushes buffer.
- **Dependencies:** GStreamer core/pads/signals/state model, `gst/rtp/gstrtpbuffer.h`; optional RTCP parsing behind `HAVE_RTCP`.
- **Integration role:** Bridge between transport receive path (`udpsrc`/interleaved input) and downstream depayload/processing; emits PT-map request for caps binding.
- **Risks:**
  - Likely bug: `create_recv_rtcp()` sets element-private on `session->recv_rtp_sink` instead of `recv_rtcp_sink`.
  - `release_pad` is empty: teardown/resource consistency risk.
  - `latency` property not reflected in latency query (hardcoded 3s min, infinite max).
  - Signal return handling often overwrites prior state; limited validation for multi-SSRC/PT scenarios.
  - RTCP handling compiled out unless `HAVE_RTCP`.
- **Study notes:** Audit pad lifecycle + session cleanup paths; compare with modern `rtpbin` expectations and confirm whether `rtpdec` is legacy/compat code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtpdec.h`
- **Purpose:** Public type/class declaration for `GstRTPDec`.
- **Important symbols/configuration:**
  - Type macros (`GST_TYPE_RTP_DEC`, casts/checks).
  - `GstRTPDec` fields: `latency`, `sessions`, `provided_clock`.
  - Class callbacks/signals: PT map and SSRC/timeout lifecycle hooks.
- **Dependencies:** `gst/gst.h`, GObject type system.
- **Integration role:** Contract used by `gstrtpdec.c` and any internal caller needing signal hookups.
- **Risks:** Exposes legacy design with minimal encapsulation; callers may depend on unstable internals if misused.
- **Study notes:** Cross-check callback usage in `rtspsrc` for PT mapping and timeout behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtsp.c`
- **Purpose:** RTSP plugin entrypoint and element registration.
- **Important symbols/configuration:** `plugin_init()` registers `rtspsrc` and `rtpdec`; `GST_PLUGIN_DEFINE` metadata.
- **Dependencies:** GStreamer plugin ABI/macros; declarations from `gstrtspelements.h`.
- **Integration role:** Makes RTSP elements discoverable via plugin loader.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` can mask partial failure (overall success if any registration succeeds).
- **Study notes:** Prefer stricter success aggregation for diagnostics in plugin init paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspelement.c`
- **Purpose:** One-time RTSP plugin shared initialization (primarily i18n setup).
- **Important symbols/configuration:** `rtsp_element_init()` guarded by `g_once_init_enter/leave`; `bindtextdomain` under `ENABLE_NLS`.
- **Dependencies:** GLib once primitives, gettext/NLS build flags.
- **Integration role:** Called from element registration macros to ensure translation domain setup.
- **Risks:** Minimal; mostly initialization boilerplate.
- **Study notes:** Confirm it is invoked from each registered element (`GST_ELEMENT_REGISTER_DEFINE_WITH_CODE` path).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspelements.h`
- **Purpose:** Shared declarations for RTSP plugin element registration and init helper.
- **Important symbols/configuration:** `rtsp_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(rtspsrc)`, `GST_ELEMENT_REGISTER_DECLARE(rtpdec)`.
- **Dependencies:** `gst/gst.h`, optional `config.h`.
- **Integration role:** Common include used by plugin init and element implementations.
- **Risks:** Low; correctness depends on matching `DECLARE/DEFINE` pairs across translation units.
- **Study notes:** Useful as registry map of elements exported by this plugin.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspext.c`
- **Purpose:** Discovers and manages RTSP extension elements implementing `GstRTSPExtension`.
- **Important symbols/configuration:**
  - Global `extensions` list from registry filter.
  - `gst_rtsp_ext_list_filter()` selects element factories with `GstRTSPExtension` interface and rank `>= GST_RANK_MARGINAL`.
  - Wrapper dispatchers: detect server, request hooks, SDP/media setup, transport selection, request receive.
- **Dependencies:** GStreamer registry/factory APIs, `gst/rtsp/gstrtspextension.h`, GLib lists/signals.
- **Integration role:** Plug-in extension point for vendor/server-specific RTSP behavior without hardcoding into `rtspsrc`.
- **Risks:**
  - Many loops overwrite `res` with last extension’s result, potentially discarding earlier errors.
  - Global extension list lifecycle/thread-safety assumptions rely on init ordering.
  - Instantiation failures logged but silently skipped.
- **Study notes:** Verify desired extension ordering semantics; consider short-circuit/error aggregation policy.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspext.h`
- **Purpose:** API surface for RTSP extension-list manager.
- **Important symbols/configuration:** `GstRTSPExtensionList { GList *extensions; }` and all dispatcher function prototypes.
- **Dependencies:** GStreamer core + RTSP extension interface headers.
- **Integration role:** Header consumed by `rtspsrc` to invoke extension hooks through one abstraction.
- **Risks:** Thin wrapper type exposes raw list, enabling misuse outside intended helper functions.
- **Study notes:** Track where each hook is called in `gstrtspsrc.c` to understand extension influence points.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/gstrtspsrc.h`
- **Purpose:** Core internal/public structure declaration for `rtspsrc`.
- **Important symbols/configuration:**
  - `GstRTSPConnInfo`: RTSP URL/connection state + send/recv locks.
  - `GstRTSPStream`: per-media-stream runtime (pads, UDP src/sink, interleaved channels, SRTP, PT maps, timing, backchannel, multicast metadata).
  - `GstRTSPSrc`: large state machine/config block: protocols, retry/timeouts, NAT method, TLS controls, retransmission, NTP/RFC7273 sync, ONVIF/backchannel, seek/session manager, extensions, locking/task model.
  - Action signals in class: GET/SET_PARAMETER, MIKEY key ops, backchannel push.
- **Dependencies:** GStreamer (`GstBin`, flow combiner, tasks), RTSP stack, SDP, GIO/TLS, extension manager.
- **Integration role:** Central contract for `gstrtspsrc.c`; captures full operational surface of RTSP client behavior.
- **Risks:**
  - Very high state complexity and locking surface (`state_rec_lock`, `stream_rec_lock`, per-conn locks) -> deadlock/race potential.
  - Large mutable struct increases regression risk across features (NAT/TLS/backchannel/retransmission/seek).
  - Header exposes many internals; tight coupling across C units.
- **Study notes:** Map critical state transitions and lock ordering first; this file is the key roadmap for deep source analysis.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtsp/meson.build`
- **Purpose:** Build definition for RTSP plugin library.
- **Important symbols/configuration:**
  - Sources: `gstrtspelement.c`, `gstrtsp.c`, `gstrtspsrc.c`, `gstrtpdec.c`, `gstrtspext.c`.
  - Option gate: `if get_option('rtsp').disabled() subdir_done()`.
  - Library target: `gstrtsp`, installed to plugin directory.
  - Dependencies: `gstbase`, `gstrtp`, `gstrtsp`, `gstsdp`, `gstnet`, `gio`.
- **Dependencies:** Meson build system + GStreamer dependency objects/config include dirs.
- **Integration role:** Wires RTSP code into `gst-plugins-good` build and plugin installation.
- **Risks:** Build-time feature toggles can exclude RTSP entirely; docs source list is path-joined into `plugin_sources` metadata (check downstream doc tooling expectations).
- **Study notes:** Confirm `rtsp` Meson option defaults and whether `rtpdec` is still intended to ship in current builds.

