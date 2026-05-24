# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/hls/gsthlsdemux-playlist-loader.c

Source group: `group-024935-75d0fd3d56c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gsthlsdemux-playlist-loader.c`
- **Purpose:** Implements async media-playlist loading/reloading for HLS streams, including live refresh cadence, LL-HLS directives (`_HLS_skip`, `_HLS_msn`, `_HLS_part`), redirects, and retry/error handling.
- **Important symbols/config:** `PlaylistLoaderState` (`STOPPED/STARTING/LOADING/WAITING`), `GstHLSDemuxPlaylistLoaderPrivate`, `start_playlist_download()`, `on_download_complete()`, `handle_download_error()`, `get_playlist_reload_interval()`.
- **Dependencies:** `GstAdaptiveDemuxLoop` scheduler APIs, `DownloadHelper/DownloadRequest`, HLS playlist parser/model (`GstHLSMediaPlaylist`, `m3u8.h`), URI helpers (`GstUri`).
- **Integration role:** Used by each `GstHLSDemuxStream` as the authoritative source of playlist updates; emits success/error callbacks consumed by stream logic to sync segments and variant/rendition state.
- **Risks:** Complex state transitions around URI changes while a request is in-flight; delta-update merge fallback correctness (`delta_merge_failed`); timing math around request-time based reload scheduling.
- **Study notes:** Track ownership/lifetime of `download_request`, `pending_cb_id`, and URI fields; verify LL-HLS query ordering behavior is preserved (UTF-8 sorted query keys).

## `gsthlsdemux-playlist-loader.h`
- **Purpose:** Public interface for playlist loader object.
- **Important symbols/config:** `GstHLSDemuxPlaylistLoader`, success/error callback typedefs, API: `new`, `set_callbacks`, `start`, `stop`, `set_playlist_uri`, `has_current_uri`.
- **Dependencies:** GObject/GStreamer core, adaptive demux base headers, download helper/request APIs.
- **Integration role:** Boundary between stream control plane and playlist fetching state machine.
- **Risks:** Callback contracts are central; misuse can deadlock stream preparation or hide failures.
- **Study notes:** Keep this header aligned with private behavior in `.c` (especially callback threading expectations).

## `gsthlsdemux-preloader.c`
- **Purpose:** Handles LL-HLS preload hints by prefetching byte ranges and satisfying later stream `DownloadRequest`s from already-received data.
- **Important symbols/config:** `GstHLSDemuxPreloadRequest`, `active_preloads`, `gst_hls_demux_preloader_load/cancel/provide_request`, `gst_hls_demux_preloader_despatch`.
- **Dependencies:** `DownloadHelper`, `DownloadRequest` buffer/range APIs, `GstM3U8PreloadHint`.
- **Integration role:** Latency optimization layer between playlist hints and actual fragment/header request path.
- **Risks:** Single-target-per-preload behavior can evict older target requests; timing propagation logic is intricate; cancellation is async and callback ordering sensitive.
- **Study notes:** Validate range-matching edge cases (`range_end == -1`, unknown content-length) and behavior when preload data is partially consumed then reused.

## `gsthlsdemux-preloader.h`
- **Purpose:** Declares preloader struct and API.
- **Important symbols/config:** `GstHLSDemuxPreloader` fields (`download_helper`, `active_preloads`), load/cancel/provide APIs.
- **Dependencies:** `m3u8.h`, `downloadrequest.h`, `downloadhelper.h`.
- **Integration role:** Lightweight service object owned by `GstHLSDemuxStream`.
- **Risks:** Struct is non-opaque; callers can couple to internals.
- **Study notes:** Ownership note says `download_helper` is owned by demuxer; ensure lifecycle order follows that.

## `gsthlsdemux-stream.c`
- **Purpose:** Core per-stream execution: playlist-driven fragment selection, data download processing, parser/typefind, timestamp sync/resync, decryption, rendition/variant switching, preload usage.
- **Important symbols/config:** Class vfunc overrides (`update_fragment_info`, `submit_request`, `advance_fragment`, etc.), parser pipeline (`gst_hls_demux_typefind_stream`, `gst_hls_demux_handle_buffer_content`), sync logic (`gst_hlsdemux_stream_handle_internal_time`), crypto backends (OpenSSL/Nettle/libgcrypt).
- **Dependencies:** AdaptiveDemux2 stream base, playlist loader/preloader, m3u8 models, parser helpers in `gsthlsdemux-util.c`, crypto libs (build-time).
- **Integration role:** Data plane of HLS playback; bridges manifest/playlist state to actual segment bytes and downstream buffers/tags.
- **Risks:** High complexity in LL-HLS partial-segment transitions and resync; buffer state machines (`pending_*`) are error-prone; decryption unpadding assumes PKCS#7 and correct fragment boundaries.
- **Study notes:** Focus on transitions around `GST_ADAPTIVE_DEMUX_FLOW_RESTART_FRAGMENT`, `LOST_SYNC`, and how playlist updates remap `current_segment`/`part_idx`.

