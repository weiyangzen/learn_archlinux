# Research: sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-he2-adts

Source group: `group-023645-94340464b7bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/atrac-matroska-remux`
- Purpose: golden FATE ref for ATRAC1-in-Matroska remux; key symbols are file MD5/size, `#tb 1/1000`, `codec_id=atrac1`, packet PTS/duration/checksums; depends on Matroska mux/demux + ATRAC parser path; integration role is regression lock for timestamp continuity and packet payload stability; risk is checksum brittleness with muxer timestamp policy tweaks; study note: first long run of identical packet hashes then varying tail is useful for spotting drift points.

### `sources/multimedia/ffmpeg/tests/ref/fate/audio_fifo`
- Purpose: validates `audio_fifo` read/write/peek/peek_at semantics across sample widths/layouts; important symbols are per-test written/read counts and hex sample ordering; depends on libavutil audio FIFO internals; integration role is correctness guard for buffered audio filters/encoders; risk is subtle channel-planar/interleaved indexing regressions; study note: Tests 1/3/5 are single-stream style, 2/4/6 expose multi-lane ordering.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-mono-he-adts`
- Purpose: audiomatch quality/latency baseline for AFConvert HE-AAC mono ADTS @16k; key metrics `presig/postsig/c/lenerr`; depends on decode+analysis harness; integration role is acceptance threshold anchor; risk: encoder delay differences can shift `presig/lenerr`; study: `c=0.9835` indicates lossy-but-expected match.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-mono-he-m4a`
- Purpose: same profile as above but M4A container; key metrics show reduced pre-roll vs ADTS; depends on MP4 demux path; integration: container-induced delay regression check; risk: priming metadata handling changes; study: same correlation (`0.9835`) with smaller `lenerr`.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-mono-lc-adts`
- Purpose: AFConvert LC-AAC mono ADTS @16k quality baseline; key metric `c=0.9842`; dependencies: AAC decode + ADTS framing; integration: LC mode sanity; risk: framing/priming drift; study: larger `postsig` than HE profile here.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-mono-lc-m4a`
- Purpose: LC-AAC mono M4A companion baseline; key signature `presig=0`; integration role: MP4 priming alignment check; risk: edit-list/priming interpretation changes; study: container trims front padding relative to ADTS case.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-stereo-he-adts`
- Purpose: AFConvert HE-AAC stereo ADTS @16k quality baseline; key metric `c=0.9895`; dependencies and role as above; risk: channel-coupling changes affecting correlation; study: expected large `presig`/`lenerr` from coder delay.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-stereo-he-m4a`
- Purpose: stereo HE-AAC M4A variant; key difference is lower pre-delay than ADTS; integration role: container delay normalization; risk: MP4 priming regressions; study: identical `c` with reduced `lenerr`.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-stereo-he2-adts`
- Purpose: HEv2 stereo ADTS baseline; key metric `c=0.9839`; integration: SBR/PS path guard; risk: HEv2 toolchain sensitivity; study: correlation lower than HE LC counterparts.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-stereo-he2-m4a`
- Purpose: HEv2 stereo M4A baseline; same quality with shorter alignment error vs ADTS; risk/integration same; study: container accounts for part of delay only.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-stereo-lc-adts`
- Purpose: LC stereo ADTS baseline @16k; key metric `c=0.9985` near transparent for this fixture; role: high-correlation guard; risk: small decode math changes could trigger failures; study: high `postsig`.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-16000-stereo-lc-m4a`
- Purpose: LC stereo M4A companion with `presig=0`; role: priming/container behavior lock; risk: MP4 timing policy changes; study: same `c` as ADTS confirms codec parity.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-mono-he-adts`
- Purpose: AFConvert HE mono ADTS @44.1k; key metrics capture delay/correlation baseline (`c=0.9911`); risk: sample-rate-dependent delay handling regressions; study: larger absolute delay counts vs 16k set.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-mono-he-m4a`
- Purpose: M4A variant of above; role: MP4 priming at 44.1k; risk: timescale rounding; study: same `c`, lower `lenerr`.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-mono-lc-adts`
- Purpose: LC mono ADTS @44.1k baseline; key metric `c=0.9995`; integration: high-quality decode regression lock; risk: strict near-1 correlation threshold sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-mono-lc-m4a`
- Purpose: LC mono M4A companion with zero pre-signal offset; role: priming metadata path verification; risk: edit-list parsing changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-he-adts`
- Purpose: HE stereo ADTS @44.1k baseline (`c=0.9890`); dependencies on AAC decoder and fate-audiomatch harness; risk: multichannel delay drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-he-m4a`
- Purpose: same codec profile in M4A; integration: container delay normalization; risk: priming handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-he2-adts`
- Purpose: HEv2 stereo ADTS @44.1k baseline (`c=0.9909`); role: PS/SBR decode stability; risk: tool-specific decode tweaks.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-he2-m4a`
- Purpose: M4A variant of HEv2 stereo; role/risk same with container timing emphasis.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-lc-adts`
- Purpose: LC stereo ADTS @44.1k with `c=1.0006` (very close match, metric can slightly exceed 1 from method); role: strong regression sentinel; risk: tiny numeric variations.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-afconvert-44100-stereo-lc-m4a`
- Purpose: MP4 counterpart of above with smaller alignment error; role: container priming check.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-dolby-44100-mono-he-mp4`
- Purpose: Dolby HE mono MP4 baseline; key outlier is negative `postsig`; integration: Dolby encoder compatibility coverage; risk: delay sign interpretation changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-dolby-44100-mono-lc-mp4`
- Purpose: Dolby LC mono baseline (`c=0.9998`); role: high-quality LC control point; risk: minor timestamp/trim handling shifts.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-dolby-44100-stereo-he-mp4`
- Purpose: Dolby HE stereo baseline (`c=0.9703`); integration: lower-quality expected profile anchor; risk: tolerance too tight for encoder version drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-dolby-44100-stereo-he2-mp4`
- Purpose: Dolby HEv2 stereo baseline (`c=0.8390`, much lower but expected fixture); integration: ensures decode path still matches known reference behavior; risk: this case is fragile due low-correlation baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-dolby-44100-stereo-lc-mp4`
- Purpose: Dolby LC stereo baseline (`c=0.9837`); role: LC interoperability check; risk: alignment handling with negative post offset.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-16000-mono-lc-adts`
- Purpose: FAAC LC mono ADTS @16k baseline (`c=1.0011`); role: external encoder compatibility guard; risk: FAAC behavior/version drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-16000-mono-lc-m4a`
- Purpose: same FAAC profile in M4A; metrics identical to ADTS indicates no container timing delta here; risk low.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-16000-stereo-lc-adts`
- Purpose: FAAC LC stereo ADTS baseline; key `postsig=1536`; role: stereo delay/correlation check.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-16000-stereo-lc-m4a`
- Purpose: FAAC LC stereo M4A companion; same metrics as ADTS, confirming equivalent priming behavior for this fixture.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-44100-mono-lc-adts`
- Purpose: FAAC LC mono ADTS @44.1k baseline (`c=0.9882`); role: higher-rate quality anchor.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-44100-mono-lc-m4a`
- Purpose: MP4 companion with same metrics; role: container-neutral baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-44100-stereo-lc-adts`
- Purpose: FAAC LC stereo ADTS @44.1k baseline; integration: stereo path regression control.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-faac-44100-stereo-lc-m4a`
- Purpose: M4A counterpart with matching values; risk minimal except encoder-version drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-16000-mono-he-m4a`
- Purpose: Nero HE mono @16k baseline (`c=0.9736`); role: third-party encoder profile coverage; risk: notable delay (`presig`+`postsig`) sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-16000-mono-lc-m4a`
- Purpose: Nero LC mono baseline (`c=0.9965`); integration: LC quality anchor.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-16000-stereo-he-m4a`
- Purpose: Nero HE stereo baseline (`c=0.9777`); role: stereo HE regression check.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-16000-stereo-he2-m4a`
- Purpose: Nero HEv2 stereo baseline (`c=0.9934`); role: PS/SBR compatibility guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-16000-stereo-lc-m4a`
- Purpose: Nero LC stereo baseline (`c=0.9961`); risk: small post-delay adjustments can break ref.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-44100-mono-he-m4a`
- Purpose: Nero HE mono @44.1k baseline (`c=0.9973`); role: high-rate HE path check.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-44100-mono-lc-m4a`
- Purpose: Nero LC mono @44.1k baseline (`c=0.9986`); role: near-transparent LC anchor.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-44100-stereo-he-m4a`
- Purpose: Nero HE stereo @44.1k baseline (`c=0.9986`); risk: timing offset regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-44100-stereo-he2-m4a`
- Purpose: Nero HEv2 stereo @44.1k baseline (`c=0.9980`); role: robust HEv2 control point.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-nero-44100-stereo-lc-m4a`
- Purpose: Nero LC stereo baseline (`c=0.9954`); integration: LC regression sentinel.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-quicktime7-44100-stereo-lc-mp4`
- Purpose: QuickTime7 LC stereo baseline with negative `postsig`; role: legacy Apple encoder compatibility; risk: older encoder artifacts/timing quirks.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-quicktimeX-44100-stereo-lc-m4a`
- Purpose: QuickTime X LC stereo baseline (`c=0.9994`) with zero pre-roll; role: modern Apple path comparison point.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-square-aac`
- Purpose: synthetic AAC audiomatch baseline (`c=0.9983`); role: compact sanity fixture; risk low.

