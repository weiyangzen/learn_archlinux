# Research: sources/multimedia/ffmpeg/tests/ref/fate/sbc-44100-2-joint-stereo-four-subbands

Source group: `group-023669-afbab05b96a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `pcm_dvd-24-7.1-48000`
Purpose: golden demux/decode reference for DVD PCM 24-bit 7.1 at 48 kHz; Key config/symbols: `#tb 1/48000`, `codec_id=pcm_s24le`, fixed 83-sample packets plus tail packet, per-packet CRCs; Dependencies/integration: FATE demux+PCM path with `tests/data/fate/pcm_dvd-24-7.1-48000.vob`; Risks/study: timestamp step and packet-size pattern are strict, so parser/rounding changes can break checksum baselines.

### `pcm_s16be-stereo`
Purpose: checksum-only regression oracle for stereo `pcm_s16be`; Key symbols: single MD5-like digest; Dependencies/integration: used by FATE compare target for raw PCM decode path; Risks/study: no packet-level diagnostics, so failures need rerun with verbose frame CRC.

### `pcm_s16le-stereo`
Purpose: checksum baseline for stereo `pcm_s16le`; Key symbols: one digest string; Dependencies/integration: validates LE PCM sample interpretation; Risks/study: opaque failure localization because no per-frame metadata.

### `pcm_u8-mono`
Purpose: checksum baseline for mono unsigned 8-bit PCM; Key symbols: single digest; Dependencies/integration: validates unsigned PCM conversion path; Risks/study: only end-result check, little debugging context.

### `pcm_u8-stereo`
Purpose: checksum baseline for stereo unsigned 8-bit PCM; Key symbols: one digest; Dependencies/integration: stereo channel handling sanity for `pcm_u8`; Risks/study: digest-only reference hides which channel/sample region diverged.

### `pict`
Purpose: decoder reference for PICT image to rawvideo; Key config: `256x64`, `tb 1/25`, one frame CRC; Dependencies/integration: image decoder + raw frame checksum pipeline; Risks/study: single-frame coverage misses multi-frame/container edge cases.

### `pictor`
Purpose: PICTOR image decode regression target; Key config: `312x206`, one rawvideo frame fingerprint; Dependencies/integration: pictor decoder correctness in FATE; Risks/study: narrow coverage (single size/content).

### `pixelutils`
Purpose: functional self-test output for pixel SAD primitives; Key symbols: alignment classes `[UU/AU/AA]`, datasets `[random/max/min/small]`, block sizes `2..32`, `ref=` comparisons; Dependencies/integration: low-level DSP/pixelutils codegen (C and SIMD); Risks/study: deterministic vectors catch arithmetic regressions but not performance or all SIMD corner cases.

### `pixfmt_best`
Purpose: aggregate pass/fail summary for pixfmt selection tests; Key symbols: `135 tests passed, 0 failed`; Dependencies/integration: pixel format negotiation helpers; Risks/study: summary-only output, no per-case context here.

### `pixlet-rgb`
Purpose: Pixlet decoder regression sample; Key config: `13x9`, `sar 1/1`, one frame CRC; Dependencies/integration: pixlet bitstream decode -> rawvideo conversion; Risks/study: tiny frame may not stress large-block paths.

### `pmp-demux`
Purpose: PMP demux/audio packet timeline reference; Key config: MP3 stereo `44100`, `tb 1/44100`, long packet sequence with mostly constant durations and varying packet sizes/CRCs; Dependencies/integration: PMP demux timestamping and MP3 packet extraction; Risks/study: repeated CRC runs indicate repetitive audio regions, useful for spotting drift discontinuities.

### `png-frame-metadata`
Purpose: validates extraction of PNG frame tags; Key symbols: `TAG:gamma`, `TAG:Software`; Dependencies/integration: PNG metadata parser through frame-side tags output; Risks/study: checks presence/values but not full metadata taxonomy.

### `png-gray16`
Purpose: PNG gray16 decode baseline; Key config: `128x128`, one frame CRC; Dependencies/integration: PNG decoder + grayscale depth handling; Risks/study: single image cannot cover all filter/interlace variants.

### `png-gray8`
Purpose: PNG gray8 decode baseline; Key config: `128x128`, one frame CRC; Dependencies/integration: 8-bit grayscale path; Risks/study: narrow sample set.

