# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/hls/gsthlsdemux-util.c

Source group: `group-024275-350fdd7b5e72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gsthlsdemux-util.c`
- **Purpose:** Utility parser for HLS fragment timing extraction, for both MPEG-TS PCR and ID3 timestamp modes.
- **Important symbols/config:** `GstHLSTSReader`, `IS_MPEGTS_HEADER`, `find_offset()`, `handle_pat()/handle_pmt()/handle_pcr()`, `gst_hlsdemux_tsreader_find_pcrs()`, `GST_HLS_TSREADER_MPEGTS/ID3`.
- **Dependencies:** GStreamer core/buffer mapping, tag APIs (`gst_tag_get_id3v2_tag_size`, `gst_tag_list_from_id3v2_tag`), `gsthlsdemux.h`.
- **Integration role:** Called from demux fragment data path to discover timing and optional in-band tags before pushing downstream.
- **Risks:** TS packet size hardcoded to 188 (comment notes 192/204/208 TODO); PMT/PAT assumes single-packet tables; ID3 path stops retrying after first parse attempt (`have_id3`).
- **Study notes:** Reader state persists `first_pcr/last_pcr` across buffers, enabling incremental PCR detection across chunked downloads.

## `gsthlsdemux.c`
- **Purpose:** Main HLS demuxer element (`hlsdemux`) implementing manifest parsing, variant switching, fragment scheduling, decryption, and stream output.
- **Important symbols/config:** `GstAdaptiveDemuxClass` vfunc hooks, `gst_hls_demux_update_playlist()`, `gst_hls_demux_change_playlist()`, `gst_hls_demux_handle_buffer()`, `gst_hls_demux_data_received()`, crypto backends (`HAVE_OPENSSL/NETTLE/LIBGCRYPT`).
- **Dependencies:** `gstadaptivedemux`, URI downloader, `m3u8.c` model/parser, tag/typefind APIs, optional crypto libs.
- **Integration role:** Core playback-side HLS implementation in this plugin; coordinates with playlist model and per-stream TS reader/decrypt state.
- **Risks:** `GST_M3U8_CLIENT_LOCK/UNLOCK` are no-op macros (explicit `FIXME`), so code paths that appear synchronized are not; several lock calls use `self`/`hlsdemux` identifiers inconsistently, hidden by no-op macros; many `FIXME`s around multi-stream assumptions and discontinuity handling.
- **Study notes:** Variant transitions try to preserve sequence/position, and stream reuse is gated by media compatibility checks.

## `gsthlsdemux.h`
- **Purpose:** Public/private struct and API definitions for `GstHLSDemux` and `GstHLSDemuxStream`.
- **Important symbols/config:** `GstHLSTSReaderType`, `GstHLSTSReader`, pending-buffer fields, key/IV fields, conditional crypto context members.
- **Dependencies:** `m3u8.h`, `gstadaptivedemux`, optional crypto headers.
- **Integration role:** Contract between demux core and TS-reader utility; central state layout for per-stream processing.
- **Risks:** Large mutable stream state (pending buffers, decrypt state, offsets) requires strict lifecycle discipline.
- **Study notes:** `tsreader` is embedded per stream, not global, so timing detection is stream-local.

## `gsthlselement.c`
- **Purpose:** One-time initialization of shared HLS debug category.
- **Important symbols/config:** `hls_element_init()`, `GST_DEBUG_CATEGORY (hls_debug)`, `g_once_init_enter/leave`.
- **Dependencies:** `gsthlselements.h`.
- **Integration role:** Common init hook used by multiple HLS elements during registration.
- **Risks:** Minimal; only init logic.
- **Study notes:** Keeps debug category init idempotent across multiple element registrations.

## `gsthlselements.h`
- **Purpose:** Shared declarations for HLS plugin elements and debug category.
- **Important symbols/config:** `hls_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(...)` for `hlsdemux`, `hlssink`, `hlssink2`, `hls_debug`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Cross-file registration and shared debug plumbing.
- **Risks:** None significant.
- **Study notes:** Central header tying all three plugin elements together.

