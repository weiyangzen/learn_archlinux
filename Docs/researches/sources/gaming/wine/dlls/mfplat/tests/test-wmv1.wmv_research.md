# Research: sources/gaming/wine/dlls/mfplat/tests/test-wmv1.wmv

Source group: `group-019018-0758245d0777`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mfplat/tests/Makefile.in`
- **Purpose:** Build recipe for the `mfplat` Wine test DLL and its bundled test resources.
- **Important symbols/config:**  
  - `TESTDLL = mfplat.dll` (test target)  
  - `IMPORTS = ole32 mfplat user32 d3d9 dxva2 mfuuid propsys uuid strmiids` (link/runtime dependencies for test code)  
  - `SOURCES = mfplat.c resource.rc` (test logic + embedded media assets)
- **Integration role:** Connects MF test code with resource packaging so fixtures are available at runtime.
- **Risks:** Import list is broad; missing/changed DLL imports can break tests before media logic is exercised.
- **Study notes:** Cross-check `mfplat.c` for which imports are actually used and whether any can be narrowed.

---

### `sources/gaming/wine/dlls/mfplat/tests/resource.rc`
- **Purpose:** Embeds media fixtures as `RCDATA` into the test binary.
- **Important symbols/config:** Resource names map 1:1 to filenames (`test.mp4`, `test-h264.mp4`, `test-aac.mp4`, `test-wmv1.wmv`, `test-wma2.wmv`, `test-mp3.mp4`, `test-i420.avi`).
- **Dependencies:** Uses `windef.h`; relies on `@makedep` comments so build tracks binary fixture files.
- **Integration role:** Central manifest for codec/container coverage used by MF tests.
- **Risks:** Fixtures are opaque binaries; accidental replacement/corruption is hard to review in diffs.
- **Study notes:** Inline `gst-launch-1.0` comments document fixture provenance and intended codec per file.

---

### `sources/gaming/wine/dlls/mfplat/tests/test-aac.mp4`
- **Purpose:** Audio-only MP4 fixture for AAC decode/path testing.
- **Important symbols/config (from container bytes):** `ftyp mp42`, `moov`, `trak`, handler `soun`, sample entry `mp4a`, `esds`; metadata includes `audiotest wave`.
- **Dependencies:** Consumed by MF parsers/decoders via resource extraction in tests.
- **Integration role:** Validates AAC-in-MP4 handling (timing, stream type recognition, basic decode path).
- **Risks:** Backend codec differences (GStreamer/FFmpeg/platform codecs) may cause behavior variance.
- **Study notes:** Use `ffprobe -show_streams -show_format` for authoritative stream details when debugging failures.

---

### `sources/gaming/wine/dlls/mfplat/tests/test-h264.mp4`
- **Purpose:** Video MP4 fixture for H.264 decode/source-reader/media-type tests.
- **Important symbols/config:** `ftyp mp42`; video handler `vide`; sample entry `avc1` + `avcC`; embedded x264 encoder signature/options in bitstream.
- **Dependencies:** Requires H.264 parser/decoder availability in the active media backend.
- **Integration role:** Covers AVC elementary stream parsing in MP4 container plus frame/sample table handling.
- **Risks:** Encoded with specific x264 settings; strict assumptions about SPS/PPS/profile/level can make tests brittle across decoders.
- **Study notes:** Inspect SPS/PPS/profile via `ffprobe` or `mp4dump` if media-type negotiation mismatches appear.

---

### `sources/gaming/wine/dlls/mfplat/tests/test-i420.avi`
- **Purpose:** Raw AVI fixture for uncompressed planar YUV (`I420`) handling tests.
- **Important symbols/config:** RIFF/AVI structure (`RIFF`, `hdrl`, `movi`, `idx1`), stream type `vids`, codec `I420`, dimensions visible as `32x24`.
- **Dependencies:** AVI demux path and raw video media-type mapping.
- **Integration role:** Simple baseline for format conversion and raw-frame interpretation independent of heavy codecs.
- **Risks:** Raw pixel-format expectations (plane order/stride) are easy to mis-handle; platform differences can surface.
- **Study notes:** Good control sample when isolating “container vs codec” issues.

---

### `sources/gaming/wine/dlls/mfplat/tests/test-mp3.mp4`
- **Purpose:** MP4 fixture carrying MP3 audio (per resource provenance comment).
- **Important symbols/config:** `ftyp mp42`, audio track (`soun`), `mp4a` sample entry, `LAME3.100` text present in payload.
- **Dependencies:** Demux + MPEG audio decode support in MP4 context.
- **Integration role:** Exercises less-common MP3-in-MP4 path versus AAC baseline.
- **Risks:** MP3-in-MP4 support can be inconsistent across stacks; likely source of backend-specific failures.
- **Study notes:** Verify declared object type and codec id with `ffprobe`; don’t assume behavior matches AAC fixtures.

---

### `sources/gaming/wine/dlls/mfplat/tests/test-wma2.wmv`
- **Purpose:** ASF/WMV container fixture for WMA v2 audio path testing (per resource comment).
- **Important symbols/config:** ASF GUID-heavy header structure (`Seh`/ASF object blocks), large padding/data sections typical of ASF payload layout.
- **Dependencies:** ASF demux + WMA decode support.
- **Integration role:** Validates non-MP4 audio handling in Windows-media-style container.
- **Risks:** ASF parser edge cases and codec availability differ significantly between environments.
- **Study notes:** Use ASF-aware tools (`ffprobe`, `asfinfo`) to confirm stream subtype and packetization details.

---

### `sources/gaming/wine/dlls/mfplat/tests/test-wmv1.wmv`
- **Purpose:** ASF/WMV video fixture for WMV1 decoding path tests.
- **Important symbols/config:** Contains `WMV1` FourCC in stream format block; ASF header/object layout similar to other WMV fixtures.
- **Dependencies:** ASF demux + WMV1 decode support.
- **Integration role:** Provides legacy Windows video codec coverage outside H.264/MP4.
- **Risks:** Legacy codec support quality varies; timing/index interpretation in ASF can be implementation-sensitive.
- **Study notes:** Compare behavior against `test-h264.mp4` to separate container-specific vs codec-specific failures.

---

### `sources/gaming/wine/dlls/mfplat/tests/test.mp4`
- **Purpose:** Small baseline MP4 video fixture (likely MPEG-4 Part 2) for general MF path checks.
- **Important symbols/config:** `ftyp isom`; video handler `vide`; sample entry `mp4v`; `esds` present; encoder/tool strings include `Lavc...` and `Lavf...`; very small declared frame size (`4x4`) in sample description.
- **Dependencies:** MP4 demux + MPEG-4 Visual decode/mapping.
- **Integration role:** Lightweight control asset for basic container/track/sample-table logic.
- **Risks:** Tiny synthetic media can bypass real-world edge cases; may not expose timing/format issues seen in larger clips.
- **Study notes:** Useful as a “minimal reproducible” fixture before escalating to H.264/WMV cases.