### `png-icc`
Purpose: verifies PNG decode plus ICC side-data retention; Key symbols: source file checksum/size, frame fields, `[SIDE_DATA] ICC profile` with `name`/`size=3144`; Dependencies/integration: PNG chunk parsing -> AVFrame side data and color fields; Risks/study: strong metadata assertions can fail if color-tag mapping rules change.

### `png-icc-parse`
Purpose: parse-oriented ICC metadata regression (ffprobe-like frame dump); Key symbols: `color_transfer=iec61966-2-1`, `interlaced_frame=1`, ICC side data block; Dependencies/integration: PNG parser + color metadata interpretation; Risks/study: sensitive to metadata normalization behavior across parser revisions.

### `png-int-rgb24`
Purpose: interlaced/int-path RGB24 PNG decode baseline; Key config: `128x128`, `sar 2835/2835`, CRC; Dependencies/integration: PNG decode path with specific pixel/aspect interpretation; Risks/study: near-duplicate of other RGB24 tests, but different source metadata.

### `png-mdcv`
Purpose: validates PNG carriage of HDR mastering/content-light metadata; Key symbols: side-data entries for `Content light level` and `Mastering display` primaries/luminance; Dependencies/integration: PNG chunk-to-side-data mapping in demux/decode and ffprobe export; Risks/study: HDR metadata formatting precision (rational strings) can cause brittle diffs.

### `png-rgb24`
Purpose: baseline PNG RGB24 decode; Key config: `128x128`, `sar 72/72`, frame CRC; Dependencies/integration: core RGB PNG decoder; Risks/study: single asset.

### `png-rgb48`
Purpose: high-bit-depth RGB PNG decode baseline; Key config: `rgb48` expected output CRC; Dependencies/integration: 16-bit/channel unpacking and endianness; Risks/study: bit-depth conversion bugs show here but only for one pattern.

### `png-rgba`
Purpose: PNG RGBA decode baseline; Key config: `128x128` plus CRC; Dependencies/integration: alpha channel decode path; Risks/study: no premult/straight alpha semantics checks beyond checksum.

### `png-rgba64`
Purpose: 16-bit RGBA PNG decode baseline; Key config: `rgba64`-class output fingerprint; Dependencies/integration: high-depth alpha handling; Risks/study: limited input diversity.

### `png-side-data`
Purpose: validates generic PNG side-data export (ICC) without extra file hash header; Key symbols: frame dump with ICC side_data block; Dependencies/integration: decoder side-data plumbing; Risks/study: overlaps with `png-icc`, but good for parser/ffprobe formatting stability.

### `png-ya16`
Purpose: grayscale+alpha 16-bit PNG decode baseline; Key config: `128x128`, CRC; Dependencies/integration: YA16 unpack path; Risks/study: only one fixture.

### `png-ya8`
Purpose: grayscale+alpha 8-bit PNG decode baseline; Key config: `128x128`, CRC; Dependencies/integration: YA8 decode path; Risks/study: limited branch coverage.

### `pngparser`
Purpose: parser-level test for repeated PNG frames; Key symbols: 4 frames with sequential PTS and identical CRC; Dependencies/integration: image2/png parser frame splitting and timestamp assignment; Risks/study: constant-content frames may hide stateful decode artifacts.

### `prores-422`
Purpose: ProRes 422 profile decode checksum reference; Key config: `1920x1080`, `tb 100/2997`, repeated frame CRC; Dependencies/integration: prores decoder profile mapping and raw output; Risks/study: few frames, mostly sanity check.

### `prores-422_hq`
Purpose: ProRes 422 HQ decode baseline; Key symbols: profile-specific CRC distinct from plain 422; Dependencies/integration: HQ quant/decode branch; Risks/study: minimal temporal coverage.

### `prores-422_lt`
Purpose: ProRes 422 LT decode baseline; Key symbols: LT profile frame CRC; Dependencies/integration: profile-specific decode tuning; Risks/study: single asset.

### `prores-422_proxy`
Purpose: ProRes 422 Proxy decode baseline; Key symbols: proxy-profile CRC; Dependencies/integration: low-bitrate profile path; Risks/study: does not test mixed-profile streams.

### `prores-alpha`
Purpose: ProRes with alpha decode baseline; Key config: large packet/frame size (`16588800`) indicates alpha-preserving output; Dependencies/integration: alpha plane decode path; Risks/study: alpha correctness only inferred from checksum.