### `sources/multimedia/ffmpeg/tests/ref/fate/audiomatch-square-mp3`
- Purpose: synthetic MP3 baseline (`c=0.9447`, no length error); role: lossy transform reference outside AAC family; risk: psychoacoustic differences across decoders.

### `sources/multimedia/ffmpeg/tests/ref/fate/auravision-v1`
- Purpose: decode-ref for AuraVision v1 video to rawvideo; key config `160x120`, custom `tb`; dependencies: auravision decoder + framemd5; integration: legacy codec support guard; risk: color conversion changes alter hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/auravision-v2`
- Purpose: same for AuraVision v2 (`320x180`, two frames); role: minimal sample proving v2 path alive; risk: tiny sample may miss long-stream issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/autorotate`
- Purpose: MOV autorotation/demux regression reference with video+AC3 audio; key symbols include stream metadata, negative start PTS, skip-samples side data, CPB/audio service side-data blocks; depends on MOV demux, metadata handling, side-data propagation; integration role: ensures orientation/stream side-data/timestamps survive probing/remux paths; risks: fragile to timestamp normalization changes; study: first audio packet has explicit `Skip Samples` marker.

### `sources/multimedia/ffmpeg/tests/ref/fate/av1-annexb-demux`
- Purpose: AV1 Annex-B demux+decode reference; key config `extradata_size=13`, `tb=1/1200000`, 300x300 frames; dependencies: AV1 parser/demux support; integration role: packetization/timing consistency check; risk: annexb parsing or OBU ordering changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/avid-interlaced`
- Purpose: Avid interlaced decode sample to rawvideo; key config `720x486`, 2 frames; role: interlaced Avid path smoke test; risk: field-order related transforms can alter hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/avid-meridian`
- Purpose: Avid Meridian decode reference (`320x240`, 10 frames); integration: validates legacy Meridian codec handling; risk: decoder bit-exactness changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/avio-direct`
- Purpose: exercises direct AVIO read path with long rawvideo frame sequence; key symbols are stable per-frame hashes for 58 frames; dependencies: AVIO layer + demux/decoder plumbing; integration role: catches buffered-vs-direct I/O behavior regressions; risk: I/O alignment/path optimizations can perturb packet boundaries.

### `sources/multimedia/ffmpeg/tests/ref/fate/avstring`
- Purpose: unit-test output for `av_get_token` and `av_append_path_component`; key symbols are many edge-case tokenization/path-join examples; dependencies: libavutil string API; integration role: parser/quoting behavior contract; risk: seemingly harmless escaping changes can break callers; study: includes invalid/odd quoting combos and escaped delimiters.

### `sources/multimedia/ffmpeg/tests/ref/fate/base64`
- Purpose: base64 encode/decode self-test summary; key symbol is repeated `Passed!`; dependency: libavutil base64 utilities; integration: quick correctness gate; risk low but output is coarse-grained.

### `sources/multimedia/ffmpeg/tests/ref/fate/bcstm`
- Purpose: CRC-based regression for BCSTM handling; key symbol `CRC=...`; dependencies: bcstm demux/decoder path; integration role: lightweight golden signature; risk: CRC-only output is opaque for debugging.

### `sources/multimedia/ffmpeg/tests/ref/fate/bethsoft-vid`
- Purpose: mixed video+audio Bethsoft VID decode reference; key configs: video 320x200 @14fps, mono PCM 11111Hz, interleaved packet timeline with variable audio durations; dependencies: bethsoft demux + video/audio decode; integration: A/V interleave and timestamp correctness guard; risk: packet duration rounding changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/bfi`
- Purpose: BFI demux/decode reference with rawvideo+PCM stream; key symbols include long alternating video/audio packet list and later zeroed audio CRC tail; integration: end-of-stream/partial-frame behavior coverage; risk: trailing silence handling can regress silently.

