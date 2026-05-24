# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/sctpassociation.c

Source group: `group-024315-8ae973b5ec3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/gstsctpdec.c`
- **Purpose:** Implements `sctpdec` (`GstElement`) that accepts `application/x-sctp` on one sink pad and exposes dynamic `src_%u` pads per SCTP stream, forwarding reassembled user messages with receive metadata.
- **Important symbols/config:**
  - Properties: `sctp-association-id`, `local-sctp-port`, `automatic-association-id` (since 1.28).
  - Signal: `reset-stream` (action signal) triggers local stream reset + pad removal flow.
  - Per-stream pad subtype `GstSctpDecPad` with `GstDataQueue` and a pad task (`gst_sctp_data_srcpad_loop`).
  - Uses `GstFlowCombiner` to aggregate downstream flow statuses across dynamic src pads.
- **Dependencies:** GStreamer core/base (`GstElement`, `GstPad`, `GstDataQueue`, `GstFlowCombiner`), SCTP receive meta (`gst/sctp/sctpreceivemeta.h`), internal `GstSctpAssociation`.
- **Integration role:** Decoder side companion to `sctpenc`; binds `local-sctp-port` to association `local-port`, receives raw SCTP packets from upstream transport, emits one pad per SCTP stream, and propagates flush/state transitions to per-stream queues/tasks.
- **Risks/notes:**
  - Queue fullness policy is effectively unbounded (`data_queue_check_full_cb` always `FALSE`), so backpressure/memory growth risk under slow consumers.
  - `on_receive()` uses `g_assert(src_pad)` after dynamic pad lookup; rare creation failures become hard aborts.
  - EOS/CAPS/STREAM_START from upstream are dropped and regenerated; pipeline behavior depends on this element’s custom event semantics.
- **Study notes:** Focus on dynamic pad lifecycle (`get_pad_for_stream_id`/`remove_pad`) and task/flush transitions; these govern correctness under renegotiation and disconnects.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/gstsctpdec.h`
- **Purpose:** Public type/ABI declaration for `GstSctpDec`.
- **Important symbols/config:**
  - Struct fields show operational model: single sink pad, flow combiner, current association, optional auto-created association, stream-reset handler id.
  - Class vfunc `on_reset_stream`.
- **Dependencies:** GStreamer headers + local `sctpassociation.h`.
- **Integration role:** Contract used by plugin registration and any in-tree code instantiating/configuring `sctpdec`.
- **Risks/notes:** Struct is not opaque; internal layout is exposed to in-tree consumers, increasing ABI sensitivity if fields change.
- **Study notes:** Match property semantics here with implementation in `.c` when auditing behavior changes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/gstsctpenc.c`
- **Purpose:** Implements `sctpenc` (`GstElement`) that accepts request sink pads (`sink_%u`, one per SCTP stream) and outputs SCTP packets on a single `application/x-sctp` src pad.
- **Important symbols/config:**
  - Properties: `sctp-association-id`, `remote-sctp-port`, `use-sock-stream`.
  - Signals: `sctp-association-established` (boolean), `bytes-sent` action signal per stream.
  - Per-pad subtype `GstSctpEncPad` stores stream config (`stream_id`, `ppid`, ordering, partial reliability), byte counters, and cond/mutex for send scheduling.
  - `pending_pads` queue serializes send access and coordinates partial writes/retries.
- **Dependencies:** GStreamer core/base, SCTP send metadata (`gst/sctp/sctpsendmeta.h`), internal `GstSctpAssociation`.
- **Integration role:** Encoder side of SCTP plugin; consumes arbitrary upstream payloads/caps hints, maps them into SCTP send parameters, and emits raw SCTP packets for transport elements.
- **Risks/notes:**
  - Queue fullness callback also never reports full; potential memory growth if downstream blocks.
  - Send fairness/throughput depends on `pending_pads` + condition signaling; subtle deadlock/starvation bugs would be concurrency-sensitive.
  - `gst_sctp_association_send_data` partial-send loop retries with timed waits; latency/backpressure tuning is fixed (`BUFFER_FULL_SLEEP_TIME`).
