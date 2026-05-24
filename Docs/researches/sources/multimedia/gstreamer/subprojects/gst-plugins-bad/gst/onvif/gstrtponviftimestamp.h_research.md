# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/onvif/gstrtponviftimestamp.h

Source group: `group-024483-7a603b889b4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstrtponvif.c`
**Purpose**
- Plugin entrypoint for ONVIF RTP support in `gst-plugins-bad`; registers ONVIF-related elements into GStreamer.

**Important symbols/config**
- `plugin_init(GstPlugin *plugin)`: calls `GST_ELEMENT_REGISTER(rtponviftimestamp, plugin)` and `GST_ELEMENT_REGISTER(rtponvifparse, plugin)`.
- `GST_PLUGIN_DEFINE(...)`: declares plugin metadata (`name=rtponvif`, description, version/package macros).

**Dependencies**
- Core GStreamer (`<gst/gst.h>`).
- Local element declarations: `gstrtponviftimestamp.h`, `gstrtponvifparse.h`.

**Integration role**
- Glue module: without this registration unit, the two ONVIF RTP elements are not discoverable/usable by pipelines.

**Risks**
- `ret |= ...` accumulates success with OR semantics; if one register succeeds, return can still be true even if the other fails (partial registration ambiguity).

**Study notes**
- Check whether other plugins in-tree use stricter registration error handling for consistency.

---

### `gstrtponvifparse.c`
**Purpose**
- Implements `rtponvifparse`: reads ONVIF RTP header extension from incoming RTP packets and maps extension content into buffer timestamps/flags/events.

**Important symbols/config**
- Element type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE(rtponvifparse, ...)`.
- Pads: always sink/src, both `application/x-rtp`.
- ONVIF extension constants: `EXTENSION_ID 0xABAC`, `EXTENSION_SIZE 3` (3 32-bit words).
- `handle_buffer(...)`:
- Extracts extension via `gst_rtp_buffer_get_extension_data`.
- Converts NTP seconds/fraction to `GST_BUFFER_PTS`.
- Reads flag byte and maps:
- `C` bit -> `GST_BUFFER_FLAG_DELTA_UNIT` inverse mapping.
- `D` bit -> `GST_BUFFER_FLAG_DISCONT`.
- `T` bit -> request EOS emission downstream.
- `gst_rtp_onvif_parse_chain(...)`: pushes buffer, then emits EOS event if `T` was set.

**Dependencies**
- RTP buffer API: `<gst/rtp/gstrtpbuffer.h>`.
- GStreamer core element/pad/event APIs.

**Integration role**
- Downstream-side interpreter of ONVIF RTP metadata; makes absolute timing and continuity markers visible to generic GStreamer components.

**Risks**
- EOS behavior: `T` triggers immediate EOS after pushing one packet; downstream handling may terminate abruptly if sender sets `T` unexpectedly.
- Partial ONVIF support: `E` and `cseq` are parsed but not acted on (`TODO`), so semantic loss is possible.
- Strict extension id/size match; variant/nonconforming senders are silently ignored.

**Study notes**
- Confirm ONVIF extension layout against spec revision used by sender.
- Review whether PTS-only assignment (not DTS) is sufficient for target decoders.

---

### `gstrtponvifparse.h`
**Purpose**
- Public type declaration for `GstRtpOnvifParse` element.

**Important symbols/config**
- Standard GObject/GStreamer type macros (`GST_TYPE_RTP_ONVIF_PARSE`, casts/checks).
- Struct fields: minimal `GstElement` + `sinkpad`/`srcpad`.
- Registration declaration: `GST_ELEMENT_REGISTER_DECLARE(rtponvifparse)`.

**Dependencies**
- `<gst/gst.h>` only.

**Integration role**
- Interface boundary used by plugin registration and element implementation compilation.

**Risks**
- No private struct separation; ABI changes to struct layout would be breaking if externally relied on.

**Study notes**
- Typical older-style in-tree header; modern patterns may hide instance internals in private data.

---

### `gstrtponviftimestamp.c`
**Purpose**
- Implements `rtponviftimestamp`: writes ONVIF RTP extension into outgoing RTP packets using UTC timing and ONVIF control flags (C/E/D/T), including segment/discontinuity handling.

**Important symbols/config**
- Element type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE(rtponviftimestamp, ...)`.
- Properties:
- `ntp-offset` (`uint64`, default `GST_CLOCK_TIME_NONE`/auto).
- `cseq` (`uint`).
- `set-e-bit`, `set-t-bit` (latency +1 packet behavior).
- `drop-out-of-segment` (drop invalid stream-time conversion).
- `use-reference-timestamps` (since 1.22; use `GstReferenceTimestampMeta` instead of offset method).
- Runtime state control:
- `send_cached_buffer_and_events` / `purge_cached_buffer_and_events`.
- Event handler reacts to custom `GstOnvifTimestamp` events (`ntp-offset`, `discont`), EOS, FLUSH_STOP, SEGMENT.
- Timestamp sources:
- `get_utc_from_reference_timestamp`: uses `timestamp/x-unix` meta + UNIX→NTP epoch delta.
- `get_utc_from_offset`: segment stream-time + `ntp_offset`.
- ONVIF extension writing:
- `EXTENSION_ID 0xABAC`, `EXTENSION_SIZE 3`.
- Writes 64-bit NTP fixed-point timestamp, flag byte, low byte of `cseq`, then 3 zero bytes.

