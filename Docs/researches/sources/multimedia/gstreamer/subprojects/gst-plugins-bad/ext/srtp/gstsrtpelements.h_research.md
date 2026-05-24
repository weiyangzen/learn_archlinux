# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpelements.h

Source group: `group-024336-89fd3372f811`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtp.c`
- **Purpose:** Shared SRTP utility layer used by both encoder/decoder: libsrtp event handling, enum conversion helpers, RTCP SSRC extraction, and crypto-policy mapping.
- **Important symbols/config:** `current_callback` (`GPrivate`) stores per-thread soft-limit state; `gst_srtp_init_event_reporter()` installs `srtp_event_reporter`; `set_crypto_policy_cipher_auth()` maps `GstSrtp*` enums to `srtp_crypto_policy_t`; `cipher_key_size()` centralizes key length by cipher.
- **Dependencies:** GLib (`GPrivate`, type system), GStreamer RTCP API (`gstrtcpbuffer.h`), libsrtp2 (`srtp_event_data_t`, policy constants/functions).
- **Integration role:** Called from `gstsrtpenc.c` and `gstsrtpdec.c` for key-limit signaling and consistent SRTP/RTCP policy setup.
- **Risks:** `enum_nick_from_value()` / `enum_value_from_nick()` return early without unref in some error paths (potential small ref leak); global event handler install may be process-wide and shared among instances.
- **Study notes:** Understand libsrtp event model and how soft-limit state is bridged through thread-local storage into per-buffer encode/decode loops.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtp.h`
- **Purpose:** Public internal header exposing shared SRTP helper APIs and core includes.
- **Important symbols/config:** Declares event reporter API, enum conversion, `rtcp_buffer_get_ssrc`, policy/key-size helpers.
- **Dependencies:** `gstsrtpenums.h`, generated `gstsrtp-enumtypes.h`, GStreamer core, libsrtp2 headers.
- **Integration role:** Common contract imported by encoder, decoder, and elements headers.
- **Risks:** API is thin; correctness depends on callers passing valid enum `GType` and initialized libsrtp.
- **Study notes:** This is the handshake point between GStreamer type system and libsrtp policy setup.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpdec.c`
- **Purpose:** Implements `srtpdec` element: decrypt/authenticate SRTP/SRTCP to RTP/RTCP with dynamic SSRC/key management.
- **Important symbols/config:**  
  - Signals: `request-key`, `clear-keys`, `soft-limit`, `hard-limit`, `remove-key`, `invalidate-key`.  
  - Property: `replay-window-size` and read-only `stats`.  
  - Per-stream state struct includes ROC, cipher/auth params, key(s)/MKI list, counters, `key_valid`.  
  - Core flow: `validate_buffer()` -> stream lookup/request -> `gst_srtp_dec_decode_buffer()` -> push.
- **Dependencies:** GStreamer element/pad/event/query APIs, RTP/RTCP buffer parsing, libsrtp session/stream APIs (`srtp_create`, `srtp_add_stream`, `srtp_update_stream`, `srtp_unprotect*_mki`, ROC getters/setters), shared helpers in `gstsrtp.c`.
- **Integration role:** Runtime inbound security boundary in pipelines; negotiates caps, strips SRTP fields before downstream RTP/RTCP.
- **Risks:**  
  - Key update path unlocks/relocks around signal emission; race-sensitive by design.  
  - SSRC detection heuristic first probes RTP payload type range before RTCP parsing; malformed packets may be misclassified/dropped.  
  - Multi-key MKI support requires strict MKI size consistency; bad caps trigger drop.  
  - Hard-limit recovery depends on application responding to signal quickly.
- **Study notes:** Focus on `update_session_stream_from_caps()` and `init_session_stream()` for key-rotation semantics and ROC preservation behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpdec.h`
- **Purpose:** Type/instance declarations for `GstSrtpDec`.
- **Important symbols/config:** `GstSrtpDec` fields include pads, session handle, stream table, replay window, segment flags, counters; class virtuals for clear/remove/invalidate stream actions.
- **Dependencies:** `gstsrtp.h` and GObject type macros.
- **Integration role:** Shared interface for `gstsrtpdec.c` and registration glue.
- **Risks:** Struct includes `ask_update` field not used in shown implementation (possible legacy artifact).
- **Study notes:** Useful map of mutable runtime state and lifecycle ownership.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpelement.c`
- **Purpose:** One-time SRTP subsystem bootstrap helper.
- **Important symbols/config:** `srtp_element_init()` guarded by `g_once_init_enter/leave`; calls `srtp_init()` and marks enum types as plugin API.
- **Dependencies:** GLib one-time init, libsrtp global init, GStreamer type metadata API.
- **Integration role:** Invoked from both element registration macros so libsrtp/type exposure happens once.
- **Risks:** No explicit deinit; relies on process lifetime behavior of libsrtp.
- **Study notes:** Centralized init avoids duplicated per-element setup and races.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpelements.h`
- **Purpose:** Common plugin-level declarations for SRTP elements.
- **Important symbols/config:** Declares `srtp_element_init()` and registration declarations for `srtpdec`/`srtpenc`.
- **Dependencies:** Shared SRTP headers + GStreamer.
- **Integration role:** Included by plugin/init and concrete element sources.
- **Risks:** Minimal; mostly glue.
- **Study notes:** Shows module boundaries: common init + two element entry points.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpenc.c`
- **Purpose:** Implements `srtpenc` element: encrypt/authenticate RTP/RTCP to SRTP/SRTCP, with key rotation and optional MKI.
- **Important symbols/config:**  
  - Request pads `rtp_sink_%u`/`rtcp_sink_%u` with paired source pads.  
  - Properties: `key`, RTP/RTCP cipher/auth, `random-key`, `replay-window-size`, `allow-repeat-tx`, `stats`, `mki`.  
  - Signal: `soft-limit` (app should rotate key).  
  - Session management in `gst_srtp_enc_manage_session()` with `srtp_update_stream` for rollover-safe updates.
- **Dependencies:** GStreamer pad/event/query/buffer-list APIs, RTP/RTCP parsing, libsrtp protect APIs (`srtp_protect*_mki`), shared helpers for policy/key size.
- **Integration role:** Outbound security boundary; emits SRTP metadata in caps (`srtp-key`, cipher/auth, optional `mki`) for downstream interoperability.
- **Risks:**  
  - `allow-repeat-tx` can weaken security if retransmissions differ in payload (warning exists in property docs).  
  - Key-size mismatch hard-fails negotiation/stream processing.  
  - Soft-limit handling depends on app or `random-key` behavior; hard limit becomes stream error.  
  - Multi-pad SSRC tracking expects coherent stream behavior across requested pads.
- **Study notes:** Read `gst_srtp_enc_check_set_caps()` + `gst_srtp_enc_process_buffer()` to understand lazy session init and per-buffer protection path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpenc.h`
- **Purpose:** Type/instance declarations for `GstSrtpEnc`.
- **Important symbols/config:** Struct stores crypto configuration, key/MKI buffers, session lifecycle flags, replay/tx options, and SSRC set.
- **Dependencies:** `gstsrtp.h`, GObject type system.
- **Integration role:** Header contract for encoder implementation and type registration.
- **Risks:** Runtime correctness depends on lock discipline around mutable session/key state.
- **Study notes:** Field layout mirrors property surface and session update triggers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpenums.h`
- **Purpose:** Defines SRTP cipher/auth enums exposed as GStreamer properties/caps nicks via generated enumtypes.
- **Important symbols/config:** `GstSrtpCipherType` includes NULL, AES-ICM 128/256, AES-GCM 128/256; `GstSrtpAuthType` includes NULL and HMAC-SHA1 tag sizes 32/80.
- **Dependencies:** None beyond C; coupled to generated `gstsrtp-enumtypes`.
- **Integration role:** Canonical config vocabulary across encoder, decoder, caps serialization, and policy mapping.
- **Risks:** Enum-extension requires synchronized updates in mapping functions (`set_crypto_policy_cipher_auth`, `cipher_key_size`).
- **Study notes:** This enum set is the compatibility surface for user-facing configuration strings.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/gstsrtpplugin.c`
- **Purpose:** GStreamer plugin entrypoint for SRTP module.
- **Important symbols/config:** `plugin_init()` registers `srtpenc` and `srtpdec`; `GST_PLUGIN_DEFINE` metadata names plugin `srtp`.
- **Dependencies:** GStreamer plugin API and element registration declarations.
- **Integration role:** Bridges compiled library into discoverable GStreamer plugin.
- **Risks:** Uses `ret |= ...` for registration aggregation; works with gboolean but obscures per-element failure detail.
- **Study notes:** Small but critical for runtime discovery/load.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/srtp/meson.build`
- **Purpose:** Build definition for SRTP plugin library within gst-plugins-bad.
- **Important symbols/config:**  
  - Source/header lists and docs index injection (`plugin_sources += {'srtp': ...}`).  
  - Option gating: `srtp` tied to `webrtc` option; can early `subdir_done()`.  
  - Dependency: `libsrtp2 >= 2.1.0` with fallback allowed.  
  - Generates enum type code via `gnome.mkenums_simple`.
- **Dependencies:** Meson, gnome module, `gstrtp_dep`, `gstvideo_dep`, `libsrtp2`.
- **Integration role:** Controls whether SRTP plugin is built/installed and ensures generated enum glue is compiled in.
- **Risks:** Feature silently absent when option/dependency disabled; downstream functionality depends on build-time configuration.
- **Study notes:** Check this file first when SRTP elements are missing at runtime.