### `prores-alpha_skip`
Purpose: ProRes alpha stream decoded with alpha-skip behavior baseline; Key config: reduced frame size (`12441600`) vs full alpha test; Dependencies/integration: decoder option/path that discards alpha; Risks/study: easy to regress if pixel format negotiation changes.

### `prores-gray`
Purpose: container test with ProRes video + PCM audio; Key symbols: dual streams (`video rawvideo`, `audio pcm_s16le`), interleaved packet timeline; Dependencies/integration: demux interleaving, prores decode, audio decode; Risks/study: short sequence but useful for A/V sync sanity.

### `prores-metadata`
Purpose: digest baseline for ProRes metadata-oriented test; Key symbols: single hash value; Dependencies/integration: metadata extraction/serialization path; Risks/study: hash-only, no field-level visibility.

### `prores-probe`
Purpose: ffprobe-style ProRes stream/frames metadata reference; Key symbols: `codec_id=prores`, `pix_fmt=yuv422p10`, `interlaced_frame=1`, per-frame packet offsets/sizes; Dependencies/integration: demux+probe metadata correctness; Risks/study: sensitive to probe formatting and inferred defaults.

### `prores-transparency`
Purpose: ProRes transparency sample with audio; Key symbols: video frame size with alpha retained + audio packets; Dependencies/integration: alpha handling plus A/V demux/decode; Risks/study: audio CRCs are zero in sample, so audio corruption may be weakly detected.

### `prores-transparency_skip`
Purpose: same content as transparency test with alpha skip baseline; Key config: smaller video frame size when alpha removed; Dependencies/integration: option-driven pixel format output; Risks/study: ensures skip path parity for timing and audio.

### `psd-duo-tone-color`
Purpose: PSD duotone color-mode decode baseline; Key config: `128x128` rawvideo CRC; Dependencies/integration: PSD color mode conversion; Risks/study: exotic PSD modes can regress silently without broad fixture set.

### `psd-gray16`
Purpose: PSD 16-bit grayscale decode baseline; Key config: one frame CRC; Dependencies/integration: PSD bit-depth handling; Risks/study: single sample.

### `psd-gray8`
Purpose: PSD 8-bit grayscale baseline; Key config: one frame CRC; Dependencies/integration: standard grayscale path; Risks/study: no layer/composite stress.

### `psd-lena-127x127-rgb24`
Purpose: odd-dimension PSD RGB decode check; Key config: `127x127` size, CRC; Dependencies/integration: stride/cropping correctness with non-even dimensions; Risks/study: useful for off-by-one bugs.

### `psd-lena-256c`
Purpose: indexed/paletted PSD decode baseline (`256c`); Key config: smaller packet size consistent with indexed output path; Dependencies/integration: palette expansion logic; Risks/study: palette edge cases beyond this file not covered.

### `psd-lena-bitmap`
Purpose: bitmap-mode PSD decode baseline; Key config: tiny packet size (`2048`) and CRC; Dependencies/integration: 1-bit bitmap expansion; Risks/study: binary threshold interpretation can be brittle.

### `psd-lena-rgb-rle-127x127-16b`
Purpose: RLE-compressed 16-bit RGB PSD decode baseline; Key symbols: odd dimensions + larger decoded payload; Dependencies/integration: PSD RLE decompressor + 16-bit channels; Risks/study: run-length edge handling not exhaustive.

### `psd-lena-rgb-rle-127x127-8b`
Purpose: RLE-compressed 8-bit RGB PSD decode baseline; Key symbols: odd dimensions and CRC; Dependencies/integration: PSD RLE branch for 8-bit data; Risks/study: complements 16-bit case for bit-depth split coverage.

### `psd-lena-rgba-rle-128x128-8b`
Purpose: PSD RGBA + RLE decode baseline; Key config: packet size `65536`, CRC; Dependencies/integration: alpha plane + RLE decoding; Risks/study: layer mask/extra channels not explicitly validated.

### `psd-rgb24`
Purpose: plain PSD RGB24 decode baseline; Key config: `128x128` CRC; Dependencies/integration: default RGB path; Risks/study: checksum-only per sample.

### `psd-rgb48`
Purpose: PSD RGB48 high-depth decode baseline; Key config: CRC for 16-bit/channel output; Dependencies/integration: endian/packing correctness for deep color; Risks/study: limited samples.

### `psd-rgba`
Purpose: PSD RGBA decode baseline; Key config: CRC for alpha-bearing output; Dependencies/integration: alpha extraction in PSD reader; Risks/study: no compositing semantics checks.

