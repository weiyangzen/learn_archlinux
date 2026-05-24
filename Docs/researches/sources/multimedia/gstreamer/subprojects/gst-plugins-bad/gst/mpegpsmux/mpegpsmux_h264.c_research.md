# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux_h264.c

Source group: `group-024470-25b8473492d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/bits.h`
- **Purpose:** Tiny inline bit-writer used to serialize MPEG-PS headers bit-by-bit into byte buffers.
- **Important symbols:** `bits_buffer_t`, `bits_initwrite()`, `bits_align()`, `bits_write()`.
- **Dependencies:** GLib types/allocation (`gint`, `guint8`, `g_malloc0`).
- **Integration role:** Core low-level helper used by mux header builders (`psmux.c`) for pack/system/PSM fields.
- **Risks:** No bounds checks during `bits_write()`/`bits_align()`; caller must guarantee capacity. `bits_initwrite()` may allocate but no paired free contract here (caller-owned lifetime).
- **Study notes:** Writes MSB-first via `i_mask` (`0x80` down to `0x01`), then advances byte index.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/crc.h`
- **Purpose:** MPEG-style CRC32 lookup table and calculator for Program Stream Map CRC.
- **Important symbols:** `crc_tab[256]`, `calc_crc32(guint8 *data, guint datalen)`.
- **Dependencies:** GLib integer types.
- **Integration role:** Used by `psmux_ensure_program_stream_map()` to finalize PSM bytes.
- **Risks:** Header defines `static` table/function, so each includer gets its own copy (acceptable here but larger codebases may prefer `.c`).
- **Study notes:** Polynomial/table matches common MPEG-2 CRC behavior; initialized with `0xffffffff`, shift/xor per byte.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/meson.build`
- **Purpose:** Build wiring for `mpegpsmux` plugin shared library in `gst-plugins-bad`.
- **Important symbols/config:** `psmux_sources`, `psmux_headers`, option gate `get_option('mpegpsmux').disabled()`, output library `gstmpegpsmux`.
- **Dependencies:** `gstbase_dep`, project-wide `gst_plugins_bad_args`, `configinc`.
- **Integration role:** Registers source/header list for docs (`plugin_sources`) and compiles/install plugin to GStreamer plugins dir.
- **Risks:** None obvious; compile-time option can silently exclude plugin if disabled.
- **Study notes:** Plugin is separate shared object (`library('gstmpegpsmux', ...)`), not just linked into monolith.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux.c`
- **Purpose:** GStreamer element implementation (`mpegpsmux`) that collects input pads and emits MPEG Program Stream packets.
- **Important symbols/config:**
  - Type/registration: `G_DEFINE_TYPE`, `GST_PLUGIN_DEFINE`.
  - Property: `aggregate-gops` (buffer-list output per GOP).
  - Main flow: `mpegpsmux_collected()`, `mpegpsmux_create_streams()`, `mpegpsmux_choose_best_stream()`.
  - Codec prep hooks: `mpegpsmux_prepare_h264`, `mpegpsmux_prepare_aac`.
- **Dependencies:** GStreamer core/base (`GstElement`, `GstCollectPads`, events/caps/segments), internal mux core (`psmux.*`), codec adapters (`*_aac`, `*_h264`).
- **Integration role:** Bridge between GStreamer scheduling/caps/timestamps and internal `PsMux` packetization callback (`new_packet_cb`).
- **Risks:**
  - Assumes all sink pads added before first mux (`/* Assumption : all pads are already added */`); dynamic late pads likely problematic.
  - Timestamp ordering policy is simple oldest-TS selection; edge cases with missing/misaligned PTS/DTS can degrade A/V interleave.
  - Caps template appears narrower than stream creation branches (AC3/DTS code paths may be unreachable unless caps expanded elsewhere).
  - Error path on packet write returns previous flow status (`last_flow_ret`), may obscure root cause.
- **Study notes:** Src caps fixed to `video/mpeg, mpegversion=2, systemstream=true`; stream headers injected via `streamheader` caps field from `psmux_get_stream_headers()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux.h`
- **Purpose:** Public/internal element declarations and shared timing/constants for mux element.
- **Important symbols:** `MpegPsMux`, `MpegPsPadData`, `MpegPsPadDataPrepareFunction`, `GSTTIME_TO_MPEGTIME`.
- **Dependencies:** GStreamer (`gst.h`, `gstcollectpads.h`, `gstadapter.h`), internal `psmux.h`.
- **Integration role:** Contract between `mpegpsmux.c` and codec-specific prep modules; holds per-pad queued timing and stream metadata.
- **Risks:** Several constants/macros are duplicated conceptually with `psmuxcommon.h` clocks; potential maintenance drift.
- **Study notes:** Per-pad state tracks both current queued buffer and `last_ts`, used by stream selection policy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux_aac.c`
- **Purpose:** Converts AAC access units to ADTS-framed output when input is raw AAC with `codec_data`.
- **Important symbols:** `mpegpsmux_prepare_aac()`.
- **Dependencies:** GStreamer buffers/memory API, `MpegPsPadData.codec_data`.
- **Integration role:** Optional pre-mux transform called from `mpegpsmux_queue_buffer_for_stream()` before PES packing.
- **Risks:**
  - Assumes `codec_data` has at least 2 bytes; no explicit size/map validation.
  - ADTS fields derived from minimal AudioSpecificConfig parsing only; malformed codec_data can produce invalid headers.
