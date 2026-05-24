# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecparsers/parse-h264-drop-frames.c

Source group: `group-024649-782f9c4af23e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecparsers/meson.build`

- **Purpose**: Builds three non-installed example executables used to exercise codec parser APIs (`parse-jpeg`, `parse-vp8`, `parse-h264-drop-frames`).
- **Important symbols/config**:
  - `executable(...)` entries for each sample.
  - `c_args : gst_plugins_bad_args + ['-DGST_USE_UNSTABLE_API']` explicitly opts into unstable GStreamer parser APIs.
  - `install: false` keeps them as test/examples, not shipped runtime tools.
- **Dependencies**:
  - `gstcodecparsers_dep` for parser libraries.
  - `gst_dep` for core GStreamer.
  - `configinc` include dir (project config headers).
- **Integration role**: Connects example source files to Meson build graph in `gst-plugins-bad` test/examples tree.
- **Risks**:
  - Build/runtime fragility across GStreamer versions due to unstable API define.
  - If `gstcodecparsers_dep` changes ABI/API, these samples may break first.
- **Study notes**:
  - This file is a quick inventory of parser demo coverage: JPEG marker parsing, VP8 IVF parsing, H.264 frame dropping via pad probes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecparsers/parse-h264-drop-frames.c`

- **Purpose**: Demonstrates H.264 NAL/slice parsing in a live GStreamer pipeline and conditionally drops B-frames (and optionally P-frames) using a src-pad probe on `h264parse`.
- **Important symbols/config**:
  - `ParserData` holds `GstH264NalParser *parser`, `nalu_len_size` (AVC length prefix bytes), `drop_p`.
  - `handle_nalu(...)` parses SPS/PPS/slice headers and sets `is_bframe` / `is_pframe`.
  - `parse_src_probe_bytestream(...)` uses `gst_h264_parser_identify_nalu`.
  - `parse_src_probe_avc(...)` handles both CAPS events (extract `codec_data`) and buffers via `gst_h264_parser_identify_nalu_avc`.
  - `parse_codec_data(...)` parses `GstH264DecoderConfigRecord`, SPS/PPS bootstrap for AVC stream-format.
  - CLI options: `--use-avc`, `--drop-p`, `--location`.
  - Pipeline string: `filesrc ! parsebin ! h264parse name=parse ! video/x-h264,stream-format=... ,alignment=au ! decodebin ! videoconvert ! autovideosink`.
- **Dependencies**:
  - GStreamer core (`gst/gst.h`) and H.264 codecparser (`gst/codecparsers/gsth264parser.h`).
  - GLib main loop, options, memory management.
- **Integration role**:
  - Sample validates parser behavior in both `byte-stream` and `avc` caps modes.
  - Shows practical parser state usage (SPS/PPS caching) before slice classification.
- **Risks**:
  - Uses parser API from unstable surface (`GST_USE_UNSTABLE_API` from build).
  - `gst_buffer_map` return values are not checked before use.
  - Frame-type decision is per-buffer aggregated from NALs; mixed/edge AU layouts could make drop behavior surprising.
  - Error messages are generic (`Got ERROR`) without detailed `GstMessage` parsing.
- **Study notes**:
  - Good reference for caps-event interception in pad probes.
  - `GST_H264_PARSER_NO_NAL_END` is treated as expected for terminal bytestream NAL detection.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecparsers/parse-jpeg.c`

- **Purpose**: Parses JPEG marker segments from one or more files and prints marker-level/frame/scan/table metadata; also accumulates APPn payload snippets.
- **Important symbols/config**:
  - `app_segments[16]` stores concatenated APP0..APP15 data.
  - `get_marker_name(...)` maps marker constants to readable names.
  - `parse_jpeg_segment(...)` dispatches marker-specific parsers:
    - SOF -> `gst_jpeg_segment_parse_frame_header`
    - DHT -> `gst_jpeg_segment_parse_huffman_table`
    - DQT -> `gst_jpeg_segment_parse_quantization_table`
    - SOS -> `gst_jpeg_segment_parse_scan_header`
  - `parse_jpeg(...)` iterates via `gst_jpeg_parse` and advances offsets.
  - CLI via `GOptionContext` with remaining args as filename array.
- **Dependencies**:
  - GStreamer core + `gstjpegparser` codecparser.
  - GLib file I/O (`g_file_get_contents`) and options.
- **Integration role**:
  - Standalone parser utility for inspecting JPEG structure in codecparser tests/examples.
  - Demonstrates how APP markers can be buffered for follow-up metadata extraction.
- **Risks**:
  - `g_error()` in `process_file` is fatal; one bad file can abort entire run.
  - Large APP data is buffered in memory per marker bucket.
  - Control flow in `SOS` case falls through intentionally to `COM`; easy to misread during maintenance.
- **Study notes**:
  - Useful reference for segment-walk logic and marker-type-specific parsing API calls.
  - `segment.size >= 0` check is redundant (`size` is unsigned), indicating legacy/defensive style.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/codecparsers/parse-vp8.c`

- **Purpose**: Reads IVF container with VP8 payloads, prints IVF file/frame headers, parses and dumps VP8 frame-header syntax and parser state blocks.
- **Important symbols/config**:
  - Container constants: `FOURCC_VP80`, `IVF_FILE_HDR_SIZE`, `IVF_FRAME_HDR_SIZE`.
  - `VP8_FRAME_HDR_SIZE` bit upper bound used to size local read buffer.
  - `IVFFileHdr` and `IVFFrameHdr` structs.
  - `parse_ivf_file_header(...)` and `parse_ivf_frame_header(...)` using `GstByteReader` LE reads.
  - `gst_vp8_parser_parse_frame_header(...)` populates `GstVp8FrameHdr`.
  - Extensive dump helpers: `print_frame_header`, `print_segmentation`, `print_mb_lf_adjustments`, `print_quant_indices`, `print_mv_probs`, `print_mode_probs`.
- **Dependencies**:
  - C stdio/errno/string.
  - GStreamer core, `gst/base/gstbytereader.h`, `gst/codecparsers/gstvp8parser.h`.
- **Integration role**:
  - Example-level bitstream introspection tool for VP8 parser correctness and debugging.
  - Couples IVF demux-like header reading with parser API invocation.
- **Risks**:
  - Uses `g_assert` for format checks (`DKIF`, version, fourcc); debug assertions are not robust error handling for malformed inputs.
  - File opened with `"r"` (text mode) instead of binary-safe mode; platform-sensitive.
  - Minimal recovery path: most parse/read issues abort entire processing.
- **Study notes**:
  - Clear example of reading only enough bytes for VP8 header parse, then `fseek` skipping frame payload.
  - Parser state (`parser.segmentation`, `parser.mb_lf_adjust`) is printed after each frame, showing stateful decode-side context.

