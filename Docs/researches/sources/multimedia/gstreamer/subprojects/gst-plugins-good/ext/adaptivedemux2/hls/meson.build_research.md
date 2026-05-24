# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/hls/meson.build

Source group: `group-024936-596c23b8ab91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/hls/m3u8.c`

**Purpose**
- Core HLS manifest implementation for adaptivedemux2: parses media playlists and master playlists, stores normalized in-memory models, resolves URIs, and provides seek/sync/segment-selection logic (including LL-HLS parts).

**Important symbols / configuration**
- Lifecycle/refcount APIs:
  - `gst_hls_media_playlist_ref/unref`
  - `gst_m3u8_media_segment_ref/unref`
  - `gst_m3u8_partial_segment_ref/unref`
  - `gst_m3u8_preload_hint_ref/unref`
  - `gst_m3u8_init_file_ref/unref`
- Media playlist parser:
  - `gst_hls_media_playlist_parse`
  - Handles tags like `#EXTINF`, `#EXT-X-KEY`, `#EXT-X-MAP`, `#EXT-X-PART`, `#EXT-X-PART-INF`, `#EXT-X-PRELOAD-HINT`, `#EXT-X-SERVER-CONTROL`, `#EXT-X-SKIP`, discontinuities, PDT, byteranges.
- LL-HLS behavior:
  - Partial segment parsing/placement, partial seek window, hold-back/part-hold-back logic.
- Sync and timeline:
  - `gst_hls_media_playlist_sync_to_segment`
  - `gst_hls_media_playlist_sync_to_playlist`
  - `gst_hls_media_playlist_recalculate_stream_time`
  - `gst_hls_media_playlist_recalculate_dsn`
- Seek/position:
  - `gst_hls_media_playlist_seek`
  - `gst_hls_media_playlist_find_position`
  - `gst_hls_media_playlist_get_starting_segment`
- Master playlist parsing:
  - `hls_master_playlist_new_from_data`
  - `gst_hls_variant_parse`, `gst_m3u8_parse_media`
  - variant sorting/filtering and rendition-cap assignment.
- Utility:
  - `uri_join`, numeric parsers (`int_from_string`, `int64_from_string`, `double_from_string`), attribute tokenizer `parse_attributes`.

**Dependencies**
- GLib/GObject: atomic refs, `GPtrArray`, `GList`, `GDateTime`, string utils, mutex.
- GStreamer core + pbutils:
  - logging/debug macros, `GstClockTime`, `GstCaps`, codec-to-caps mapping (`gst_codec_utils_caps_from_mime_codec`).
- Local headers:
  - `m3u8.h`, `gstadaptivedemux.h`, `gsthlselements.h`.

**Integration role**
- Acts as the manifest/timeline engine consumed by HLS demux components (`gsthlsdemux*`): picks playable segment/part, keeps continuity across refreshes and renditions, exposes bitrate variant metadata/caps for stream selection.

**Risks / notable edge cases**
- Potential parse bug pattern: some `int64_from_string()` checks appear inverted in LL-HLS parsers (`EXT-X-PART BYTERANGE`, `EXT-X-PRELOAD-HINT BYTERANGE-*`), which could treat valid input as malformed.
- Potential null-deref/logic bug in `gst_hls_media_playlist_find_position`: branch uses `seg->stream_time` where `seg` may still be `NULL` (likely intended `cand`).
- `parse_attributes()` is a lightweight parser; quoted-comma handling is partial and may be fragile for unusual attribute formatting.
- DSN fallback behavior intentionally relaxes matching when server DSN is inconsistent across renditions; good for robustness but can hide upstream manifest quality issues.

**Study notes**
- Best entry points for behavior tracing:
  1. Parse: `gst_hls_media_playlist_parse` and `hls_master_playlist_new_from_data`
  2. Live sync: `gst_hls_media_playlist_sync_to_playlist`
  3. Playback targeting: `gst_hls_media_playlist_get_starting_segment` + `gst_hls_media_playlist_seek`
- For LL-HLS correctness, focus on part timeline assignment (`gst_m3u8_media_segment_fill_partial_stream_times`) and partial-only trailing segment handling.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/hls/m3u8.h`

**Purpose**
- Public/internal interface and data model for HLS playlist handling used by adaptivedemux2 HLS code.

**Important symbols / configuration**
- Core structs:
  - `GstHLSMediaPlaylist`, `GstM3U8MediaSegment`, `GstM3U8PartialSegment`, `GstM3U8InitFile`, `GstM3U8PreloadHint`
  - `GstHLSVariantStream`, `GstHLSRenditionStream`, `GstHLSMasterPlaylist`
  - `GstM3U8SeekResult`, `GstHLSTimeMap`
- Key macros:
  - `GST_HLS_MEDIA_PLAYLIST_IS_LIVE(m)` (`endlist == FALSE`)
  - lock helpers `GST_HLS_MEDIA_PLAYLIST_LOCK/UNLOCK`
  - `GST_M3U8_LIVE_MIN_FRAGMENT_DISTANCE` (3 fragments)
  - `GST_HLS_M3U8_SEEK_FLAG_ALLOW_PARTIAL` (custom seek extension bit).
- Enums:
  - `GstHLSPlaylistType`
  - `GstM3U8PreloadHintType` bitmask
  - `GstHLSRenditionStreamType`
- API surface includes parsing, sync, seeking, fragment advance, duration/range queries, variant selection, and caps/common-type helpers.

**Dependencies**
- `gst/gst.h` for base GStreamer types (`GstClockTime`, `GstCaps`, `GstStreamType`, `GList`, etc.).
- Struct layout assumes GLib threading/refcount primitives and `GDateTime` use in implementation.

**Integration role**
- Contract between parser/timeline engine (`m3u8.c`) and HLS demux pipeline code; centralizes manifest-derived state and all operations other modules call during playlist refresh, ABR variant selection, and seek.

**Risks / notes**
- Several fields are mutable runtime state (`stream_time`, `discont_sequence`, `skipped_segments`, `last_data`), so call sites must respect lock/refcount conventions.
- LL-HLS behavior depends on optional fields (`partial_targetduration`, `part_hold_back`, partial arrays); callers should handle missing metadata robustly.

**Study notes**
- Read this header first to map ownership and invariants, then map each function to implementation in `m3u8.c`.
- Pay attention to which APIs return ref’d objects vs borrowed references.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/hls/meson.build`

**Purpose**
- Build wiring for HLS adaptivedemux2 sources/headers and optional crypto backend selection.

**Important symbols / configuration**
- Source/header lists include `hls/m3u8.c` and `hls/m3u8.h`.
- Option-driven crypto backend probe:
  - `hls-crypto` option values support `auto`, `nettle`, `libgcrypt`, `openssl`.
  - Adds compile defs: `-DHAVE_NETTLE`, `-DHAVE_LIBGCRYPT`, `-DHAVE_OPENSSL`.
- Dependency behavior:
  - In `auto`, missing crypto logs a message.
  - In explicit mode, missing selected backend is a hard error.
- Exposes `hls_dep` include dependency.

**Dependencies**
- Meson dependency discovery for `nettle`, `gcrypt` (via `cc.find_library`), and `openssl`.

**Integration role**
- Determines whether encrypted HLS support is compiled in and which crypto implementation the HLS plugin uses; directly affects runtime capability for `EXT-X-KEY` AES-128 handling paths elsewhere.

**Risks / study notes**
- Backend availability differs across build environments; explicit `hls-crypto` can break CI if dependency set is incomplete.
- `auto` mode can silently produce reduced capability (warning only), so packaging/tests should validate expected crypto support.