### `sources/multimedia/ffmpeg/tests/ref/fate/bfstm`
- Purpose: CRC golden for BFSTM path; dependency/integration as Nintendo stream format check; risk: low observability from single CRC.

### `sources/multimedia/ffmpeg/tests/ref/fate/bink-demux`
- Purpose: CRC regression for Bink demux/parse; integration: ensures demux result stable; risk: opaque failure signal.

### `sources/multimedia/ffmpeg/tests/ref/fate/bink-video-b`
- Purpose: Bink video variant “b” decode-to-raw reference (`200x116`, 30 frames at 15fps); integration: codec path coverage for this bitstream style; risk: decoder optimization may alter bit-exact output.

### `sources/multimedia/ffmpeg/tests/ref/fate/bink-video-f`
- Purpose: Bink video variant “f” decode reference (`640x480`, 20 frames); role: higher-resolution regression guard; risk: SIMD path differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/bink-video-i`
- Purpose: Bink video variant “i” decode reference (`640x480`, 31 frames @30fps); role: alternate bitstream feature coverage; risk: frame-type handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/binsub-mksenc`
- Purpose: binary subtitle Matroska encoding regression hash; key symbol is MD5-like digest line; dependencies: subtitle encoder + Matroska mux; role: packetization stability check; risk: hash-only output lacks localization.

