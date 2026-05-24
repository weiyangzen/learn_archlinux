### `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/files/test.avi` (chunk `8aa406e4c290-00002-of-00002`)

- **Purpose (inferred from chunk + path):** Binary AVI test fixture tail data for `gst-rtsp-server` tests. This chunk looks like the end of media payload plus the AVI index region used for demuxing/seek behavior.
- **Important symbols / format markers observed:**
  - `idx1`: classic AVI legacy index chunk near file end.
  - Repeated `00db` entries: stream `00` video frame chunks (typically uncompressed frame-tag form in AVI).
  - Repeated `01wb` entries: stream `01` audio data chunks (`wb` = waveform audio bytes).
  - Many `01wb` index entries show size `0x00000004`, suggesting tiny/filler/minimal audio packets in this fixture.
- **Dependencies:** Parsed by AVI readers/demuxers (e.g., GStreamer AVI demux path) and then handed to codec/decoder elements depending on stream codec definitions from headers (not visible in this chunk).
- **Integration role:** Serves as deterministic on-disk media input for RTSP server tests, likely validating mux/demux timing, packetization, and seek/index correctness rather than content quality.
- **Risks / caveats:**
  - This is a partial binary view (second half only), so stream headers/codec metadata are unavailable here.
  - Test fragility risk if fixture is regenerated: index offsets/sizes (`idx1`) can change and break tests that implicitly depend on exact packet layout.
  - Binary fixtures are opaque in code review and prone to accidental corruption via tooling or transfer.
- **Study notes:**
  - For deeper verification, inspect full file structure with `ffprobe -show_streams -show_packets` or `gst-discoverer-1.0`.
  - If debugging seek failures, compare `idx1` offsets against actual `movi` chunk positions and check handling of tiny `01wb` packets.
