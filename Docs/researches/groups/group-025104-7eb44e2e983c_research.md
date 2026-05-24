### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h264/0.h264`

- **Purpose**
  - First H.264 fixture in the FLV multitrack test set; acts as the sequence bootstrap sample.
  - Contains codec setup NALs and keyframe data, so downstream mux/demux has SPS/PPS + IDR context.

- **Important symbols/configuration**
  - Consumed via `H264_FILE` (`flv_test/h264/%d.h264`) in `tests/check/elements/flvmux.c`.
  - Paired with `H264_CAPS` (`video/x-h264,stream-format=avc,...codec_data=...`) in the same file.
  - Binary structure is **AVC length-prefixed** (4-byte NAL lengths), not Annex-B start codes.
  - Parsed leading NALs: `AUD(9)`, `SPS(7)`, `PPS(8)`, `SEI(6)`, then `IDR slices(5,5,5)`.
  - SEI payload includes x264 encoder string (`x264 core 165 ...`), indicating fixture provenance.

- **Dependencies**
  - `multifilesrc` reading indexed files.
  - `eflvmux`/`flvdemux` round-trip tests (`test_multiple_*`, `test_default_track_*`).
  - Pad-probe validation (`memcmp`) in `demux_src_pad_probe_callback`, so payload bytes must round-trip exactly.

- **Integration role**
  - Provides the only SPS/PPS-bearing sample in this `0..4` set; later files are slice-only P/non-IDR frames.
  - Must stay compatible with `H264_CAPS` codec_data (SPS/PPS bytes match this sample’s parameter sets).

- **Risks**
  - Editing SPS/PPS/SEI/IDR bytes without updating caps can break negotiation or parser behavior.
  - Re-encoding with different settings/version may alter SEI and slice layout, reducing determinism across tests.

- **Study notes**
  - Size: `9750` bytes; NAL count: `7`.
  - Good anchor file for confirming AVC AU packaging assumptions in FLV mux tests.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h264/1.h264`

- **Purpose**
  - Continuation frame fixture after bootstrap sample; used in indexed sequence playback by `multifilesrc`.

- **Important symbols/configuration**
  - AVCC/length-prefixed NAL format.
  - NAL layout: `AUD(9)`, `non-IDR(1)`, `non-IDR(1)`, `non-IDR(1)`.
  - No SPS/PPS in this file.

- **Dependencies**
  - Same `H264_FILE` + `H264_CAPS` path/caps wiring in `flvmux.c`.
  - Relies on prior stream config (caps/earlier sample), not self-contained for decoder initialization.

- **Integration role**
  - Exercises mux/demux handling of ordinary non-keyframe AVC access units in multi-file sequence.

- **Risks**
  - If used standalone (without file `0.h264` context), decode init may fail due to missing SPS/PPS.
  - Byte changes can invalidate strict in/out buffer equality checks in test probes.

- **Study notes**
  - Size: `6120` bytes; NAL count: `4`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h264/2.h264`

- **Purpose**
  - Additional continuation sample for sequence progression in FLV mux/demux tests.

- **Important symbols/configuration**
  - AVCC length-prefixed structure.
  - NAL layout: `AUD(9)` + `non-IDR(1,1,1)`.
  - No parameter sets (SPS/PPS) present.

- **Dependencies**
  - Same as other H.264 fixtures: `multifilesrc` + `H264_CAPS` + `eflvmux/flvdemux`.

- **Integration role**
  - Provides another non-IDR AU case, helping cover repeated inter-frame handling across multiple files.

- **Risks**
  - Not independently decodable without external codec_data/prior config.
  - Changing slice partitioning/count may affect expected mux/demux byte-preservation behavior.

- **Study notes**
  - Size: `6454` bytes; NAL count: `4`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h264/3.h264`

- **Purpose**
  - Later sequence fixture for continued inter-frame test coverage.

- **Important symbols/configuration**
  - AVCC length-prefixed format.
  - NAL layout: `AUD(9)` + three `non-IDR(1)` slices (two very small + one large payload).
  - No SPS/PPS in-file.

- **Dependencies**
  - Same FLV test harness path and caps as above.

- **Integration role**
  - Adds variation in non-IDR AU payload sizes while preserving same stream-format contract.

- **Risks**
  - Highly context-dependent sample; unusable as a standalone initialization frame.
  - Binary edits can break deterministic probe `memcmp` assertions.

- **Study notes**
  - Size: `6663` bytes; NAL count: `4`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h264/4.h264`

- **Purpose**
  - Final indexed H.264 fixture in this test sequence.

- **Important symbols/configuration**
  - AVCC length-prefixed.
  - NAL layout: `AUD(9)` + `non-IDR(1,1,1)`.
  - No SPS/PPS.

- **Dependencies**
  - Consumed by `multifilesrc location=".../%d.h264"` with `H264_CAPS`.
  - Participates in `eflvmux -> flvdemux` round-trip checks with timestamped probe logic.

- **Integration role**
  - Extends sequence length so tests cover repeated AU packaging and demux output consistency over multiple files.

- **Risks**
  - Sequence-order sensitive fixture; removing/replacing it can alter end-of-stream behavior in multifile pipelines.
  - Not self-describing codec-wise; depends on external codec_data / earlier keyframe context.

- **Study notes**
  - Size: `6997` bytes; NAL count: `4`.