### `psd-rgba64`
Purpose: PSD RGBA64 decode baseline; Key config: deep-color+alpha checksum; Dependencies/integration: high-depth alpha path; Risks/study: narrow fixture scope.

### `psd-rgbxx`
Purpose: PSD packed RGB variant compatibility baseline; Key symbols: CRC matches expected rgb24-like output; Dependencies/integration: pixel format alias/normalization path; Risks/study: naming ambiguity (`rgbxx`) merits source command lookup when debugging.

### `psd-ya16`
Purpose: PSD grayscale+alpha 16-bit baseline; Key config: CRC; Dependencies/integration: YA16 conversion path; Risks/study: few assets for YA family.

### `psd-ya8`
Purpose: PSD grayscale+alpha 8-bit baseline; Key config: CRC; Dependencies/integration: YA8 conversion path; Risks/study: no layered-alpha stress.

### `psx-str-demux`
Purpose: demux regression for PlayStation STR with MDEC video + XA ADPCM audio; Key symbols: dual-stream packet timeline, irregular video packet sizes, stable audio packet size `2304`; Dependencies/integration: STR demux, XA audio parser, MDEC decoder feed; Risks/study: interleaving complexity makes timestamp drift/regression likely.

### `ptx`
Purpose: PTX image/video decode baseline; Key config: `1024x128`, rawvideo CRC; Dependencies/integration: PTX decoder output verification; Risks/study: single-frame scope.

### `pva-demux`
Purpose: PVA demux reference with video+MP2 audio streams; Key config: audio packets at `2160` samples, video stream metadata only; Dependencies/integration: PVA demux timestamping and MP2 packet extraction; Risks/study: mostly audio packet checks, video decode not deeply validated here.

### `qcp-demux`
Purpose: QCP demux checksum regression; Key symbols: single `CRC=...`; Dependencies/integration: QCP container parser; Risks/study: opaque pass/fail without packet context.

### `qoa-152`
Purpose: QOA decode baseline (mono, 48k); Key config: decoded `pcm_s16le`, mostly `5120`-sample blocks and short tail; Dependencies/integration: QOA decoder frame sizing and timestamps; Risks/study: block-size/tail behavior is key regression point.

### `qoa-278`
Purpose: long QOA stereo decode reference (44.1k); Key symbols: many fixed `5120`-sample blocks with final short block, per-block CRCs; Dependencies/integration: sustained decode stability and timestamp continuity; Risks/study: repetitive CRC sequences can indicate repeating source content; still useful for drift checks.

### `qoa-303`
Purpose: QOA stereo decode baseline (48k) with short tail; Key config: repeated 5120-sample blocks then `2140` tail; Dependencies/integration: decoder end-of-stream handling; Risks/study: tail handling bugs likely to show here.

### `qpeg`
Purpose: QPEG video decode timeline reference; Key symbols: 100 frames with per-frame CRCs at `320x240`; Dependencies/integration: qpeg decoder frame output; Risks/study: no container complexity, mostly codec correctness.

### `qt-alaw-mono`
Purpose: QuickTime A-law mono decode checksum baseline; Key symbols: single digest; Dependencies/integration: QT demux + alaw decode; Risks/study: digest-only diagnostics.

### `qt-alaw-stereo`
Purpose: QuickTime A-law stereo checksum baseline; Key symbols: one hash; Dependencies/integration: channel mapping in QT+alaw path; Risks/study: no per-frame packet metadata.

### `qt-ima4-mono`
Purpose: QT IMA4 mono decode checksum reference; Key symbols: one digest; Dependencies/integration: IMA4 ADPCM decode; Risks/study: opaque on failure.

### `qt-ima4-stereo`
Purpose: QT IMA4 stereo checksum reference; Key symbols: one digest; Dependencies/integration: stereo ADPCM block decode; Risks/study: channel-specific issues not localized.

### `qt-mac3-mono`
Purpose: QT MACE3 mono decode checksum baseline; Key symbols: single digest; Dependencies/integration: legacy MACE decoder; Risks/study: old codec path likely under-tested beyond this hash.

### `qt-mac3-stereo`
Purpose: QT MACE3 stereo checksum baseline; Key symbols: single digest; Dependencies/integration: stereo MACE decode; Risks/study: minimal introspection.

### `qt-mac6-mono`
Purpose: QT MACE6 mono checksum reference; Key symbols: digest; Dependencies/integration: MACE6 decode path; Risks/study: limited corpus.