- **Study notes:** Copies original buffer metadata/content, prepends 7-byte ADTS header via wrapped `GstMemory`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux_aac.h`
- **Purpose:** Declaration for AAC prepare helper.
- **Important symbols:** `mpegpsmux_prepare_aac(...)`.
- **Dependencies:** `mpegpsmux.h`.
- **Integration role:** Enables mux core to assign `prepare_func` at caps parsing.
- **Risks:** None standalone.
- **Study notes:** Thin interface-only header.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux_h264.c`
- **Purpose:** Converts H.264 from AVC length-prefixed form to Annex B byte-stream and prepends SPS/PPS.
- **Important symbols:** `mpegpsmux_prepare_h264()`.
- **Dependencies:** GStreamer `GstByteWriter`, buffer map APIs, `codec_data` (avcC-like blob).
- **Integration role:** Prepares ES payload format expected by PS mux/PES writer.
- **Risks:**
  - Parsing assumes well-formed `codec_data`; limited bounds checking during SPS/PPS traversal.
  - Prepends SPS/PPS for each buffer (explicit FIXME); can bloat stream and is not ideal for non-keyframes.
  - Unsupported NAL length sizes only warn and continue.
- **Study notes:** Preserves metadata using `gst_buffer_copy_into(...GST_BUFFER_COPY_METADATA...)`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/mpegpsmux_h264.h`
- **Purpose:** Declaration for H.264 prepare helper.
- **Important symbols:** `mpegpsmux_prepare_h264(...)`.
- **Dependencies:** `mpegpsmux.h`.
- **Integration role:** Selected as pad `prepare_func` when `video/x-h264` has `codec_data`.
- **Risks:** None standalone.
- **Study notes:** Thin interface-only header.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/psmux.c`
- **Purpose:** Core MPEG-PS packetizer state machine (pack header, system header, PSM, PES packet output).
- **Important symbols/config:**
  - Lifecycle: `psmux_new()`, `psmux_free()`, `psmux_set_write_func()`.
  - Stream ops: `psmux_create_stream()`, `psmux_write_stream_packet()`.
  - Header writers: `psmux_write_pack_header()`, `psmux_write_system_header()`, `psmux_write_program_stream_map()`.
  - Frequency knobs from `psmuxcommon.h`: pack/system/PSM periodicity.
- **Dependencies:** GLib lists/alloc, GStreamer buffer/map helpers, `bits.h`, `crc.h`, `psmuxstream.*`.
- **Integration role:** Non-GStreamer-specific mux engine called by `mpegpsmux.c`; output delegated via callback.
- **Risks:**
  - Cached `sys_header`/`psm` built once and reused; if stream set changes after creation, headers become stale.
  - Bitrate in pack header intentionally reflects previous interval (not current packet), documented FIXME.
  - Internal fixed-size buffers rely on upstream payload-size discipline.
