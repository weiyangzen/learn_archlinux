# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtsp/test-client-managed-mikey.c

Source group: `group-025094-76aa12785f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtsp/meson.build`

**Purpose**
- Defines RTSP example test executables for `gst-plugins-good` test/examples tree.

**Important symbols/config**
- `examples` list: `test-client-managed-mikey`, `test-onvif`.
- `foreach` creates one executable per `<name>.c`.
- Build settings:
  - `dependencies: [gst_dep]`
  - `c_args: gst_plugins_good_args`
  - `include_directories: [configinc]`
  - `install: false` (test/example binaries, not installed artifacts).

**Dependencies**
- Meson variables provided by parent project: `gst_dep`, `gst_plugins_good_args`, `configinc`.
- Source files must exist with matching names.

**Integration role**
- Hooks these RTSP example programs into the project build/test ecosystem without shipping them.

**Risks**
- Silent drift if source filename and `examples` entry diverge.
- Missing runtime plugin dependencies won’t fail compile, only runtime execution.

**Study notes**
- Good reference for how this repo wires standalone C examples into Meson consistently.


## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtsp/test-client-managed-mikey.c`

**Purpose**
- Example SRTP/RTSPS client using `rtspsrc` with **client-managed MIKEY** keying, including rekey flows and media playback setup for selected RTP streams.

**Important symbols/config**
- `KeyParam`: shared key material/caps + mutex (`key_caps`, `rekey_caps`, `mki`, `key_size`).
- Key lifecycle helpers:
  - `key_param_new`, `key_param_free`
  - `key_param_get_srtp_param`, `key_param_get_rekey_mikey`
  - `key_param_inc_mki` (increments MKI and updates caps).
- RTSP key callbacks/signals:
  - `request-rtp-key`, `request-rtcp-key` -> `request_key`
  - `set-mikey-parameter` + `GstPromise` in `rekey_next_stream`/`on_rekey_reply`
  - `invalidate-key`, `soft-limit`, `hard-limit`.
- Stream tracking:
  - global `streams` updated by `select_stream`; used for full rekey (`rekey_all`).
- Pipeline/media setup:
  - dynamic pad handling in `pad_added`.
  - supported decode branches:
    - Video: H264/H265 (`rtph264depay`/`rtph265depay` + `avdec_*`)
    - Audio: AAC (`rtpmp4gdepay` + `avdec_aac`)
  - sinks via `autovideosink`/`autoaudiosink`.
- CLI options (`GOption`):
  - `--location` required
  - `--cipher`, `--auth`, `--key-length`, `--mki`, `--rekey-interval`.
- Validation:
  - ciphers: `aes-128-icm`, `aes-256-icm`, `aes-128-gcm`, `aes-256-gcm`
  - auth: `hmac-sha1-80`, `null`.

**Dependencies**
- GStreamer core + RTSP/SRTP-capable plugins.
- Decoder elements from libav plugin (`avdec_h264`, `avdec_h265`, `avdec_aac`).
- GLib main loop, mutex, lists, options.
- Runtime availability of depayloaders/sinks.

**Integration role**
- Serves as a functional example/test harness for `rtspsrc` MIKEY APIs, especially rekey mechanics and key invalidation timing.

**Risks**
- Global mutable state (`pipeline`, `rtspsrc`, `streams`) is simple but brittle for reuse/tests.
- Some error paths rely on logging and continue behavior; partial stream failures may be tolerated silently.
- Rekey sequence is asynchronous; ordering assumptions depend on `rtspsrc` processing one `SET_PARAMETER` at a time.
- TLS validation flag hardcoded to `0x20` without symbolic constant readability.
- Limited codec support; unsupported caps are skipped.

**Study notes**
- Key learning target is signal choreography: `request-*key` + `set-mikey-parameter` + `invalidate-key`.
- Promise-based rekey loop is a pattern for serialized async RTSP control operations.
- Useful example of dynamic RTP pad fan-out into format-specific decode branches.


## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/rtsp/test-onvif.c`

**Purpose**
- Demonstrates ONVIF RTSP backchannel usage: receive normal media and send generated audio back to server using `rtspsrc` backchannel APIs.

**Important symbols/config**
- Global state: `loop`, `backpipe`, `stream_id`.
- `find_backchannel` on `select-stream`:
  - detects sendonly stream via `a-sendonly` SDP-derived field.
  - rewrites caps to clean `application/x-rtp` by removing `a-*` fields (`remove_extra_fields`).
  - calls `setup_backchannel_shoveler`.
- `setup_backchannel_shoveler`:
  - builds backpipe via `gst_parse_launch` based on encoding:
    - `PCMU`: `mulawenc ! rtppcmupay`
    - `MPEG4-GENERIC`: `voaacenc ! aacparse ! rtpmp4gpay`
  - applies negotiated `clock-rate` to source capsfilter.
  - connects appsink `new-sample` callback.
- `new_sample`:
  - pulls sample from appsink
  - pushes to `rtspsrc` via `push-backchannel-sample`
  - explicitly unrefs sample (important ownership note in comment).
- Main playback pipeline:
  - `rtspsrc backchannel=onvif ...`
  - two decode branches to `xvimagesink` and `pulsesink`.

**Dependencies**
- GStreamer core plus RTSP, decodebin, sinks, encoders/payloader chain (`mulawenc`, `voaacenc`, `aacparse`, RTP payloaders).
- ONVIF-capable RTSP server for meaningful backchannel behavior.

**Integration role**
- Example/test for newer backchannel sample API correctness and stream-selection behavior with ONVIF SDP attributes.

**Risks**
- Uses `g_error()` in several runtime checks, which aborts process; not resilient.
- Minimal cleanup (no explicit teardown/unref path after loop).
- Assumes at most one relevant backchannel stream (`stream_id` singleton).
- Hardcoded playback pipeline may fail on systems lacking `xvimagesink`/`pulsesink`.

**Study notes**
- Strong reference for backchannel ownership semantics (`push-backchannel-sample` vs older buffer API behavior).
- Shows practical caps sanitation before constructing backchannel sender pipeline.