### `qt-mac6-stereo`
Purpose: QT MACE6 stereo checksum reference; Key symbols: digest; Dependencies/integration: channel handling for MACE6; Risks/study: hash-only failure signal.

### `qt-ulaw-mono`
Purpose: QT u-law mono checksum baseline; Key symbols: digest; Dependencies/integration: ulaw decode via QT demux; Risks/study: no packet-level trace.

### `qt-ulaw-stereo`
Purpose: QT u-law stereo checksum baseline; Key symbols: digest; Dependencies/integration: stereo ulaw mapping; Risks/study: opaque diff behavior.

### `qtrle-16bit`
Purpose: QuickTime RLE 16-bit decode regression set; Key symbols: many frames `160x120`, per-frame CRCs; Dependencies/integration: qtrle decoder for 16-bit mode; Risks/study: long sequence good for stateful RLE bugs.

### `qtrle-1bit`
Purpose: qtrle 1-bit decode reference; Key config: `320x240`, many frame CRCs; Dependencies/integration: palette/bitplane decode branch; Risks/study: packed-bit unpacking is common failure area.

### `qtrle-24bit`
Purpose: qtrle 24-bit decode baseline; Key symbols: `160x120` per-frame CRC timeline; Dependencies/integration: truecolor qtrle path; Risks/study: tests color decode without alpha.

### `qtrle-2bit`
Purpose: qtrle 2-bit decode baseline; Key symbols: 320x240 multi-frame CRCs; Dependencies/integration: low-bit-depth palette decode; Risks/study: nibble/bit shifts are fragile.

### `qtrle-32bit`
Purpose: qtrle 32-bit decode baseline; Key config: `720x480`, `tb 100/2997`, frame CRCs; Dependencies/integration: RGBA-like 32-bit qtrle path; Risks/study: larger frame sizes stress stride and RLE state.

### `qtrle-4bit`
Purpose: qtrle 4-bit decode baseline; Key symbols: dense per-frame CRC list; Dependencies/integration: 4-bit palette decode; Risks/study: nibble packing bugs detectable here.

### `qtrle-8bit`
Purpose: qtrle 8-bit decode long-sequence reference; Key symbols: many repeated CRC runs indicating repeated frames; Dependencies/integration: frame repeat/delta decode behavior; Risks/study: repeated outputs can hide subtle corruption unless timing checked.

### `quickdraw`
Purpose: QuickDraw codec decode timeline reference; Key symbols: repeated CRC blocks and a `duration=2` frame event; Dependencies/integration: quickdraw decoder + timestamp/duration handling; Risks/study: non-unit durations are key for timing regression detection.

### `r210`
Purpose: `r210` raw 10-bit RGB decode/demux baseline; Key config: `640x480`, `tb 1001/30000`, three frame CRCs; Dependencies/integration: packed 10-bit pixel unpack path; Risks/study: endian/bit packing regressions likely.

### `ra-144`
Purpose: RealAudio 14.4 decode checksum baseline; Key symbols: single digest; Dependencies/integration: RA decoder path; Risks/study: no timing/packet detail.

### `ra3-144`
Purpose: RA3 14.4 decoded PCM frame CRC reference; Key config: `8000 Hz mono`, fixed `160`-sample frames; Dependencies/integration: RA3 demux+decode framing; Risks/study: good for frame cadence, but only one sample.

### `ralf`
Purpose: RALF codec checksum regression; Key symbols: single digest; Dependencies/integration: RealAudio lossless path; Risks/study: opaque pass/fail.

### `random_seed`
Purpose: deterministic RNG sanity check for test framework; Key symbols: repeated `seeds OK`; Dependencies/integration: ensures reproducible randomized tests; Risks/study: minimal signal, only seed-init validation.

### `rawvideo-rgb-demux`
Purpose: rawvideo demux baseline for RGB stream; Key config: `160x500`, two frame CRCs; Dependencies/integration: rawvideo demux packet splitting by geometry/pixfmt; Risks/study: sensitive to width/stride parameter changes.

### `rawvideo-yuv-demux`
Purpose: rawvideo demux baseline for YUV stream; Key config: `250x500`, three frames; Dependencies/integration: rawvideo demux with planar byte-size math; Risks/study: wrong format assumptions cause packet boundary drift.

### `rc4`
Purpose: crypto self-test result for RC4 utility; Key symbols: `Test encryption/decryption success.`; Dependencies/integration: libavutil crypto primitives; Risks/study: functional yes/no only, no vectors shown.