- **Study notes:** Critical path is `gst_sctp_enc_sink_chain` + `on_sctp_packet_out`; verify lock ordering and wakeup logic before refactors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/gstsctpenc.h`
- **Purpose:** Public type/ABI declaration for `GstSctpEnc`.
- **Important symbols/config:**
  - Struct exposes src pad state (`src_ret`, `need_stream_start_caps`, `need_segment`), association settings, outbound queue, and `pending_pads`.
  - Class vfuncs: association-established callback and bytes-sent query hook.
- **Dependencies:** GStreamer + local `sctpassociation.h`.
- **Integration role:** Declares element internals consumed by plugin and implementation compilation units.
- **Risks/notes:** Non-opaque struct again increases ABI fragility for field changes.
- **Study notes:** Compare field defaults in `gst_sctp_enc_init` and association defaults to avoid mismatched assumptions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/gstsctpplugin.c`
- **Purpose:** Plugin entrypoint registering `sctpenc` and `sctpdec`.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer plugin API, encoder/decoder headers.
- **Integration role:** Binds this directory into a loadable `sctp` plugin module.
- **Risks/notes:** `ret |= GST_ELEMENT_REGISTER(...)` can report success if only one registration succeeds; stricter success semantics would typically require both.
- **Study notes:** Small but high-impact file for plugin load diagnostics and registration failure handling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/meson.build`
- **Purpose:** Build orchestration for SCTP plugin and usrsctp dependency selection.
- **Important symbols/config:**
  - Source/header lists and plugin doc-source registration.
  - Feature gates: `sctp` option depends on enabled `webrtc`.
  - Dependency strategy: prefer system `usrsctp` unless `sctp-internal-usrsctp` forces/bypasses it; falls back to bundled `subdir('usrsctp')`.
  - Adds `-DSCTP_DEBUG` when GStreamer debug is enabled.
- **Dependencies:** Meson options/toolchain checks, `usrsctp`, `gst_dep`, `gstbase_dep`, `gstsctp_dep`, optional `ws2_32` on Windows.
- **Integration role:** Controls whether SCTP support is built and how linked across platforms.
- **Risks/notes:** Option interplay is nontrivial; misconfiguration can silently skip plugin build when optional.
- **Study notes:** For build failures, inspect `sctp_option` + `sctp-internal-usrsctp` + header/library discovery path first.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/sctpassociation.c`
- **Purpose:** Core SCTP association manager wrapping `usrsctp` in a GObject with shared association registry, state machine, callbacks, and socket lifecycle.
- **Important symbols/config:**
  - State enum registration + property `state`; transitions via `gst_sctp_association_change_state`.
  - Global association map (`association-id` -> object) with static lock; helper APIs `get()` and `create()`.
  - usrsctp initialization once on first association; teardown on last finalize.
  - Socket setup (`create_sctp_socket`) enables nonblocking I/O, explicit EOR, stream reset, event subscriptions, PMTU tuning.
  - Data path APIs: `incoming_packet`, `send_data`, callback hooks `set_on_packet_out` / `set_on_packet_received`.
- **Dependencies:** `usrsctp`, GLib threading/collections, GStreamer logging/flow return types.
- **Integration role:** Shared transport/session layer used by both `sctpenc` and `sctpdec`; mediates SCTP handshake, packetization, notifications, and stream reset signaling.
- **Risks/notes:**
  - Complex async state model (callbacks + socket notifications + external property binding) is race-prone.
  - `handle_stream_reset_event` checks the same denied flag twice (likely typo), suggesting logic fragility in reset handling.
  - `send_data` leaves fragmentation of oversized user messages as TODO; interoperability/performance may depend on peer behavior.
- **Study notes:** Most critical file for correctness; trace state transitions (`NEW->READY->CONNECTING->CONNECTED`) and callback registration preconditions (`maybe_set_state_to_ready`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/sctpassociation.h`
- **Purpose:** Public API/ABI for SCTP association object and related enums/callback types.
- **Important symbols/config:**
  - Enums for association state and partial reliability policies.
  - Callback typedefs for inbound user messages and outbound packet emission.
  - Public methods for association acquisition/creation, start, send, receive input, reset stream, force close.
- **Dependencies:** GLib/GObject, GStreamer, `usrsctp.h` (with `INET`/`INET6` defines).
- **Integration role:** Contract layer between SCTP elements and underlying usrsctp-backed association implementation.
- **Risks/notes:** Direct exposure of internal struct fields constrains implementation evolution; API consumers can become tightly coupled.
- **Study notes:** Useful as canonical surface when mapping element behavior to association capabilities and expected call order.