## `gsthlsplugin.c`
- **Purpose:** Plugin entrypoint registering HLS elements.
- **Important symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE`, `GST_ELEMENT_REGISTER(...)`.
- **Dependencies:** `gsthlselements.h`.
- **Integration role:** Produces `hls` plugin exposing demux + two sink elements.
- **Risks:** Registration result uses `ret |= ...`; semantics rely on registration macros returning truthy on success.
- **Study notes:** Thin bootstrap only; runtime behavior lives in individual elements.

## `gsthlssink.c`
- **Purpose:** Legacy `hlssink` element: accepts already-muxed stream (typically MPEG-TS), writes segments via `multifilesink`, updates M3U8 playlist.
- **Important symbols/config:** Properties (`location`, `playlist-location`, `max-files`, `target-duration`, `playlist-length`), probes for key-unit scheduling, `gst_hls_sink_write_playlist()`.
- **Dependencies:** `gstm3u8playlist`, `multifilesink`, video force-keyunit events, GLib file APIs.
- **Integration role:** Simple sink-side HLS segmenter relying on upstream muxing and keyframe control.
- **Risks:** Playlist writes are direct file writes (no atomic rename here); internal state depends on force-key-unit timing; no explicit thread locking around playlist state.
- **Study notes:** Uses downstream/upstream key-unit events plus `chain_list` handling to maintain segment cadence.

## `gsthlssink.h`
- **Purpose:** Struct/API declarations for `GstHlsSink`.
- **Important symbols/config:** Embedded `GstM3U8Playlist`, ghost pad, multifilesink handle, segmentation state (`index`, `waiting_fku`, `last_running_time`).
- **Dependencies:** `gstm3u8playlist.h`, GStreamer core.
- **Integration role:** Declares runtime state used by `gsthlssink.c`.
- **Risks:** Macro typo risk: `GST_IS_HLS_SINK_CLASS(obj)` uses `klass` token in body.
- **Study notes:** State model is simple single-stream sink pipeline wrapper.

## `gsthlssink2.c`
- **Purpose:** Newer `hlssink2`: accepts elementary streams, muxes internally (`splitmuxsink` + `mpegtsmux`), manages playlist and fragment lifecycle.
- **Important symbols/config:** Request pads (`audio`, `video`), properties including `send-keyframe-requests` and `enable-program-date-time`, signals `get-playlist-stream`, `get-fragment-stream`, `delete-fragment`.
- **Dependencies:** `splitmuxsink`, `giostreamsink`, `mpegtsmux`, `gstm3u8playlist`, GIO output streams.
- **Integration role:** More flexible sink for app-managed storage and better fragment boundary handling.
- **Risks:** If no stream handler is connected and default stream creation fails, element errors out; fragment deletion policy tied to `max-files` queue bookkeeping.
- **Study notes:** Signal-based stream injection is key extensibility point (custom storage, remote uploads, etc.).

## `gsthlssink2.h`
- **Purpose:** Struct/API declarations for `GstHlsSink2`.
- **Important symbols/config:** splitmux/giostream handles, runtime timing fields (`base_running_time`, `current_running_time_start`), signal vfuncs for stream provisioning.
- **Dependencies:** GStreamer core, GIO, `gstm3u8playlist`.
- **Integration role:** ABI contract for hlssink2 implementation and subclass/custom signal handlers.
- **Risks:** Similar macro typo pattern: `GST_IS_HLS_SINK2_CLASS(obj)` body references `klass`.
- **Study notes:** Designed for one audio + one video requested pad in this implementation.

## `gstm3u8playlist.c`
- **Purpose:** Writer-side in-memory M3U8 playlist builder/renderer used by sink elements.
- **Important symbols/config:** `GstM3U8Playlist`, entry queue management, `gst_m3u8_playlist_add_entry[_with_pts]()`, `gst_m3u8_playlist_render()`, PROGRAM-DATE-TIME formatting.
- **Dependencies:** GLib `GQueue`, `GDateTime`, GStreamer time utils.
- **Integration role:** Shared helper for both sinks to emit valid media playlists.
- **Risks:** Target duration computed from observed entry durations; wrong/invalid durations propagate directly into manifest; no explicit synchronization.
- **Study notes:** `calc_start_date_time()` derives wall-clock alignment from element clock/base-time and running-time.

## `gstm3u8playlist.h`
- **Purpose:** API and struct definitions for sink-side playlist builder.
- **Important symbols/config:** `GstM3U8Playlist`, `GstM3U8PlaylistRenderState`, add-entry/render/calc-start-time APIs.
- **Dependencies:** GLib + GStreamer.
- **Integration role:** Shared interface consumed by `hlssink` and `hlssink2`.
- **Risks:** `type` field is int-like internal enum exposed in struct; callers could misuse internals.
- **Study notes:** Windowed playlist behavior controlled by `window_size` (0 => effectively unbounded).

## `m3u8.c`
- **Purpose:** Reader-side HLS playlist parser/model for demux path (master + media playlists, sequence tracking, variant/media selection).
- **Important symbols/config:** `gst_m3u8_update()`, `gst_hls_master_playlist_new_from_data()`, `gst_m3u8_get_next_fragment()`, `gst_m3u8_advance_fragment()`, `gst_hls_master_playlist_get_variant_for_bitrate()`.
- **Dependencies:** GLib strings/lists/atomics, GStreamer URI/time/date APIs, `m3u8.h`.
- **Integration role:** Core manifest/fragment state machine used by `hlsdemux`.
- **Risks:** Parsing mutates input buffer in place; many edge cases rely on tolerant parsing/logging; URI joining is custom and may be fragile on unusual URLs/query layouts.
- **Study notes:** Handles encryption tags (`EXT-X-KEY`), byte ranges, init segments (`EXT-X-MAP`), discontinuities, and inferred media sequence continuity when `EXT-X-MEDIA-SEQUENCE` is absent.

## `m3u8.h`
- **Purpose:** Data model and APIs for playlist/variant/media structures used by demux.
- **Important symbols/config:** `GstM3U8`, `GstM3U8MediaFile`, `GstHLSVariantStream`, `GstHLSMasterPlaylist`, lock macros, `GST_M3U8_LIVE_MIN_FRAGMENT_DISTANCE`.
- **Dependencies:** GStreamer core.
- **Integration role:** Shared contract across demux and parser files.
- **Risks:** Exposes many mutable fields publicly; misuse outside locking macros can cause races.
- **Study notes:** Separates master-level variant metadata from per-variant media playlist runtime state.

## `meson.build`
- **Purpose:** Build definition for HLS plugin library `gsthls`.
- **Important symbols/config:** source/header lists, `hls` and `hls-crypto` options, compile defines (`HAVE_NETTLE`, `HAVE_LIBGCRYPT`, `HAVE_OPENSSL`, `-DGST_USE_UNSTABLE_API`), dependency wiring.
- **Dependencies:** `gstpbutils`, `gsttag`, `gstvideo`, `gstadaptivedemux`, `gsturidownloader`, `gio`, `libm`, optional crypto backend.
- **Integration role:** Controls plugin compilation, backend selection, and install into plugins dir.
- **Risks:** Crypto optional in `auto` mode can produce build without decryption support (runtime encrypted-stream failure path).
- **Study notes:** Backend selection order is `nettle` -> `libgcrypt` -> `openssl` when `hls-crypto=auto`.