### `redcode-demux`
Purpose: REDCODE demux reference with JPEG2000 video + PCM audio; Key symbols: high-res `2048x1152`, `tb 1/240000`, packet flag `F=0x3` on third video packet; Dependencies/integration: RED container parser and stream interleave; Risks/study: sparse sample but checks unusual timebase and mixed streams.

### `redspark-demux`
Purpose: Redspark demux checksum oracle; Key symbols: single CRC; Dependencies/integration: redspark container/parser; Risks/study: lacks packet-level diagnostics.

### `rgb24-mkv`
Purpose: Matroska encapsulated raw RGB decode/demux baseline; Key symbols: source checksum+size and one frame CRC; Dependencies/integration: mkv demux + rawvideo decode; Risks/study: one-frame sample.

### `rgbapng-4816`
Purpose: RGBA PNG decode baseline for larger square sample; Key config: `330x330`, CRC; Dependencies/integration: PNG RGBA handling with non-power-of-two dimension; Risks/study: single-frame scope.

### `ripemd`
Purpose: RIPEMD hash implementation test vectors (`128/160/256/320`); Key symbols: uppercase/lowercase/grouped expected digests; Dependencies/integration: libavutil hash functions and formatting helpers; Risks/study: robust vector coverage, mostly deterministic API correctness.

### `rl2`
Purpose: RL2 codec decode timeline reference; Key config: `320x200`, many frame CRCs at unusual `tb 1171/11025`; Dependencies/integration: RL2 decoder + timestamp scaling; Risks/study: nonstandard timebase is useful for rounding regressions.

### `rtmpdh`
Purpose: RTMP Diffie-Hellman helper self-test; Key symbols: public/shared key generation success messages; Dependencies/integration: RTMP handshake crypto routines; Risks/study: no explicit vector values, only functional status.

### `rv20-1239`
Purpose: RealVideo 2.0 decode regression sample; Key config: `160x120`, long frame CRC sequence; Dependencies/integration: RV20 decoder robustness over many frames; Risks/study: compressed-content artifacts only visible via checksum drift.

### `rv30`
Purpose: RealVideo 3 decode timeline baseline; Key config: `352x240`, `tb 32768/982057`, extensive CRC sequence; Dependencies/integration: RV30 parser/decoder and timestamp mapping; Risks/study: odd timebase and many frames make it good for drift detection.

### `rv40`
Purpose: RealVideo 4 decode baseline with long sequence; Key symbols: prolonged repeated early CRC then changing scene CRCs, `576x320`; Dependencies/integration: RV40 decoder and frame output consistency; Risks/study: repeated initial frames can mask subtle decoder state issues.

### `rv60-512x512`
Purpose: RV60 decoder baseline at large square resolution; Key config: 4 frames, `512x512`; Dependencies/integration: RV60 decode core at higher pixel count; Risks/study: short sequence.

### `rv60-72x72`
Purpose: RV60 decoder baseline at tiny resolution with many frames; Key symbols: `72x72`, non-contiguous PTS jump near end; Dependencies/integration: small-block decode and timestamp behavior; Risks/study: good for edge dimensions and potential frame-drop handling.

### `s337m-demux`
Purpose: SMPTE 337M demux test carrying Dolby E; Key config: `codec_id=dolby_e`, `sample_rate=44800`, fixed `3600`-sample packets; Dependencies/integration: AES3 payload parser/demux timing; Risks/study: strict packet cadence, sensitive to parser alignment bugs.

### `samplefmt`
Purpose: comprehensive libavutil sample-format API behavioral test; Key symbols: round-trip names, bytes/sample, planar flags, packed/planar conversion, alloc/copy/silence, OOM paths; Dependencies/integration: core audio buffer/samplefmt helpers; Risks/study: textual golden output may break on harmless wording changes, but functional surface coverage is strong.

### `sanm`
Purpose: SANM video decoder regression with many zero-CRC frames then nonzero frames; Key symbols: first 10 frames `0x00000000` then varying checksums; Dependencies/integration: decoder handling of blank/skip frames; Risks/study: all-zero output periods are useful for detecting frame initialization regressions.

### `sbc-16000-1`
Purpose: SBC decoder quality regression against WAV reference; Key symbols: input/output file hashes, `stddev`, `PSNR`, `MAXDIFF`, byte counts; Dependencies/integration: SBC decode + objective comparison harness; Risks/study: metric thresholds define tolerance, so algorithmic changes may require controlled baseline updates.

