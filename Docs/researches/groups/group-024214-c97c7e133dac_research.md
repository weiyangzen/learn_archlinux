## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/tests/files/586957.ape`

- **Purpose**: Monkey’s Audio (`.ape`) regression fixture for `avdemux_ape` tag-forwarding behavior.
- **Important symbols/configuration**:
  - Referenced by `run_check_for_file("586957.ape", check_for_apedemux_tags)` in [avdemux_ape.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdemux_ape.c:189).
  - Test asserts `GST_TAG_ARTIST == "Marvin Gaye"` and presence of `GST_TAG_CONTAINER_FORMAT` in [avdemux_ape.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdemux_ape.c:159).
  - Binary contains `APETAGEX` metadata blocks (artist/album/title/track visible in payload).
- **Dependencies**:
  - Runtime: `filesrc ! decodebin ! fakesink` test pipeline and `apedemux`/`decodebin` features must exist.
  - Uses downstream tag event probing to capture the first emitted tag list.
- **Integration role**:
  - Validates that gst-libav demux path preserves tags produced by APE demuxing, preventing metadata-loss regressions.
  - Included in gst-libav check targets via [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/meson.build:5).
- **Risks**:
  - Brittle to metadata normalization differences (exact artist string match).
  - Binary fixture provenance/licensing and long-term retention risk (real commercial track metadata present).
  - Silent coverage gap if required plugin features are missing (test skips).
- **Study notes**:
  - `file` identifies: Monkey’s Audio v3970, stereo, 44.1 kHz.
  - `xxd` shows `MAC` header plus embedded `RIFF/WAVE` descriptor and trailing APE tags, useful for parser-structure debugging.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/tests/files/591809.wav`

- **Purpose**: Low-sample-rate WAV/IMA-ADPCM decode fixture for `avdec_adpcm` stability.
- **Important symbols/configuration**:
  - Referenced by `run_check_for_file("591809.wav")` in [avdec_adpcm.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdec_adpcm.c:151).
  - Test runs both pull and push modes (`identity` vs `queue`) and expects EOS without error in [avdec_adpcm.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdec_adpcm.c:119).
  - Suite currently marks this test as broken (`tcase_skip_broken_test`) in [avdec_adpcm.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/elements/avdec_adpcm.c:163).
- **Dependencies**:
  - Runtime: `wavparse` and `decodebin` features required.
  - Pipeline: `filesrc ! (identity|queue) ! decodebin ! fakesink`.
- **Integration role**:
  - Exercises ADPCM decoding edge conditions (WAV format tag `0x0011`, mono `6000 Hz`) that can fail in parser/decoder boundary logic.
  - Included as a check target via [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/meson.build:4), but effectively disabled due skip-broken.
- **Risks**:
  - Because it is skip-broken, regressions can persist unnoticed in CI.
  - Fixture-specific behavior (very low sample rate) may not represent broader ADPCM coverage.
  - Plugin availability checks can hide failures by skipping.
- **Study notes**:
  - `file` identifies: RIFF WAVE, IMA ADPCM, mono 6000 Hz.
  - Header bytes show `fmt` extended chunk and `fact` chunk, making it a good artifact for demux+decoder interoperability debugging.
