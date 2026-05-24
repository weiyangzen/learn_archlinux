# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoraparse.h

Source group: `group-024731-df1d7dbc72ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheora.c`
- **Purpose:** Plugin entrypoint; registers Theora elements into GStreamer (`theoradec`, `theoraenc`, `theoraparse`).
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(...)`, `GST_PLUGIN_DEFINE(...)` metadata (`name=theora`, LGPL, package/origin macros).
- **Dependencies:** GStreamer core API plus local element headers.
- **Integration role:** Bridges compiled element types into a loadable `gsttheora` plugin module.
- **Risks:** `ret |= ...` means success if any registration succeeds; this is likely intentional for conditionally-built elements, but can mask partial registration failures.
- **Study notes:** Keep this file in sync with `meson.build` conditional compilation paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoradec.c`
- **Purpose:** Implements `theoradec` (`GstVideoDecoder`) to decode `video/x-theora` into raw YUV (`I420`, `Y42B`, `Y444`).
- **Important symbols/config:** Lifecycle hooks (`start/stop/flush/set_format/parse/handle_frame`), header/data handlers (`theora_handle_*`), telemetry properties (`visualize-*`) gated by `th_decode_ctl` support checks.
- **Dependencies:** GStreamer video decoder framework, tag parsing (`vorbiscomment`), libtheora decode API (`th_decode_*`), Ogg packet semantics.
- **Integration role:** Consumes header packets from either stream data or `caps.streamheader`, negotiates output state/colorimetry/PAR, emits decoded frames and tags.
- **Risks:** Manual plane copy/crop path is unavoidable and perf-sensitive; odd-offset width/height fixups are fragile; decode drops until keyframe after flush/discontinuity by design; negotiation failures surface as flow errors.
- **Study notes:** Key control flow is `theora_dec_decode_buffer()` dispatching header vs data; `GST_CUSTOM_FLOW_DROP` is used internally to map “parsed but not output” to `gst_video_decoder_drop_frame()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoradec.h`
- **Purpose:** Declares `GstTheoraDec` type and decoder instance state.
- **Important symbols/config:** GObject type macros, `GST_ELEMENT_REGISTER_DECLARE(theoradec)`, fields for libtheora state (`th_dec_ctx`, `th_setup_info`, `th_info`, `th_comment`), negotiation state, telemetry ints.
- **Dependencies:** `gstvideodecoder.h`, `theora/theoradec.h`.
- **Integration role:** Shared contract between decoder implementation and plugin registration.
- **Risks:** State ownership is manual; correctness depends on init/stop symmetry in `.c`.
- **Study notes:** `have_header`, `need_keyframe`, and codec states are central for stream recovery and renegotiation behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoraenc.c`
- **Purpose:** Implements `theoraenc` (`GstVideoEncoder`) for raw YUV to Theora encoding, including optional 2-pass workflow.
- **Important symbols/config:** Property set (bitrate/quality, keyframe policy, speed/VP3 compatibility, rate control flags, multipass mode/file), format negotiation, header generation (`th_encode_flushheader`), packet push path, granulepos/timestamp mapping.
- **Dependencies:** GStreamer video encoder API, libtheora encoder API (`th_encode_*`), GLib I/O (`GIOChannel`) + `GstAdapter` for multipass cache.
- **Integration role:** Produces encoded packets + streamheaders in caps for muxers (e.g., oggmux), with correct keyframe flags and granule metadata.
- **Risks:** In `theora_enc_flush`, `rate_flags` uses `drop_frames` for all three flag checks (`CAP_OVERFLOW`, `CAP_UNDERFLOW`) instead of respective properties; likely a behavioral bug. Multipass file I/O errors can fail encoding mid-stream.
- **Study notes:** Dual timeline model is important: original PTS is preserved while running-time drives granulepos math; forced keyframe is emulated by temporarily changing max keyframe interval.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoraenc.h`
- **Purpose:** Declares `GstTheoraEnc` type, multipass enum, and encoder state layout.
- **Important symbols/config:** `GstTheoraEncMultipassMode`, encoder config/runtime fields (bitrate/quality toggles, keyframe controls, timestamps/granule offsets, multipass handles).
- **Dependencies:** `gstvideoencoder.h`, `gstadapter.h`, `theora/theoraenc.h`.
- **Integration role:** Defines internal state consumed by encoder lifecycle/property/frame handlers.
- **Risks:** Mixed static config and mutable runtime flags require locking discipline (`GST_OBJECT_LOCK` in `.c` for live property changes).
- **Study notes:** `packetno`, `pfn_offset`, `granulepos_offset` are key to understanding produced metadata consistency.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoraparse.c`
- **Purpose:** Implements `theoraparse` (`GstElement`) that extracts/forwards stream headers, reconstructs granulepos/timestamps/durations, and answers position/convert queries.
- **Important symbols/config:** Header staging (`streamheader[3]`), queueing (`buffer_queue`, `event_queue`), granule helpers (`make_granulepos`, `parse_granulepos`), bitstream-version compatibility handling (`is_old_bitstream`), optional sync-point adjustment logic (property code currently `#if 0`).
- **Dependencies:** GStreamer pad/event/query APIs, libtheora header parser (`th_decode_headerin`), Ogg granulepos conventions.
- **Integration role:** Normalizes Theora packet metadata for downstream muxers/sinks and supports remux/live-multiclient scenarios via `caps.streamheader`.
- **Risks:** `theora_parse_chain` reads `map.data[0]` before checking `map.size >= 1`; potential invalid read on zero-length buffers. Uses deprecated `GValueArray` concepts (currently disabled), suggesting legacy maintenance area.
- **Study notes:** Core behavior is queue-until-granulepos-known then drain; EOS has a special “premature drain” path to salvage queued packets.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/gsttheoraparse.h`
- **Purpose:** Declares parser type and persistent parser state.
- **Important symbols/config:** Pads, streamheader flags/buffers, event/data queues, parsed `th_info/th_comment`, frame tracking (`prev_frame`, `prev_keyframe`), granule shift/offset, sync-point storage (`times`, `npairs`).
- **Dependencies:** GStreamer core + libtheora decode header structs.
- **Integration role:** Shared structure for parser lifecycle, chain/event/query paths.
- **Risks:** Queue/resource cleanup correctness depends on state transitions and dispose; stale headers/queues could leak or mis-sequence events if not reset.
- **Study notes:** `is_old_bitstream` plus `shift` drives all granule conversion correctness.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/theora/meson.build`
- **Purpose:** Build logic for Theora plugin sources, docs source indexing, and conditional codec feature inclusion.
- **Important symbols/config:** Base sources always include `gsttheora.c` + `gsttheoraparse.c`; decoder/encoder sources added only if corresponding deps found (`theoradec`, `theoraenc` >= 1.1).
- **Dependencies:** Meson `dependency(...)` on libtheora split libs, plus GStreamer deps (`video_dep`, `tag_dep`, `gst_dep`, `gst_base_dep`).
- **Integration role:** Produces `gsttheora` shared library and installs into GStreamer plugin dir when at least one codec dep is present.
- **Risks:** Partial builds are valid (e.g., parse-only + one codec path), so runtime feature availability depends on build environment.
- **Study notes:** `plugin_sources` doc mapping includes headers and selected sources, useful for generated plugin documentation pipelines.