### `sbc-44100-1`
Purpose: SBC quality baseline at 44.1k mono; Key symbols: lower PSNR than 16k case, larger max diff; Dependencies/integration: SBC decode quality checks across mode/bitrate; Risks/study: expected lossy variance; avoid overfitting to one sample.

### `sbc-44100-2-joint-stereo`
Purpose: SBC joint-stereo quality baseline; Key symbols: much lower PSNR (`20.79`) and very high `MAXDIFF`, expected for this encoded sample; Dependencies/integration: joint-stereo reconstruction path; Risks/study: wide tolerated distortion means regressions may hide unless thresholds are mode-aware.

### `sbc-44100-2-joint-stereo-four-subbands`
Purpose: SBC joint-stereo 4-subbands quality baseline; Key symbols: high PSNR (`58.63`) compared to prior joint-stereo sample; Dependencies/integration: subband configuration handling; Risks/study: validates config-dependent quality behavior.

### `sbc-44100-2-stereo`
Purpose: SBC stereo quality baseline (non-joint); Key symbols: mid PSNR (`25.41`); Dependencies/integration: stereo reconstruction path; Risks/study: comparative study with joint-stereo helps detect channel coupling bugs.

### `sbc-44100-2-stereo-low-delay`
Purpose: SBC low-delay stereo quality baseline; Key symbols: similar size but slightly different metrics vs normal stereo; Dependencies/integration: low-delay mode decode path; Risks/study: ensure mode flags routed correctly.

### `sbc-48000-1`
Purpose: SBC mono 48k quality baseline; Key symbols: high PSNR (`62.56`) and low stddev; Dependencies/integration: high-rate decode fidelity; Risks/study: good guardrail for precision regressions.

### `screenpresso-16bit`
Purpose: Screenpresso codec decode baseline (16-bit); Key config: `320x240` multi-frame CRCs; Dependencies/integration: screenpresso decoder variant; Risks/study: short sample.

### `screenpresso-24bit`
Purpose: Screenpresso 24-bit decode baseline; Key symbols: sparse PTS (`0,1,4,8`) indicating frame timing gaps; Dependencies/integration: decoder plus timestamp handling; Risks/study: non-consecutive timestamps are important for mux/decode sync checks.

### `screenpresso-32bit`
Purpose: Screenpresso 32-bit decode baseline; Key config: `320x240`, 4 frames; Dependencies/integration: 32-bit pixel decode path; Risks/study: minimal sequence length.

### `segafilm-adx-remux`
Purpose: Sega FILM remux/demux reference with Cinepak video + ADX audio; Key symbols: dual streams, numerous short ADX packets, flagged video frames (`F=0x0`), file checksum/size header; Dependencies/integration: FILM container parsing/remux timestamp integrity; Risks/study: heavy interleave makes packet ordering regressions likely.

### `segafilm-cinepak-mux`
Purpose: Sega FILM mux baseline for Cinepak video-only stream; Key symbols: many small video packets with frame flags and changing CRCs; Dependencies/integration: FILM muxer packetization and timestamps; Risks/study: packet-size pattern is strict and can break on muxer policy tweaks.

### `segafilm-rawvideo-mux`
Purpose: Sega FILM mux baseline for rawvideo + PCM stream; Key config: `400x187` rawvideo plus `pcm_s16be_planar` mono `8000 Hz`; Dependencies/integration: FILM mux interleave with large video packets and periodic audio chunks; Risks/study: unusual raw PCM planar-in-container combo is a good edge case.

### `segafilm-s8-remux`
Purpose: Sega FILM remux reference with Cinepak + `pcm_s8_planar` stereo; Key symbols: alternating 2-tick video frames, large audio blocks, many filler-like tiny video packets later; Dependencies/integration: remux preservation of cadence and packet metadata; Risks/study: mixed regular/irregular packet sections stress remux robustness.

### `segment-adts-to-mkv-header-000`
Purpose: segmented ADTS->MKV header continuity test (part 0); Key symbols: AAC extradata (`2 bytes`), mono 16k, short packet sequence; Dependencies/integration: segmenter preserving codec extradata and timestamps; Risks/study: first segment includes tiny priming packet (`size=4`), a common edge case.

### `segment-adts-to-mkv-header-001`
Purpose: continuation segment header/packet baseline (part 1); Key symbols: same extradata and stream params, next packet run; Dependencies/integration: validates consistent codec config across split outputs; Risks/study: mismatch between parts indicates segment-boundary header bugs.

