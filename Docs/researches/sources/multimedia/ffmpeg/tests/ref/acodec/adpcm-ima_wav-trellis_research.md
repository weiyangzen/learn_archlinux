# Research: sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_wav-trellis

Source group: `group-023643-eec55265577a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-adx`
- **Purpose/role:** Golden FATE reference for ADPCM ADX audio codec behavior.
- **Key data/config:** Input sample hash+size and expected WAV hash; quality baseline is lossy (`stddev 2549.93`, `PSNR 28.20`, `MAXDIFF 57514`, decoded bytes `1058400/1058432`).
- **Dependencies/risks/study:** Depends on `tests/data/fate/*adx` sample and FATE audio-compare logic; risk is accidental ref drift or changed psychoacoustic behavior in codec updates.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-argo`
- **Purpose/role:** Reference for Argo ADPCM path.
- **Key data/config:** Stores sample hash/size and expected WAV hash; lossy baseline (`stddev 1542.05`, `PSNR 32.57`, `MAXDIFF 59667`).
- **Dependencies/risks/study:** Coupled to Argo demux/decode chain; high `MAXDIFF` indicates tolerance to large local sample deltas despite stable aggregate stats.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_alp`
- **Purpose/role:** Reference for IMA ADPCM ALP variant.
- **Key data/config:** Input/output hashes and expected metrics (`PSNR 33.00`, bytes match `1058400/1058400`).
- **Dependencies/risks/study:** Uses `.alp` container path plus IMA decode; check for regressions in nibble predictor/index logic.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_apm`
- **Purpose/role:** Reference for IMA APM variant.
- **Key data/config:** Lossy baseline (`stddev 904.76`, `PSNR 37.20`, `MAXDIFF 34029`), exact byte count match.
- **Dependencies/risks/study:** Shared IMA code paths mean cross-variant changes can shift multiple refs.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_qt`
- **Purpose/role:** Reference for QuickTime IMA ADPCM.
- **Key data/config:** Same core quality profile as APM/SSI (`PSNR 37.20`) with container overhead (`1058400/1058560`).
- **Dependencies/risks/study:** Depends on AIFF demux + IMA decode; risk is container parsing changes affecting sample alignment.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_qt-trellis`
- **Purpose/role:** Trellis-encoded QT IMA reference.
- **Key data/config:** Better quality than non-trellis (`PSNR 39.22` vs `37.20`, lower `stddev`).
- **Dependencies/risks/study:** Sensitive to encoder trellis heuristics; expected output hash will change if optimization algorithm changes.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_ssi`
- **Purpose/role:** Reference for SSI/KVAG IMA variant.
- **Key data/config:** Same output hash/metrics as APM sample (`PSNR 37.20`).
- **Dependencies/risks/study:** Good cross-format consistency check for common IMA core.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_wav`
- **Purpose/role:** Reference for WAV-wrapped IMA ADPCM.
- **Key data/config:** Lossy baseline (`PSNR 37.21`), larger container bytes (`1058400/1061748`).
- **Dependencies/risks/study:** Validates RIFF/WAV path plus IMA codec; risks include block alignment/regression in WAV parser.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_wav-trellis`
- **Purpose/role:** Trellis counterpart for IMA WAV.
- **Key data/config:** Improved quality (`PSNR 39.30`, lower `stddev`) at same byte count as non-trellis.
- **Dependencies/risks/study:** Encoder-option regression sentinel for trellis mode.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ima_ws`
- **Purpose/role:** Reference for Westwood IMA ADPCM.
- **Key data/config:** Similar IMA-family quality baseline (`PSNR 37.20`).
- **Dependencies/risks/study:** Helps ensure variant-specific block handling still maps to common expected waveform behavior.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ms`
- **Purpose/role:** Reference for Microsoft ADPCM.
- **Key data/config:** Lossy profile (`PSNR 35.91`, `stddev 1050.01`).
- **Dependencies/risks/study:** Depends on MS ADPCM predictor adaptation logic; decoder math changes can move metrics noticeably.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-ms-trellis`
- **Purpose/role:** Trellis version of MS ADPCM reference.
- **Key data/config:** Quality uplift over non-trellis (`PSNR 37.28`).
- **Dependencies/risks/study:** Tracks encoder optimization stability for MS ADPCM.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-swf`
- **Purpose/role:** Reference for SWF ADPCM in FLV context.
- **Key data/config:** Lossy baseline (`PSNR 37.06`, `MAXDIFF 51119`, bytes `1058400/1064960`).
- **Dependencies/risks/study:** Combines FLV demux and SWF ADPCM decode; high max diff indicates occasional large point error is expected.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-swf-trellis`
- **Purpose/role:** Trellis variant for SWF ADPCM.
- **Key data/config:** Better average quality (`PSNR 39.05`) with same `MAXDIFF` as non-trellis.
- **Dependencies/risks/study:** Useful to detect if trellis only improves average noise but not worst-case spikes.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-swf-wav`
- **Purpose/role:** SWF ADPCM carried in WAV reference.
- **Key data/config:** Same output hash/metrics as `adpcm-swf`, different container.
- **Dependencies/risks/study:** Isolates container-path equivalence for identical codec payload behavior.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-yamaha`
- **Purpose/role:** Reference for Yamaha ADPCM.
- **Key data/config:** Lossy quality (`PSNR 34.44`, `MAXDIFF 39960`).
- **Dependencies/risks/study:** Sensitive to step-size adaptation constants; changes can affect both noise floor and transient errors.

### `sources/multimedia/ffmpeg/tests/ref/acodec/adpcm-yamaha-trellis`
- **Purpose/role:** Trellis counterpart for Yamaha ADPCM.
- **Key data/config:** Clear quality gain (`PSNR 36.99`, lower `stddev`/`MAXDIFF`).
- **Dependencies/risks/study:** Regression signal for Yamaha encoder trellis path.

### `sources/multimedia/ffmpeg/tests/ref/acodec/alac`
- **Purpose/role:** Lossless ALAC reference.
- **Key data/config:** Perfect reconstruction (`stddev 0`, `PSNR 999.99`, `MAXDIFF 0`) and canonical output hash.
- **Dependencies/risks/study:** Any metric drift is a hard failure signal, not perceptual tolerance.

### `sources/multimedia/ffmpeg/tests/ref/acodec/flac`
- **Purpose/role:** Lossless FLAC reference.
- **Key data/config:** Perfect decode-to-WAV match (same canonical output hash as ALAC/PCM lossless refs).
- **Dependencies/risks/study:** Guards FLAC decode integrity and bit-exactness.

### `sources/multimedia/ffmpeg/tests/ref/acodec/flac-exact-rice`
- **Purpose/role:** FLAC exact-rice configuration reference.
- **Key data/config:** Also bit-exact (`stddev 0`), separate input hash/size validates option-specific encode path.
- **Dependencies/risks/study:** Detects regressions in rice coding configuration handling.

### `sources/multimedia/ffmpeg/tests/ref/acodec/g723_1`
- **Purpose/role:** Reference for G.723.1 speech codec.
- **Key data/config:** Very lossy baseline (`PSNR 17.82`, `stddev 8423.47`, short decoded length `95992/96000`).
- **Dependencies/risks/study:** Low-rate speech codec tolerates heavy distortion; compare against this file, not PCM-like expectations.

### `sources/multimedia/ffmpeg/tests/ref/acodec/mp2`
- **Purpose/role:** Reference for MP2 audio codec.
- **Key data/config:** Lossy profile (`PSNR 23.49`, `stddev 4384.33`) with slight byte mismatch (`1058400/1057916`) from framing/padding behavior.
- **Dependencies/risks/study:** Sensitive to encoder psychoacoustic/model changes and bitrate mode.

### `sources/multimedia/ffmpeg/tests/ref/acodec/mp2fixed`
- **Purpose/role:** MP2 fixed-point/alternate path reference.
- **Key data/config:** Better metrics than `mp2` (`PSNR 25.07`), same decoded byte count relation.
- **Dependencies/risks/study:** Useful to catch divergence between fixed and default implementations.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-alaw`
- **Purpose/role:** A-law companded PCM reference.
- **Key data/config:** Near-lossless but quantized (`PSNR 56.19`, `MAXDIFF 515`).
- **Dependencies/risks/study:** Companding law tables/rounding are critical; tiny table changes will alter hash.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-f32be`
- **Purpose/role:** Float32 big-endian PCM reference.
- **Key data/config:** Bit-exact output after conversion (`stddev 0`).
- **Dependencies/risks/study:** Validates endianness + float decode conversion pipeline.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-f32le`
- **Purpose/role:** Float32 little-endian PCM reference.
- **Key data/config:** Bit-exact baseline (`stddev 0`).
- **Dependencies/risks/study:** Cross-check against BE path for endian handling symmetry.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-f64be`
- **Purpose/role:** Float64 big-endian PCM reference.
- **Key data/config:** Perfect output match.
- **Dependencies/risks/study:** Detects precision/rounding regressions in 64-bit float decode pipeline.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-f64le`
- **Purpose/role:** Float64 little-endian PCM reference.
- **Key data/config:** Bit-exact reconstruction.
- **Dependencies/risks/study:** Ensures LE variant parity with BE logic.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-mulaw`
- **Purpose/role:** μ-law companded PCM reference.
- **Key data/config:** Near-lossless quantized profile (`PSNR 56.04`, `MAXDIFF 644`).
- **Dependencies/risks/study:** Depends on μ-law expansion table correctness.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s16be`
- **Purpose/role:** Signed 16-bit BE PCM reference.
- **Key data/config:** Exact (`stddev 0`) canonical WAV output hash.
- **Dependencies/risks/study:** Primary guard for signed 16-bit endian conversion integrity.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s16be_planar`
- **Purpose/role:** Planar s16 BE PCM reference.
- **Key data/config:** Exact decode output; `.nut` container source.
- **Dependencies/risks/study:** Tests planar-to-interleaved handling plus endian conversion.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s16le`
- **Purpose/role:** Signed 16-bit LE PCM reference.
- **Key data/config:** Input and output hashes both canonical; exact baseline.
- **Dependencies/risks/study:** Often a “ground truth” path for many other comparisons.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s16le_planar`
- **Purpose/role:** Planar s16 LE PCM reference.
- **Key data/config:** Exact output with `.nut` input.
- **Dependencies/risks/study:** Detects channel-layout/planar packing bugs.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s24be`
- **Purpose/role:** Signed 24-bit BE PCM reference.
- **Key data/config:** Exact reconstruction (`stddev 0`).
- **Dependencies/risks/study:** Guards 24-bit packing/unpacking and sign extension behavior.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s24le`
- **Purpose/role:** Signed 24-bit LE PCM reference.
- **Key data/config:** Exact decode baseline.
- **Dependencies/risks/study:** Companion to BE path; catches byte-order regressions.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s24le_planar`
- **Purpose/role:** Planar s24 LE PCM reference.
- **Key data/config:** Exact output hash, `.nut` source.
- **Dependencies/risks/study:** Ensures planar 24-bit handling remains bit-accurate.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s32be`
- **Purpose/role:** Signed 32-bit BE PCM reference.
- **Key data/config:** Bit-exact output.
- **Dependencies/risks/study:** Detects sign/endianness issues in 32-bit decode path.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s32le`
- **Purpose/role:** Signed 32-bit LE PCM reference.
- **Key data/config:** Exact baseline (`stddev 0`).
- **Dependencies/risks/study:** Confirms canonical 32-bit LE conversion path.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s32le_planar`
- **Purpose/role:** Planar s32 LE PCM reference.
- **Key data/config:** Exact output with `.nut` input.
- **Dependencies/risks/study:** Validates planar frame assembly for 32-bit samples.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s8`
- **Purpose/role:** Signed 8-bit PCM reference.
- **Key data/config:** Quantized profile (`PSNR 52.93`, `MAXDIFF 255`), not perfect vs 16-bit WAV target.
- **Dependencies/risks/study:** Conversion to 16-bit output naturally introduces scale/offset behavior to monitor.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-s8_planar`
- **Purpose/role:** Planar signed 8-bit PCM reference.
- **Key data/config:** Same output hash/metrics as `pcm-s8`.
- **Dependencies/risks/study:** Tests planar equivalence relative to interleaved 8-bit path.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u16be`
- **Purpose/role:** Unsigned 16-bit BE PCM reference.
- **Key data/config:** Exact output baseline.
- **Dependencies/risks/study:** Guards unsigned-bias removal + endian conversion correctness.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u16le`
- **Purpose/role:** Unsigned 16-bit LE PCM reference.
- **Key data/config:** Bit-exact output.
- **Dependencies/risks/study:** Companion unsigned LE path validation.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u24be`
- **Purpose/role:** Unsigned 24-bit BE PCM reference.
- **Key data/config:** Exact output match.
- **Dependencies/risks/study:** Checks unsigned bias handling at 24-bit depth.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u24le`
- **Purpose/role:** Unsigned 24-bit LE PCM reference.
- **Key data/config:** Exact (`stddev 0`) expected output.
- **Dependencies/risks/study:** Useful for LE unsigned conversion regression detection.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u32be`
- **Purpose/role:** Unsigned 32-bit BE PCM reference.
- **Key data/config:** Perfect reconstruction.
- **Dependencies/risks/study:** Confirms unsigned 32-bit bias and BE byte-order implementation.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u32le`
- **Purpose/role:** Unsigned 32-bit LE PCM reference.
- **Key data/config:** Exact baseline output.
- **Dependencies/risks/study:** Completes unsigned 32-bit endian matrix coverage.

### `sources/multimedia/ffmpeg/tests/ref/acodec/pcm-u8`
- **Purpose/role:** Unsigned 8-bit PCM reference.
- **Key data/config:** Same quantized profile as signed 8-bit refs (`PSNR 52.93`, `MAXDIFF 255`).
- **Dependencies/risks/study:** Verifies unsigned offset transform before widening to WAV output.

### `sources/multimedia/ffmpeg/tests/ref/acodec/roqaudio`
- **Purpose/role:** Reference for RoQ audio codec.
- **Key data/config:** Lossy profile (`PSNR 23.30`, `stddev 4481.70`).
- **Dependencies/risks/study:** Depends on RoQ demux+decode path; helpful sentinel for legacy game-media support.

### `sources/multimedia/ffmpeg/tests/ref/acodec/s302m`
- **Purpose/role:** Reference for SMPTE 302M audio in MPEG-TS.
- **Key data/config:** Mid-quality baseline (`PSNR 36.45`, `MAXDIFF 18571`), exact decoded byte size.
- **Dependencies/risks/study:** Integration spans TS demux and s302m decoder; transport parsing errors can masquerade as codec regressions.

### `sources/multimedia/ffmpeg/tests/ref/acodec/tta`
- **Purpose/role:** Lossless TTA codec reference.
- **Key data/config:** Perfect output (`stddev 0`, canonical hash).
- **Dependencies/risks/study:** Hard bit-exact check for TTA decode path.

### `sources/multimedia/ffmpeg/tests/ref/acodec/wavpack`
- **Purpose/role:** Lossless WavPack reference.
- **Key data/config:** Exact decode output to canonical WAV hash.
- **Dependencies/risks/study:** Ensures WavPack decoder changes preserve bit-identical reconstruction.

### Cross-file study notes
- Trellis variants (`*-trellis`) consistently show lower `stddev` and higher PSNR, so these refs are key for encoder-quality regression tracking.
- Lossless families (ALAC/FLAC/TTA/WavPack and most PCM widths) are strict bit-exact sentinels (`stddev 0`).
- `bytes decoded/expected` differences often reflect container/framing details; treat them as stable reference behavior unless upstream test logic changes.