## `gsthlsdemux-stream.h`
- **Purpose:** Defines `GstHLSDemuxStream` state layout and stream-facing helper APIs.
- **Important symbols/config:** `GstHLSParserType`, stream fields for playlist/preload/decrypt/parser state, APIs for seek/playlist URI loading/current URI check/pending-data clear/internal-time handling.
- **Dependencies:** GStreamer base, `m3u8`, `gstisoff`, demux headers, preload + playlist-loader headers, optional crypto headers.
- **Integration role:** Shared contract across stream implementation and demux/util modules.
- **Risks:** Large mutable struct increases coupling and invariants burden.
- **Study notes:** Map each field to its lifecycle phase (playlist selection, fragment processing, teardown).

## `gsthlsdemux-util.c`
- **Purpose:** Parser/timestamp utility layer for MPEG-TS, ISOBMFF, ID3 timestamp tags, and WebVTT time remapping; includes UTF-8 buffer extraction helper.
- **Important symbols/config:** `gst_hlsdemux_handle_content_*` functions, MPEG-TS parsing macros, `gst_hls_buf_to_utf8_text`, `convert_webvtt_to_stream_time`.
- **Dependencies:** GStreamer buffer/tag/byte-reader APIs, `gstisoff` parser structs, stream time-map functions.
- **Integration role:** Called by stream content-processing step to derive internal time and reconcile segment timing.
- **Risks:** Hand-rolled TS parsing is fragile; `handle_pmt()` is effectively stubbed (`return FALSE`); suspicious PAT macro typo exists but appears unused.
- **Study notes:** Verify parser behavior on malformed inputs and very small buffers; WebVTT out-of-bounds resync path is critical for subtitle stability.

## `gsthlsdemux.c`
- **Purpose:** Main `hlsdemux2` element implementation: lifecycle, manifest processing, variant selection/switching/failover, time-map management, key retrieval cache, integration with adaptive demux baseclass.
- **Important symbols/config:** property `start-bitrate`, `gst_hls_demux_process_initial_manifest`, `gst_hls_demux_change_variant_playlist`, `gst_hls_demux_handle_variant_playlist_update(_error)`, time-map add/prune/update helpers.
- **Dependencies:** AdaptiveDemux base + private hooks, stream module, m3u8 master/media playlist logic, download helper for key fetch.
- **Integration role:** Control-plane orchestrator across all HLS streams; owns global variant/timeline state.
- **Risks:** Two `while ((flow_ret = func(...) == BUSY))` patterns appear precedence-bug-prone (assigning boolean instead of flow code) in wait/seek loops; variant failover and pending/current variant synchronization is subtle.
- **Study notes:** Audit all wait loops and flow-return handling; validate lost-sync reset behavior across variant and rendition streams.

## `gsthlsdemux.h`
- **Purpose:** Public/private header for demux type, shared enums/structs, and cross-module function declarations.
- **Important symbols/config:** `GstHLSDemux` struct fields (`master`, `main_playlist`, `current_variant`, `mappings`, key cache), `GstHLSParserResult`, key/time-map/content-handler APIs.
- **Dependencies:** GStreamer core/base, `m3u8`, `gstisoff`, adaptive demux.
- **Integration role:** Central contract between demux core, stream, playlist loader, and util parser modules.
- **Risks:** Exposes many internal helpers; API boundary between “public” and internal is mixed.
- **Study notes:** Good entry point for building a call graph of demux-stream-util interactions.

## `gsthlselement.c`
- **Purpose:** One-time debug category initialization helper for HLS NG module.
- **Important symbols/config:** `hls2_element_init()`, `GST_DEBUG_CATEGORY (hls2_debug)`, `g_once_init_enter/leave`.
- **Dependencies:** GStreamer debug infrastructure.
- **Integration role:** Called during type registration paths to ensure logging category exists.
- **Risks:** Minimal.
- **Study notes:** Mostly bootstrap; no playback logic here.

## `gsthlselements.h`
- **Purpose:** Tiny declaration header for element init and debug category extern.
- **Important symbols/config:** `hls2_element_init()`, `GST_DEBUG_CATEGORY_EXTERN (hls2_debug)`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Shared include for modules needing HLS category/init symbol.
- **Risks:** Minimal.
- **Study notes:** Pure wiring header.