**Dependencies**
- GStreamer core + RTP APIs.
- `GstReferenceTimestampMeta`, `GstSegment`, event/pad chain and chain_list APIs.

**Integration role**
- Upstream-side complement to `rtponvifparse`; encodes ONVIF playback semantics into RTP extension for ONVIF-aware receivers.

**Risks**
- Requires time segment before valid operation; otherwise hard error.
- Auto `ntp-offset` inference depends on element clock/base-time; buffer arrival in PAUSED without clock leads to failure.
- With `set-e-bit`/`set-t-bit`, one-buffer/list caching introduces ordering/latency complexity; misordered events can affect flag correctness.
- `drop-out-of-segment=true` can convert timing edge cases into stream errors.
- Custom event parsing is strict; malformed events fail handling.

**Study notes**
- The chain-list override is intentional to avoid writability loss from default list path.
- Good candidate for targeted tests around EOS + cached buffer, discontinuity events, and reference-timestamp mode fallback behavior.

---

### `gstrtponviftimestamp.h`
**Purpose**
- Public type/state declaration for `GstRtpOnvifTimestamp`.

**Important symbols/config**
- Type macros and registration declaration.
- Instance struct exposes operational state:
- Config properties (`prop_*`), live runtime flags (`set_d_bit/set_e_bit/set_t_bit`), segment, event queue, cached buffer/list, list size.
- `reference_timestamp_id` caps identifier (`timestamp/x-unix`) storage.

**Dependencies**
- `<gst/gst.h>` and GStreamer object types (`GstSegment`, `GstBufferList`, etc.).

**Integration role**
- Shared declaration used by implementation and plugin registration.

**Risks**
- Public struct includes many mutable internals; ABI sensitivity and tighter coupling for any external code touching instance fields directly.

**Study notes**
- Internal comments clarify event-driven discontinuity model and cached-buffer usage when E/T bits are enabled.

---

### `meson.build`
**Purpose**
- Build definition for ONVIF plugin library in `gst/onvif`.

**Important symbols/config**
- `onvif_sources`: `gstrtponvif.c`, `gstrtponvifparse.c`, `gstrtponviftimestamp.c`.
- `onvif_headers`: corresponding public headers.
- Documentation source aggregation into `plugin_sources['rtponvif']`.
- Feature gate: `if get_option('onvif').disabled() subdir_done()`.
- Library target: `library('gstrtponvif', ...)` with `gst_plugins_bad_args`, `configinc`, deps `[gstrtp_dep, gstbase_dep]`, installed to `plugins_install_dir`.
- Adds target to `plugins` array.

**Dependencies**
- Meson options and parent-scope vars (`plugin_sources`, `plugins`, dependency objects).

**Integration role**
- Controls whether ONVIF plugin is compiled and installed; ties sources into gst-plugins-bad plugin set and docs indexing.

**Risks**
- Build disabled by option silently removes runtime feature; packaging must align with expected ONVIF capabilities.
- Depends on parent-provided variables; refactors upstream can break this subdir if contracts change.

**Study notes**
- Useful checkpoint when tracing why `rtponvif*` elements are missing at runtime: verify `-Donvif=enabled` and plugin install path.