### `sources/multimedia/ffmpeg/tests/ref/fate/binsub-movtextenc`
- Purpose: binary subtitle to movtext encode digest baseline; integration: movtext path regression guard; risk: opaque single-hash diagnostics.

### `sources/multimedia/ffmpeg/tests/ref/fate/blowfish`
- Purpose: Blowfish crypto self-test summary; dependency: libavutil crypto; role: encryption/decryption sanity gate; risk low, no vector details in output.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-15bit`
- Purpose: BMP decoder reference for 15-bit sample; key config `127x64`, one frame hash; integration: pixel-format decode correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-15bit-mask`
- Purpose: 15-bit BMP with bitmask variant baseline; same output hash as non-mask case indicates equivalent decode for fixture; risk: mask parsing regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-16bit-mask`
- Purpose: 16-bit masked BMP decode baseline; role: bitfield mapping guard; risk: endian/bitmask interpretation bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-1bit`
- Purpose: paletted 1-bit BMP decode baseline; integration: low-bpp path coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-24bit`
- Purpose: 24-bit BMP decode baseline; integration: truecolor decode path.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-32bit`
- Purpose: 32-bit BMP decode baseline; role: alpha/byte-order handling check.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-32bit-mask`
- Purpose: masked 32-bit BMP decode baseline; role: mask + 32bpp path guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-4bit`
- Purpose: 4-bit paletted BMP baseline; role: palette index decode check.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-4bit-os2`
- Purpose: OS/2 4-bit BMP variant baseline (`300x22`); integration: old header compatibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-8bit`
- Purpose: 8-bit paletted BMP baseline; role: palette decode guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-8bit-os2`
- Purpose: OS/2 8-bit BMP variant baseline; role: alternate header compatibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-rle4`
- Purpose: RLE4-compressed BMP decode baseline; integration: run-length decoder path.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmp-rle8`
- Purpose: RLE8-compressed BMP decode baseline; integration: compressed palette path.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmpparser`
- Purpose: BMP parser multi-frame reference (`40x30`, 4 frames); role: parser framing/packet split validation; risk: parser boundary logic changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmv-audio`
- Purpose: BMV audio stream decode baseline (`pcm_s16le`, stereo 22050Hz) with alternating packet sizes; integration: demux timing and decode consistency; risk: packet duration rounding.

### `sources/multimedia/ffmpeg/tests/ref/fate/bmv-video`
- Purpose: BMV video decode baseline (`640x429`, repeated frame hashes in pairs); integration: frame repeat behavior guard; risk: duplicate-frame handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/bprint`
- Purpose: tests `av_bprint` sizing, truncation, count-only, and `strftime` behavior; key symbols are `written/allocated` counts and formatted date outputs; dependencies: libavutil bprint/time formatting; integration: buffer API contract; risk: off-by-one/truncation regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/brenderpix-24`
- Purpose: Brender PIX 24-bit decode baseline; one-frame rawvideo hash asserts decode correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/brenderpix-565`
- Purpose: Brender PIX RGB565 variant baseline; role: pixel-format conversion guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/brenderpix-defpal`
- Purpose: Brender PIX default palette decode baseline (`256x256`); role: internal palette handling check.

### `sources/multimedia/ffmpeg/tests/ref/fate/brenderpix-intpal`
- Purpose: Brender PIX internal/custom palette baseline; role: palette source selection regression check.

### `sources/multimedia/ffmpeg/tests/ref/fate/brenderpix-y400a`
- Purpose: Brender PIX Y400A-like small-format baseline (`16x96`); role: uncommon format decode guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/brstm`
- Purpose: BRSTM decode/demux CRC baseline; integration: Nintendo stream format coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/buffer`
- Purpose: comprehensive `AVBuffer` API self-test output (alloc/ref/writable/realloc/pool/OOM); key symbols are refcounts, writable flags, OOM success markers; dependencies: libavutil buffer implementation; integration: fundamental memory-sharing contract for many codecs/filters; risk: subtle refcount or copy-on-write regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-alac-remux`
- Purpose: CAF remux reference for ALAC; key data includes source MD5/size, `extradata`, packet timeline, and retained metadata tags; dependencies: CAF mux/demux + ALAC codec metadata path; integration: remux correctness and tag preservation; risk: metadata normalization can change output.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-amr_nb-remux`
- Purpose: CAF remux baseline for AMR-NB mono; key config `8kHz`, fixed 160-sample frames; integration: narrowband speech remux path; risk: frame header/extradata handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-demux`
- Purpose: CAF demux CRC smoke baseline; integration: quick parser health check; risk: low diagnostic detail.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-mace6-remux`
- Purpose: CAF remux baseline for MACE6 legacy codec; key pattern tiny packet sizes and 6-sample durations; integration: old Apple codec compatibility guard; risk: uncommon format may get less routine coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-pcm_s24-remux`
- Purpose: CAF remux baseline for big-endian 24-bit PCM stereo @192k; key symbols packet size/duration and per-packet CRC; integration: high-rate PCM endianness correctness; risk: byte-order regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-pcm_s24le-remux`
- Purpose: little-endian 24-bit PCM counterpart; role: LE/BE differentiation guard; risk: accidental normalization between endian variants.

### `sources/multimedia/ffmpeg/tests/ref/fate/caf-qdm2-remux`
- Purpose: CAF remux baseline for QDM2 with 64-byte extradata; integration: extradata carriage and packetization correctness; risk: legacy codec parsing quirks.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-cllc-argb`
- Purpose: Canopus CLLC ARGB decode baseline (`1280x720`); role: high-bandwidth intra codec support guard; risk: alpha/pixel order drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-cllc-rgb`
- Purpose: Canopus CLLC RGB decode baseline (`640x480`, 15 frames); integration: RGB variant coverage; risk: color conversion path changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-cllc-yuy2-noblock`
- Purpose: CLLC YUY2 no-block variant baseline (`640x480`, 16 frames); integration: packed YUV path coverage; risk: chroma packing regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-hq_hqa-hq`
- Purpose: Canopus HQ decode baseline (`720x576`, SAR 64/45); integration: SD anamorphic handling and HQ codec path.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-hq_hqa-hqa`
- Purpose: Canopus HQA sample baseline (`1920x1080`, single frame); role: alpha-capable high-res path smoke test.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-hq_hqa-inter`
- Purpose: interlaced-related Canopus HQ/HQA baseline (`1920x1080`); role: inter mode coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-hqx422`
- Purpose: Canopus HQX 4:2:2 decode baseline (`720x576`); integration: 10-bit-ish professional format path regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/canopus-hqx422a`
- Purpose: HQX422A high-res/alpha variant baseline (`1920x1080`); role: alpha+422 decode support check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cavs`
- Purpose: CAVS decode reference with long frame-hash sequence; key config `720x576@25`; dependencies: CAVS decoder; integration: long-run stability and motion/prediction path coverage; risk: bit-exact decoder updates trip many hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/cavs-demux`
- Purpose: packet/stream/format dump reference for CAVS demuxer; key symbols are `packet|...` records with CRCs and final `stream|`/`format|` descriptors; dependencies: cavsvideo demux + probe metadata; integration: validates packet boundaries, flags, extradata, probe output; risk: metadata formatting or probe score changes cause noisy diffs.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-apv-profile_400-10`
- Purpose: CBS (coded bitstream) digest for APV profile 4:0:0 10-bit syntax handling; key symbol is single hash; dependencies: cbs APV parser/writer pipeline; integration: bitstream round-trip regression lock; risk: hash-only output obscures which syntax element changed.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-apv-profile_422-10`
- Purpose: APV 4:2:2 10-bit CBS digest baseline; role/risk same as above with chroma-format coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b10-23-film_grain-50`
- Purpose: AV1 CBS digest for film-grain bitstream (10-bit); integration: AV1 syntax element preservation; risk: any OBU serialization tweak flips hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-02-allintra`
- Purpose: AV1 CBS digest for all-intra profile sample; role: intra-only syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-03-sizedown`
- Purpose: AV1 CBS digest for frame size downscale signaling case; role: resize syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-03-sizeup`
- Purpose: AV1 CBS digest for frame size upscale signaling case; role: complementary resize coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-04-cdfupdate`
- Purpose: AV1 CBS digest for CDF update behavior; role: entropy-state signaling coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-05-mv`
- Purpose: AV1 CBS digest for motion-vector feature sample; role: inter-pred syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-06-mfmv`
- Purpose: AV1 CBS digest for motion-field-motion-vector case; role: advanced MV syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-22-svc-L1T2`
- Purpose: AV1 CBS digest for SVC layering (L1T2); integration: temporal/layer signaling check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-22-svc-L2T1`
- Purpose: AV1 CBS digest for SVC L2T1 case; role: alternate layering coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-22-svc-L2T2`
- Purpose: AV1 CBS digest for SVC L2T2 case; role: richer layer config check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-av1-1-b8-23-film_grain-50`
- Purpose: AV1 CBS digest for 8-bit film grain case; role: film grain syntax variant coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-decode_model`
- Purpose: AV1 CBS digest for decode-model timing syntax; role: sequence timing fields coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-frames_refs_short_signaling`
- Purpose: AV1 CBS digest for short frame-refs signaling; role: reference frame syntax guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-non_uniform_tiling`
- Purpose: AV1 CBS digest for non-uniform tile signaling; role: tile syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-seq_hdr_op_param_info`
- Purpose: AV1 CBS digest for seq header op params; role: operating point parameter coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-av1-switch_frame`
- Purpose: AV1 CBS digest for switch-frame signaling; role: frame-type syntax guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-AUD_MW_E`
- Purpose: H.264 CBS digest for AUD-related conformance sample; role: NAL syntax preservation check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-BASQP1_Sony_C`
- Purpose: H.264 CBS digest for baseline QP-related Sony sample; integration: profile-specific syntax handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CABACI3_Sony_B`
- Purpose: H.264 CBS digest focusing CABAC-related stream; role: entropy-coding syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CVBS3_Sony_C`
- Purpose: H.264 CBS digest for CVBS test stream; role: broad bitstream compliance anchor.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CVFC1_Sony_C`
- Purpose: H.264 CBS digest for CVFC sample; role: additional conformance vector coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CVMANL1_TOSHIBA_B`
- Purpose: H.264 CBS digest for manual/management NAL-related sample; role: syntax edge-case guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CVNLFI1_Sony_C`
- Purpose: H.264 CBS digest for non-linear filter/inter-related sample; role: tool-specific syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CVSE2_Sony_B`
- Purpose: H.264 CBS digest for SEI-heavy sample; role: SEI message round-trip stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-CVWP1_TOSHIBA_E`
- Purpose: H.264 CBS digest for weighted-prediction sample; role: slice header field preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-FM1_BT_B`
- Purpose: H.264 CBS digest for FM1 sample; role: additional conformance coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-MR1_BT_A`
- Purpose: H.264 CBS digest for MR1 sample; role: ref picture management syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-SVA_Base_B`
- Purpose: H.264 CBS digest for SVA baseline sample; role: baseline profile support check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-Sharp_MP_PAFF_1r2`
- Purpose: H.264 CBS digest for PAFF/interlaced sample; role: field-picture syntax preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-discard-bidir`
- Purpose: H.264 CBS digest for discard policy `bidir`; role: packet filtering/rewrite behavior lock.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-discard-nonintra`
- Purpose: H.264 CBS digest for discard non-intra policy; role: filtering semantics check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-discard-nonkey`
- Purpose: H.264 CBS digest for non-key discard behavior; role: keyframe-selection policy check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-discard-nonref`
- Purpose: H.264 CBS digest for non-reference discard behavior; role: ref-frame policy check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-sei-1`
- Purpose: H.264 CBS digest for SEI sample; role: SEI parse/serialize stability check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-h264-sp1_bt_a`
- Purpose: H.264 CBS digest for SP/SI-related conformance stream; role: rarely used slice-type syntax guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-CAINIT_E_SHARP_3`
- Purpose: HEVC CBS digest for CABAC init case; role: slice/PPS field preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-CAINIT_H_SHARP_3`
- Purpose: HEVC CABAC init variant digest; role: complementary profile coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-CONFWIN_A_Sony_1`
- Purpose: HEVC conformance-window syntax digest; role: cropping window field stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-HRD_A_Fujitsu_2`
- Purpose: HEVC HRD parameter digest; role: timing/VBV signaling preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-LTRPSPS_A_Qualcomm_1`
- Purpose: HEVC long-term RPS/SPS syntax digest; role: reference-picture syntax check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-NUT_A_ericsson_5`
- Purpose: HEVC NAL unit type coverage digest; role: NUT parsing/writing guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-PICSIZE_A_Bossen_1`
- Purpose: HEVC picture-size signaling digest A; role: dimension syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-PICSIZE_B_Bossen_1`
- Purpose: HEVC picture-size signaling digest B; role: alternate size-change case.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-RPLM_A_qualcomm_4`
- Purpose: HEVC reference picture list modification digest; role: RPLM syntax guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-RPS_A_docomo_4`
- Purpose: HEVC short-term RPS digest A; role: reference picture set coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-RPS_E_qualcomm_5`
- Purpose: HEVC RPS digest variant E; role: additional RPS edge case.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-SLIST_A_Sony_4`
- Purpose: HEVC scaling-list digest A; role: scaling matrix syntax preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-SLIST_D_Sony_9`
- Purpose: HEVC scaling-list digest D; role: alternate matrix configuration coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-SLPPLP_A_VIDYO_2`
- Purpose: HEVC slice/PP/LP signaling digest; role: slice-level param stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-STRUCT_A_Samsung_5`
- Purpose: HEVC structural syntax digest; role: general conformance-structure guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-TILES_B_Cisco_1`
- Purpose: HEVC tile-syntax digest; role: tiles/wavefront-related syntax preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-WPP_A_ericsson_MAIN_2`
- Purpose: HEVC WPP-enabled stream digest A; role: wavefront parameter guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-WPP_F_ericsson_MAIN_2`
- Purpose: HEVC WPP variant digest F; role: complementary WPP case.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-WP_A_Toshiba_3`
- Purpose: HEVC weighted-prediction digest; role: WP syntax stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-discard-bidir`
- Purpose: HEVC discard-bidir policy digest; role: cbs-based frame discard semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-discard-nonintra`
- Purpose: HEVC discard-nonintra policy digest; note same hash as prior suggests equivalent outcome on fixture.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-discard-nonkey`
- Purpose: HEVC discard-nonkey policy digest; same hash again indicates same retained set for sample.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-discard-nonref`
- Purpose: HEVC discard-nonref policy digest; different hash indicates distinct filtering behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-hevc-ipcm_E_NEC_2`
- Purpose: HEVC IPCM syntax digest; role: raw-sample-coded block handling in bitstream writer.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-mpeg2-hhi_burst_422_short`
- Purpose: MPEG-2 CBS digest for 4:2:2 short burst sample; role: MPEG-2 header/slice rewrite stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-mpeg2-sony-ct3`
- Purpose: MPEG-2 CBS digest for Sony ct3 sample; role: vendor conformance vector coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-mpeg2-tcela-6`
- Purpose: MPEG-2 CBS digest for tcela-6 sample; role: alternate syntax edge-case coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-03-deltaq`
- Purpose: VP9 CBS digest for delta-q signaling; role: quantizer delta syntax stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-05-resize`
- Purpose: VP9 CBS digest for resize feature; role: frame-size signaling coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-06-bilinear`
- Purpose: VP9 CBS digest for bilinear mode case; role: interpolation/tool signaling check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-09-lf_deltas`
- Purpose: VP9 CBS digest for loop-filter deltas; role: filter syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-10-show-existing-frame`
- Purpose: VP9 CBS digest for show-existing-frame feature case 1; role: ref-display behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-10-show-existing-frame2`
- Purpose: VP9 show-existing-frame variant case 2 digest; role: complementary behavior coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-segmentation-aq-akiyo`
- Purpose: VP9 CBS digest for segmentation AQ test clip; role: segmentation syntax and map handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-segmentation-sf-akiyo`
- Purpose: VP9 CBS digest for segmentation SF variant; role: alternate segmentation signaling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp90-2-tiling-pedestrian`
- Purpose: VP9 CBS digest for tiling case; role: tile layout syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp91-2-04-yuv440`
- Purpose: VP9 profile/chroma variant digest for YUV440; role: chroma format signaling guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp91-2-04-yuv444`
- Purpose: VP9 chroma variant digest for YUV444; role: high-chroma syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp92-2-20-10bit-yuv420`
- Purpose: VP9 10-bit YUV420 digest; role: bit-depth syntax handling check.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp93-2-20-10bit-yuv422`
- Purpose: VP9 10-bit YUV422 digest; role: combined chroma+bitdepth coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vp9-vp93-2-20-12bit-yuv444`
- Purpose: VP9 12-bit YUV444 digest; role: highest-complexity VP9 profile syntax guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-APSALF_A_2`
- Purpose: VVC CBS digest for ALF APS syntax; role: VVC adaptation parameter set handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-APSLMCS_D_1`
- Purpose: VVC CBS digest for LMCS APS syntax; role: color mapping tool signaling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-APSMULT_A_4`
- Purpose: VVC CBS digest for multiple APS interactions; role: APS indexing/reference stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-AUD_A_3`
- Purpose: VVC CBS digest for AUD syntax; role: access-unit delimiter handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-BOUNDARY_A_3`
- Purpose: VVC boundary-condition syntax digest; role: NAL/CTU boundary handling coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-BUMP_A_2`
- Purpose: VVC digest for bumping/reorder-related signaling case; role: DPB/order syntax checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-CROP_B_4`
- Purpose: VVC cropping/window syntax digest; role: conformance window field stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-CodingToolsSets_A_2`
- Purpose: VVC digest for coding tools set signaling; role: feature-flag syntax coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-DCI_A_3`
- Purpose: VVC digest for DCI (decoder capability info) syntax; role: higher-level metadata handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-HRD_A_3`
- Purpose: VVC HRD syntax digest; role: timing/buffering parameter preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-OPI_B_3`
- Purpose: VVC OPI syntax digest; role: operating point info handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-PHSH_B_1`
- Purpose: VVC picture/slice header syntax digest; role: header field round-trip stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-POC_A_1`
- Purpose: VVC picture-order-count syntax digest; role: temporal order signaling correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-PPS_B_1`
- Purpose: VVC PPS syntax digest; role: picture-parameter-set serialization stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-RAP_A_1`
- Purpose: VVC random access point syntax digest; role: IRAP signaling coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-SAO_A_3`
- Purpose: VVC SAO tool syntax digest; role: loop-filter parameter field guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-SCALING_A_1`
- Purpose: VVC scaling-list syntax digest; role: quant matrix signaling stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-SLICES_A_3`
- Purpose: VVC slice syntax digest; role: slice segmentation and header coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-SPS_B_1`
- Purpose: VVC SPS syntax digest; role: sequence-level parameter stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-STILL_B_1`
- Purpose: VVC still-picture syntax digest; role: still mode feature handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-SUBPIC_A_3`
- Purpose: VVC subpicture syntax digest; role: subpicture signaling coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-TILE_A_2`
- Purpose: VVC tile syntax digest; role: tiling field serialization stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-VPS_A_3`
- Purpose: VVC VPS syntax digest; role: video parameter set handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-WPP_A_3`
- Purpose: VVC wavefront parallel processing syntax digest; role: parallelization flag handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-WP_A_3`
- Purpose: VVC weighted prediction syntax digest; role: prediction weight fields coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cbs-vvc-WRAP_A_4`
- Purpose: VVC wraparound motion/tool syntax digest; role: advanced motion feature coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdgraphics`
- Purpose: CD+G decode reference with 300Hz timebase and long frame checksum run; key signal is repeated hashes during static phases then patterned changes; dependencies: CDGraphics decoder; integration: command-stream rendering/timing stability; risk: palette/blit implementation changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdxl-bitline-ham6`
- Purpose: CDXL HAM6 bitline variant decode baseline (`162x130`, 10 frames); role: Amiga-style HAM path regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdxl-demux`
- Purpose: CDXL demux reference with video (`cdxl`) + planar PCM audio; key symbols: dual timebases, regular 1884-sample audio blocks; dependencies: CDXL demux + decoder; integration: A/V interleaving and codec id assignment check; risk: planar-audio handling and packet durations.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdxl-ham6`
- Purpose: CDXL HAM6 decode baseline (`160x120`, 16 frames); role: HAM color reconstruction stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdxl-ham8`
- Purpose: CDXL HAM8 single-frame baseline (`176x128`); role: HAM8 decode path smoke test.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdxl-pal8`
- Purpose: CDXL paletted 8-bit decode baseline (`176x128`, 11 frames); role: palette frame updates correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/cdxl-pal8-small`
- Purpose: smaller pal8 CDXL baseline (`128x80`, 46 frames); role: long-run small-frame parser/decode stability; risk: frequent frame-to-frame hash churn catches subtle palette/timing issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/cfhd-1`
- Purpose: CineForm HD sample 1 decode baseline (`720x480`, 10 frames); role: cfhd decoder regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/cfhd-2`
- Purpose: CineForm HD sample 2 decode baseline with different raw frame size; role: alternate pixel format/config coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/cfhd-3`
- Purpose: CineForm HD sample 3 baseline (`496x241`, repeated early hashes); role: odd-dimension and repeated-frame behavior coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/channel_layout`
- Purpose: exhaustive functional output for channel-layout APIs (`av_channel_layout_*`, channel name/parse/retype/subset, ambisonics/custom/native); key symbols are mapping tables and pass/fail parse cases; dependencies: libavutil channel layout subsystem; integration: semantic contract for layout parsing/indexing across codecs/filters; risks: API behavior changes can break many downstream assumptions; study note: especially valuable are custom labels (`@Foo`) and ambisonic edge cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/cine-demux`
- Purpose: CRC baseline for Cine demux path; role: quick parser integrity check; risk: limited failure localization.

### `sources/multimedia/ffmpeg/tests/ref/fate/cljr`
- Purpose: CLJR rawvideo decode reference (`240x180`, 36 frames) with evolving per-frame hashes; dependencies: CLJR decoder + rawvideo output; integration: legacy QuickTime-format decoder stability; risk: color unpack math changes alter many frame hashes.