- **Study notes:** Emits program end code via `psmux_write_end_code()` at EOS; computes mux rate from processed bytes and PTS delta.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/psmux.h`
- **Purpose:** Public interface and `PsMux` state struct for core mux engine.
- **Important symbols:** `struct PsMux`, `PsMuxWriteFunc`, API: `psmux_new/free/create_stream/write_stream_packet/write_end_code/get_stream_headers`.
- **Dependencies:** GLib, `psmuxcommon.h`, `psmuxstream.h`.
- **Integration role:** Shared contract used by element wrapper (`mpegpsmux.c`) and core implementation (`psmux.c`).
- **Risks:** Exposes large mutable struct in header; tight coupling across compilation units.
- **Study notes:** Includes counters/frequencies, output scratch buffers, cached header buffers, and stream-ID allocation state.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/psmuxcommon.h`
- **Purpose:** Shared constants/types/inline helpers for PS muxing and PES field writing.
- **Important symbols/config:**
  - Timing/frequency constants: `CLOCKBASE`, `PSMUX_PACK_HDR_INTERVAL`, `PSMUX_BITRATE_CALC_INTERVAL`.
  - Packet bounds: `PSMUX_PES_MAX_PAYLOAD`, `PSMUX_MAX_PACKET_LEN`.
  - Start codes and stream IDs (`PSMUX_PACK_HEADER`, `...PROGRAM_END`, etc.).
  - Helpers: `psmux_put16`, `psmux_put32`, `psmux_put_ts`.
- **Dependencies:** GLib + GStreamer types, `bits.h`.
- **Integration role:** Foundational include for both `psmux.c` and `psmuxstream.c`.
- **Risks:** Multiple clock/frequency macro sets across headers can confuse conversions if modified inconsistently.
- **Study notes:** `psmux_put_ts` encodes MPEG timestamp marker bits explicitly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/psmuxstream.c`
- **Purpose:** Per-elementary-stream PES assembly, buffering, timestamp selection, and descriptor generation.
- **Important symbols:**
  - Lifecycle/buffering: `psmux_stream_new/free/add_data/bytes_in_buffer/get_data`.
  - PES internals: `psmux_stream_pes_header_length`, `psmux_stream_write_pes_header`.
  - Timing: `psmux_stream_find_pts_dts_within`, `psmux_stream_get_pts`.
  - Descriptor emission: `psmux_stream_get_es_descrs`.
- **Dependencies:** GLib lists/memory, GStreamer buffer map/copy, `psmuxcommon.h`, `psmux.h`.
- **Integration role:** `psmux.c` asks each `PsMuxStream` for packetized PES chunks; stream metadata feeds system header/PSM.
- **Risks:**
  - Timestamp selection heuristic has known correctness caveat (inline FIXME when bound cuts through buffer).
  - Descriptor coverage incomplete (`FIXME` for AAC/MPEG4/DTS/LPCM); may reduce interoperability metadata quality.
  - Uses `g_list_append` queue for each buffer (potentially heavy under high packet rates).
- **Study notes:** Handles private/extended stream-id rules (e.g., AC3/DTS/LPCM/Dirac) and sets PES extension/data-alignment flags accordingly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegpsmux/psmuxstream.h`
- **Purpose:** Type definitions and API for per-stream packetizer layer.
- **Important symbols/config:**
  - `enum PsMuxStreamType` (MPEG + private + Dirac mapping).
  - `struct PsMuxStreamBuffer`, `struct PsMuxStream`.
  - Stream-ID ranges (`PSMUX_STREAM_ID_*_INIT/MAX`) and `PsMuxStreamIdInfo` init.
  - API declarations matching `psmuxstream.c`.
- **Dependencies:** GStreamer core, `psmuxcommon.h`.
- **Integration role:** Shared schema for stream creation/ID allocation between `psmux.c` and stream implementation.
- **Risks:** Header declares `psmux_stream_bytes_avail()` but implementation not shown in provided file (check for missing/unused symbol elsewhere).
- **Study notes:** Design keeps raw `GstBuffer` mapped in queue nodes until consumed, enabling incremental PES payload slicing.