### `segment-adts-to-mkv-header-002`
Purpose: final short segment baseline (part 2); Key symbols: same AAC extradata with only 3 packets; Dependencies/integration: end-segment handling and tail preservation; Risks/study: short final segment can expose flush/truncation bugs.

### `segment-adts-to-mkv-header-all`
Purpose: combined reference of all segmented ADTS->MKV packets; Key symbols: continuous timeline from `000+001+002`, stable extradata; Dependencies/integration: cross-check against concatenated segment outputs; Risks/study: good oracle for off-by-one packet loss at segment joins.

### `segment-mp4-to-ts`
Purpose: MP4->MPEG-TS segmentation/remux timeline reference for H.264; Key symbols: H.264 extradata, 90k timebase, negative DTS start, many packet flags (`S=1`, `F` bits), MPEGTS stream-id metadata; Dependencies/integration: remuxer timestamp reordering, keyframe marking, TS PES metadata; Risks/study: highly sensitive to DTS/PTS policy and bitexact muxing details.

### `sgi-gray16`
Purpose: SGI image decode baseline gray16; Key config: `512x256`, one frame CRC; Dependencies/integration: SGI decoder high-depth grayscale; Risks/study: single fixture.

### `sgi-gray16-rle`
Purpose: SGI gray16 RLE decode baseline; Key symbols: different CRC than non-RLE; Dependencies/integration: SGI RLE decompression correctness; Risks/study: compares compressed vs uncompressed decode parity semantics.

### `sgi-gray8`
Purpose: SGI gray8 decode baseline; Key config: `512x256`, CRC; Dependencies/integration: SGI 8-bit grayscale path; Risks/study: narrow coverage.

### `sgi-gray8-rle`
Purpose: SGI gray8 RLE decode baseline; Key symbols: CRC matches non-RLE sample here; Dependencies/integration: RLE branch parity check; Risks/study: identical CRC indicates expected equivalence, useful for regression spotting.

### `sgi-rgb24`
Purpose: SGI RGB24 decode baseline; Key config: `512x256` rawvideo CRC; Dependencies/integration: SGI RGB decode path; Risks/study: one sample.

### `sgi-rgb24-rle`
Purpose: SGI RGB24 RLE decode baseline; Key symbols: separate CRC from raw sample; Dependencies/integration: RLE decode for color images; Risks/study: compressed path-specific failures detectable.

### `sgi-rgb48`
Purpose: SGI RGB48 decode baseline; Key config: deep-color packet size `786432`; Dependencies/integration: 16-bit/channel decode logic; Risks/study: endianness-sensitive.

### `sgi-rgb48-rle`
Purpose: SGI RGB48 RLE decode baseline; Key symbols: distinct CRC versus non-RLE; Dependencies/integration: high-depth + RLE combination path; Risks/study: complex branch with limited fixtures.

### `sgi-rgba`
Purpose: SGI RGBA decode baseline; Key config: `524288` payload size and CRC; Dependencies/integration: alpha channel decode; Risks/study: no premultiplication semantics tested.

### `sgi-rgba-rle`
Purpose: SGI RGBA RLE decode baseline; Key symbols: same CRC as non-RLE sample; Dependencies/integration: confirms compression transparency for this asset; Risks/study: same-output expectation is strong parity guard.

### `sgi-rgba64`
Purpose: SGI RGBA64 decode baseline; Key config: very large payload `1048576`, CRC; Dependencies/integration: high-depth alpha decode; Risks/study: limited breadth.

### `sgi-rgba64-rle`
Purpose: SGI RGBA64 RLE decode baseline; Key symbols: distinct CRC from uncompressed variant; Dependencies/integration: deepest SGI decode branch; Risks/study: high risk area for bit-depth/RLE bugs.

### `sha`
Purpose: SHA family vector tests (`SHA-1/224/256`); Key symbols: canonical test digests in multiple print formats; Dependencies/integration: libavutil SHA implementation and formatting; Risks/study: very strong deterministic correctness checks.

### `sha512`
Purpose: SHA-2 wide-family vectors (`SHA-512/224`, `/256`, `384`, `512`); Key symbols: known-answer digests shown uppercase/lowercase/grouped; Dependencies/integration: libavutil SHA512-family implementations; Risks/study: excellent cryptographic regression coverage, mostly format-stable outputs.

