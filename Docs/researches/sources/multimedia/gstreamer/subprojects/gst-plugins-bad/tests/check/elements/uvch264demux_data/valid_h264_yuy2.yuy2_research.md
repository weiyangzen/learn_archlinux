# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/uvch264demux_data/valid_h264_yuy2.yuy2

Source group: `group-024637-5102fb3eba55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `valid_h264_jpg.h264`
- **Purpose:** Golden extracted H.264 payload for `test_valid_h264_jpg` (`VALID_H264_JPG_H264_FILENAME` in `uvch264demux.c`).
- **Important markers/config:** 5297 bytes, Annex-B stream (`00 00 00 01`), starts with SPS/PPS/IDR (`67`, `68`, `65`); 6 start codes total.
- **Dependencies:** Loaded via `g_file_get_contents`, compared with demuxed `h264` pad by `gst_buffer_memcmp`.
- **Integration role:** Byte-exact expected output of `uvch264mjpgdemux` H.264 extraction path.
- **Risks/study notes:** Any re-encode/repack (even same visual content) will fail tests due to strict byte compare.

### `valid_h264_jpg.jpg`
- **Purpose:** Golden extracted JPEG payload for `test_valid_h264_jpg` (`VALID_H264_JPG_JPG_FILENAME`).
- **Important markers/config:** 10690 bytes, JPEG SOI/SOS/EOI at offsets `0/688/10688`; no `APP4` auxiliary block.
- **Dependencies:** Compared against demux `jpeg` pad output.
- **Integration role:** Verifies passthrough/reconstruction of JPEG side of a mixed MJPG+H264 packet.
- **Risks/study notes:** Opaque binary fixture; metadata/header churn breaks tests even when image looks identical.

### `valid_h264_jpg.mjpg`
- **Purpose:** Input mixed MJPG frame for `test_valid_h264_jpg` (`VALID_H264_JPG_MJPG_FILENAME`).
- **Important markers/config:** 16017 bytes; SOI at `0`, `APP4` at `688`, `H264` tag at `696`, SOS at `6015`, EOI at `16015`.
- **Dependencies:** Pushed into demux sink pad as one buffer.
- **Integration role:** Must demux into two exact outputs: `.h264` on `h264` pad and `.jpg` on `jpeg` pad; no `yuy2`/`nv12` buffer expected.
- **Risks/study notes:** Structure is parser-sensitive (marker offsets/length fields); small binary edits can flip pass/fail behavior.

### `valid_h264_yuy2.h264`
- **Purpose:** Golden extracted H.264 payload for `test_valid_h264_yuy2` (`VALID_H264_YUY2_H264_FILENAME`).
- **Important markers/config:** 5607 bytes, Annex-B, SPS/PPS/IDR start, 6 start codes.
- **Dependencies:** Byte-compared with demux `h264` output.
- **Integration role:** Verifies H.264 auxiliary extraction in H264+YUY2 mode.
- **Risks/study notes:** Not interchangeable with `valid_h264_jpg.h264`; both are strict fixtures with different payload bytes.

### `valid_h264_yuy2.mjpg`
- **Purpose:** Input mixed MJPG container for `test_valid_h264_yuy2` (`VALID_H264_YUY2_MJPG_FILENAME`).
- **Important markers/config:** 34477 bytes; SOI at `0`, first `APP4` at `8` with `H264` at `16`; second `APP4` near `0x1600` with `YUY2` tag (offset `5653`); EOI at `34475`; no normal JPEG SOS marker detected.
- **Dependencies:** Consumed by demux parser for auxiliary payload extraction.
- **Integration role:** Expected to emit `h264` + `yuy2` buffers, and **not** emit `jpeg`/`nv12` buffers.
- **Risks/study notes:** `file` reports “JPEG image data”, but semantically this is a UVC auxiliary-carrier test vector; rely on parser markers, not extension/type heuristics.

### `valid_h264_yuy2.yuy2`
- **Purpose:** Golden raw YUY2 payload for `test_valid_h264_yuy2` (`VALID_H264_YUY2_YUY2_FILENAME`).
- **Important markers/config:** 28800 bytes, matching test caps `160x90` YUY2 (`160*90*2`).
- **Dependencies:** Compared against demux `yuy2` pad via `gst_buffer_memcmp`.
- **Integration role:** Confirms exact auxiliary raw-video extraction and size/caps consistency.
- **Risks/study notes:** Raw pixel blobs are hard to inspect manually; quick sanity is size math + byte-diff tools (`xxd`, `cmp`).

