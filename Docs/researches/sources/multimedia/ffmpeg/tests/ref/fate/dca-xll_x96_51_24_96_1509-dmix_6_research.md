# Research: sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_x96_51_24_96_1509-dmix_6

Source group: `group-023647-4bdf1ead2125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/corepng`
- Purpose/keys: FATE framecrc oracle for CorePNG demux/decode with dual streams (`rawvideo` 320x240 @ `1/15`, `pcm_s16le` mono 11025 Hz @ `1/11025`), including interleaving and per-packet CRCs.
- Deps/integration/risks/study: Exercises CorePNG demux + rawvideo/audio decode timing; sensitive to packetization/timestamp rounding and checksum algorithm changes; study A/V packet cadence and final audio tail packets.

### `sources/multimedia/ffmpeg/tests/ref/fate/cover-art-aiff-id3v2-remux`
- Purpose/keys: Remux validation for AIFF with ID3v2 attached pictures; checks md5/filesize, one PCM stream + 4 picture streams (`mjpeg/png/bmp/mjpeg`), dispositions (`attached_pic=1`), and metadata tags (including UTF-8 Cyrillic).
- Deps/integration/risks/study: Covers AIFF mux/demux, ID3 APIC mapping, tag preservation; brittle on metadata normalization/order and SAR defaults; study stream-level title/comment mapping and format-level tag roundtrip.

### `sources/multimedia/ffmpeg/tests/ref/fate/cover-art-flac-remux`
- Purpose/keys: FLAC remux reference with multiple attached pictures and dual audio streams (`flac` + decoded `pcm_s16le`), extradata hash, picture codecs/dimensions, and tags.
- Deps/integration/risks/study: Validates FLAC metadata blocks + cover-art conversion/preservation; risks include channel-layout naming drift and picture-tag mapping differences; study attached_pic disposition and extradata stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/cover-art-mp3-id3v2-remux`
- Purpose/keys: MP3 ID3v2 cover-art remux oracle with one MP3 stream and 3 attached pictures (`bmp/mjpeg/png`), including skip-samples side data on first audio packet.
- Deps/integration/risks/study: Tests MP3 mux/demux + ID3 APIC handling; vulnerable to encoder delay metadata handling and attached_pic ordering; study negative initial DTS/PTS and APIC comment mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/cover-art-mp3-jxl-remux`
- Purpose/keys: Minimal stream-signature check for MP3 + JPEG XL attached art (`mp3|audio|0`, `jpegxl|video|1`).
- Deps/integration/risks/study: Guards codec-tag recognition for JXL in cover-art path; may fail on stream-order changes; study only confirms presence/types, not payload integrity.

### `sources/multimedia/ffmpeg/tests/ref/fate/crc`
- Purpose/keys: Functional CRC polynomial test vectors for multiple polynomials (e.g., `EDB88320`, `04C11DB7`) with expected outputs.
- Deps/integration/risks/study: Covers libavutil CRC implementation; highly sensitive to table generation/reflection semantics; study each polynomial mode mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/creatureshock-avs`
- Purpose/keys: AVS demux/decode framecrc for mixed video/audio (`318x198` rawvideo + mono PCM @ 22222 Hz) with irregular audio packet durations.
- Deps/integration/risks/study: Exercises AVS packet parsing and timestamping; risks in variable audio chunk duration handling; study nonuniform audio durations and A/V interleave behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/cscd`
- Purpose/keys: CSCD decode reference (`300x300`) with long runs of repeated frame CRCs then transitions, showing many identical frames.
- Deps/integration/risks/study: Checks CSCD decoder stability and frame timing; regressions often appear as changed repeat-frame behavior; study transition points where CRC changes from constant blocks.

### `sources/multimedia/ffmpeg/tests/ref/fate/cvid-grayscale`
- Purpose/keys: Cinepak grayscale decode oracle (`100x75`) with per-frame CRC sequence.
- Deps/integration/risks/study: Validates grayscale path/pixel conversion for CVID; risk in colorspace/pixfmt conversion differences; study frame count and deterministic CRC evolution.

### `sources/multimedia/ffmpeg/tests/ref/fate/cvid-palette`
- Purpose/keys: Cinepak palette-mode decode reference (`160x120`) with distinct CRC progression.
- Deps/integration/risks/study: Covers palette handling in CVID decode; failures likely from palette expansion changes; study palette-to-raw conversion fidelity.

### `sources/multimedia/ffmpeg/tests/ref/fate/cvid-partial`
- Purpose/keys: Cinepak partial-update style sample (`400x187`, `1/12`) with many frames and changing CRCs.
- Deps/integration/risks/study: Exercises block update/partial frame reconstruction; risk in state carryover across frames; study continuity across long frame chain.

### `sources/multimedia/ffmpeg/tests/ref/fate/cyberia-c93`
- Purpose/keys: C93 demux/decode mixed A/V reference (`320x192` SAR `5/6`, audio mono 16129 Hz) with chunked audio packets.
- Deps/integration/risks/study: Validates C93 timing + SAR reporting; regressions often in odd sample-rate timebase and packet durations; study A/V synchronization around short final audio packet.

### `sources/multimedia/ffmpeg/tests/ref/fate/cyuv`
- Purpose/keys: CYUV video decode oracle (`176x144`) with 151 frames of CRCs at `33333/1000000` timebase.
- Deps/integration/risks/study: Tests CYUV bitstream decode and raw output determinism; risk in endian/pixel packing shifts; study monotonic timestamp/frame indexing.

### `sources/multimedia/ffmpeg/tests/ref/fate/d-cinema-demux`
- Purpose/keys: D-Cinema demux reference for `pcm_s24daud` 5.1(side) @ 96 kHz, fixed packet durations plus flagged final packet (`F=0x3`).
- Deps/integration/risks/study: Covers D-Cinema audio framing and flags; risk in tail packet flags/duration handling; study final packet truncation semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/d-eavp6-demux`
- Purpose/keys: EA VP6 demux with two VP6 video streams (64x64 each), synchronized frame indices and per-stream packet CRC/flags.
- Deps/integration/risks/study: Validates multistream VP6 demux routing and per-stream packet boundaries; risks include stream index swap or flag propagation; study paired packets per timestamp.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll`
- Purpose/keys: Single digest reference for DTS XLL decode path (`5eb9a95d...`).
- Deps/integration/risks/study: Coarse integrity guard for a specific run; limited diagnosability vs framecrc outputs; study alongside detailed variant files for failure triage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_16_192_768_0`
- Purpose/keys: DTS XLL decode to `pcm_s16le` 5.1(side), 192 kHz, includes skip-samples side data (`4096`) and `initial_padding=4096`.
- Deps/integration/risks/study: Tests decoder delay signaling + packet timing; risks in padding/start_time rounding; study packet side-data and negative initial timestamps.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_16_192_768_0-dmix_2`
- Purpose/keys: Same sample/bitdepth/rate case with downmix variant naming; output here still 5.1(side) and same CRC sequence as base.
- Deps/integration/risks/study: Guards that this mode currently preserves channel layout for this vector; risk if downmix policy changes; study channel-layout expectation vs test name.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_16_192_768_0-dmix_6`
- Purpose/keys: 6ch variant mirror of base output (5.1(side), same packet/CRC pattern).
- Deps/integration/risks/study: Confirms stable behavior across dmix selector; risk in channel remap logic divergence; study whether dmix option is ignored/identity here.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_16_192_768_1`
- Purpose/keys: Alternate sample flag set `_1`, but same 5.1/192k/16-bit output signature as `_0`.
- Deps/integration/risks/study: Checks bitstream variant parity; risk in profile-specific parser branches; study equality against `_0` as an intentional invariant.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_16_192_768_1-dmix_2`
- Purpose/keys: Downmixed stereo case (`channel_layout_name=stereo`, smaller packet size `8192`) with distinct CRCs.
- Deps/integration/risks/study: Validates DTS XLL downmix matrix to 2ch; risk in coefficient/normalization changes; study CRC differences vs 5.1 baseline and preserved skip-samples metadata.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_16_192_768_1-dmix_6`
- Purpose/keys: 6ch output path matching base 5.1 checksums.
- Deps/integration/risks/study: Ensures dmix_6 does not alter content for native 5.1 source; risk in accidental remix stage insertion; study identity with non-dmix case.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_24_48_768`
- Purpose/keys: DTS XLL 24-bit decode (`pcm_s24le`) at 48 kHz, 5.1(side), skip-samples `1024`.
- Deps/integration/risks/study: Covers 24-bit output packing + delay metadata; risk in sample-width packing and padding; study packet size `9216` vs channel/sample math.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_24_48_768-dmix_2`
- Purpose/keys: Stereo downmix of previous case (`packet size 3072`) with unique CRCs.
- Deps/integration/risks/study: Tests 24-bit downmix path; risk in precision loss/clipping changes; study CRC deltas and unchanged timing/side-data.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_24_48_768-dmix_6`
- Purpose/keys: 6ch variant equal to base 5.1 output.
- Deps/integration/risks/study: Regression guard for no-op downmix to same layout; risk in channel-order mishandling; study identity expectation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_24_48_none`
- Purpose/keys: 5.1, 24-bit, 48 kHz sample with larger per-packet duration (`1024`) and only 3 decoded packets after delay.
- Deps/integration/risks/study: Covers alternate frame-size signaling (`none` mode); risk in duration parsing; study short stream end behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_24_48_none-dmix_2`
- Purpose/keys: Named dmix_2 variant but output remains 5.1 for this vector and matches base checksums.
- Deps/integration/risks/study: Confirms current route for this mode is non-downmix; risk if option semantics are changed; study mismatch between name and output layout.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_51_24_48_none-dmix_6`
- Purpose/keys: dmix_6 mirror of previous `none` sample, same checks.
- Deps/integration/risks/study: Same integration role as dmix_2 for this vector; study for unintended channel-path divergence.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_48_768_0`
- Purpose/keys: 7.1 DTS XLL 24-bit/48k decode, skip-samples `1024`, packet size `12288`.
- Deps/integration/risks/study: Exercises 8ch decode path; risk in 7.1 channel order and padding; study CRCs + `start_time=0.021333`.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_48_768_0-dmix_2`
- Purpose/keys: Downmix target becomes 5.1(side) (`9216` packet size), distinct CRCs.
- Deps/integration/risks/study: Validates 7.1→5.1 matrixing; risk in surround fold-down coefficients; study layout reduction consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_48_768_0-dmix_6`
- Purpose/keys: Same 5.1 downmix output signature as dmix_2 for this vector.
- Deps/integration/risks/study: Ensures selector variant parity; risk in option parsing differences; study checksum identity with dmix_2.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_48_768_1`
- Purpose/keys: `_1` variant of 7.1/24/48 case, identical output signature to `_0`.
- Deps/integration/risks/study: Parser-branch parity check; study as intentional equivalence regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_48_768_1-dmix_2`
- Purpose/keys: Stereo downmix from 7.1 (`packet size 3072`) with unique CRCs.
- Deps/integration/risks/study: Verifies 7.1→2ch downmix; risk in center/LFE balance; study retained skip-samples with changed layout.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_48_768_1-dmix_6`
- Purpose/keys: 7.1→5.1 downmix variant (`9216`), unique CRC sequence.
- Deps/integration/risks/study: Additional coverage of downmix mode switch; study contrast with dmix_2 and full 7.1 output.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_96_768`
- Purpose/keys: 7.1 DTS XLL at 96 kHz, 24-bit, skip-samples `2048`, packet duration `1024`.
- Deps/integration/risks/study: High-rate path coverage; risk in timestamp scaling/padding at doubled rate; study `start_time` stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_96_768-dmix_2`
- Purpose/keys: 7.1 input mapped to 5.1 output at 96 kHz (`18432` packet size).
- Deps/integration/risks/study: Tests high-rate downmix path; risk in arithmetic precision and clipping; study CRC divergence from full 7.1.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_71_24_96_768-dmix_6`
- Purpose/keys: Same 5.1 output signature as dmix_2 for this sample.
- Deps/integration/risks/study: Guards option-path consistency; study identity across dmix selectors.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_x96_51_24_96_1509`
- Purpose/keys: X96 extension sample, 5.1 24-bit 96 kHz, skip-samples `2048`.
- Deps/integration/risks/study: Covers X96 extension decode behavior; risk in extension-layer merge and padding; study output against non-X96 baselines.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_x96_51_24_96_1509-dmix_2`
- Purpose/keys: dmix_2 variant with identical 5.1 output for this vector.
- Deps/integration/risks/study: Confirms no layout change for this mode/sample; study if future behavior should differ.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_x96_51_24_96_1509-dmix_6`
- Purpose/keys: dmix_6 mirror of above (same metadata/CRCs).
- Deps/integration/risks/study: Option-path parity guard; minimal diagnosability if all three diverge together.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_xch_61_24_48_768`
- Purpose/keys: XCH extension sample decoded to 6.1, 24-bit/48k, skip-samples `1024`.
- Deps/integration/risks/study: Exercises 6.1 channel mapping path; risk in back-center placement; study packet size `10752`.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_xch_61_24_48_768-dmix_2`
- Purpose/keys: 6.1 input reduced to 5.1(side), unique CRCs.
- Deps/integration/risks/study: Downmix coverage for 6.1 source; risk in center-back fold behavior; study layout conversion correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/dca-xll_xch_61_24_48_768-dmix_6`
- Purpose/keys: Same 5.1 result as dmix_2 in this case.
- Deps/integration/risks/study: Confirms selector parity; watch for future parser-option interpretation changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/dcinema-encode`
- Purpose/keys: `framemd5` reference for D-Cinema encode path (pcm_s16le 5.1 @ 96k), long deterministic frame hash list.
- Deps/integration/risks/study: End-to-end encode checksum guard; sensitive to encoder sample-format/path changes; study constant frame sizing and final short packet.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-alpha8`
- Purpose/keys: DDS decode check for alpha8 surface, single-frame raw output signature.
- Deps/integration/risks/study: DDS header/pixfmt mapping guard; risk in alpha interpretation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-argb`
- Purpose/keys: DDS ARGB uncompressed decode single-frame checksum.
- Deps/integration/risks/study: Tests byte ordering and alpha channel placement.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-argb-aexp`
- Purpose/keys: ARGB sample with alpha-explicit edge case (small frame).
- Deps/integration/risks/study: Catches alpha expansion/normalization regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dx10-bc1`
- Purpose/keys: DX10 header + BC1 block-compressed decode reference.
- Deps/integration/risks/study: Validates DX10 extended header parsing and BC1 path.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dx10-bc1a`
- Purpose/keys: DX10 BC1a variant with alpha semantics.
- Deps/integration/risks/study: Sensitive to BC1 transparent-color branch handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dx10-bc2`
- Purpose/keys: DX10 BC2 decode oracle.
- Deps/integration/risks/study: Tests explicit alpha block decode logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dx10-bc3`
- Purpose/keys: DX10 BC3 decode oracle.
- Deps/integration/risks/study: Exercises interpolated alpha block path.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dx10-bc4`
- Purpose/keys: DX10 BC4 single-channel compressed decode reference.
- Deps/integration/risks/study: Risks in signed/unsigned channel interpretation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dx10-bc5`
- Purpose/keys: DX10 BC5 two-channel compressed decode reference.
- Deps/integration/risks/study: Often used for normal maps; risk in XY unpack/sign handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt1`
- Purpose/keys: Legacy DXT1 decode checksum.
- Deps/integration/risks/study: Baseline S3TC path regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt1-normalmap`
- Purpose/keys: DXT1 normal-map-like content decode check.
- Deps/integration/risks/study: Catches channel interpretation quirks in normal-map samples.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt1a`
- Purpose/keys: DXT1 with 1-bit alpha mode reference.
- Deps/integration/risks/study: Sensitive to transparent index handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt2`
- Purpose/keys: DXT2 premultiplied-alpha style decode checksum.
- Deps/integration/risks/study: Risks in premultiplied alpha treatment.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt3`
- Purpose/keys: DXT3 decode reference.
- Deps/integration/risks/study: Explicit alpha nibble unpack validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt4`
- Purpose/keys: DXT4 variant decode checksum.
- Deps/integration/risks/study: Similar risk surface to DXT5-style alpha interpolation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5`
- Purpose/keys: DXT5 baseline decode checksum.
- Deps/integration/risks/study: Core BC3-equivalent path guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-aexp`
- Purpose/keys: DXT5 alpha-explicit edge case decode check.
- Deps/integration/risks/study: Focuses alpha expansion correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-normalmap`
- Purpose/keys: DXT5 normal-map sample reference.
- Deps/integration/risks/study: Sensitive to channel swizzle and signedness assumptions.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-normalmap-ati`
- Purpose/keys: ATI-style normal-map variant decode checksum.
- Deps/integration/risks/study: Validates vendor-specific channel conventions.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-rbxg`
- Purpose/keys: DXT5 swizzle mode (`rbxg`) decode reference.
- Deps/integration/risks/study: Guards swizzle table mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-rgxb`
- Purpose/keys: DXT5 swizzle `rgxb` reference.
- Deps/integration/risks/study: Same path, different channel routing.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-rxbg`
- Purpose/keys: DXT5 swizzle `rxbg` reference.
- Deps/integration/risks/study: Ensures per-mode channel permutation stability.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-rxgb`
- Purpose/keys: DXT5 swizzle `rxgb` reference.
- Deps/integration/risks/study: Regression guard for swizzle parser.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-xgbr`
- Purpose/keys: DXT5 swizzle `xgbr` reference.
- Deps/integration/risks/study: Catches mistaken default alpha/channel fill.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-xgxr`
- Purpose/keys: DXT5 swizzle `xgxr` reference.
- Deps/integration/risks/study: Tests unusual channel-null combinations.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-xrbg`
- Purpose/keys: DXT5 swizzle `xrbg` reference.
- Deps/integration/risks/study: Protects against transposed swizzle indices.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-ycocg`
- Purpose/keys: DXT5 YCoCg decode mode reference.
- Deps/integration/risks/study: Verifies colorspace reconstruction path.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-dxt5-ycocg-scaled`
- Purpose/keys: Scaled YCoCg variant checksum.
- Deps/integration/risks/study: Sensitive to scale/bias constants.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-monob`
- Purpose/keys: Monochrome bitmap-like DDS variant decode checksum.
- Deps/integration/risks/study: Tests low-bit-depth unpacking.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-pal`
- Purpose/keys: Paletted DDS decode reference.
- Deps/integration/risks/study: Palette lookup and index expansion guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-pal-ati`
- Purpose/keys: ATI paletted variation decode checksum.
- Deps/integration/risks/study: Vendor variant palette semantics coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgb1555`
- Purpose/keys: RGB1555 uncompressed DDS decode check.
- Deps/integration/risks/study: Bitfield extraction and alpha-bit placement risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgb16`
- Purpose/keys: 16-bit RGB DDS decode reference.
- Deps/integration/risks/study: Validates packed RGB565-like interpretation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgb24`
- Purpose/keys: 24-bit RGB DDS decode checksum.
- Deps/integration/risks/study: Byte-order/padding handling guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgb555`
- Purpose/keys: RGB555 decode oracle.
- Deps/integration/risks/study: Similar packed-bitfield regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgba`
- Purpose/keys: RGBA uncompressed DDS decode checksum.
- Deps/integration/risks/study: Tests alpha channel placement and stride.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgtc1s`
- Purpose/keys: RGTC1 signed decode reference.
- Deps/integration/risks/study: Signed endpoint interpolation correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgtc1u`
- Purpose/keys: RGTC1 unsigned decode reference.
- Deps/integration/risks/study: Unsigned interpolation branch coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgtc2s`
- Purpose/keys: RGTC2 signed two-channel decode checksum.
- Deps/integration/risks/study: Dual-channel signed reconstruction validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgtc2u`
- Purpose/keys: RGTC2 unsigned decode checksum.
- Deps/integration/risks/study: Two-channel unsigned path regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-rgtc2u-xy`
- Purpose/keys: RGTC2 unsigned XY-normal variant (same checksum as BC5 sample).
- Deps/integration/risks/study: Confirms alias/equivalence behavior between format labels.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-uyvy`
- Purpose/keys: DDS UYVY-packed decode checksum.
- Deps/integration/risks/study: Packed YUV422 unpacking and chroma order.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-xbgr`
- Purpose/keys: XBGR layout decode reference.
- Deps/integration/risks/study: Channel byte-order mapping guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-xrgb`
- Purpose/keys: XRGB layout decode reference.
- Deps/integration/risks/study: Distinguishes R/B position from XBGR.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-y`
- Purpose/keys: Luma-only DDS decode checksum.
- Deps/integration/risks/study: Single-plane grayscale decode path.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-ya`
- Purpose/keys: Luma+alpha DDS decode checksum.
- Deps/integration/risks/study: Two-channel unpack and alpha handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-ycocg`
- Purpose/keys: Uncompressed/alternate YCoCg decode reference.
- Deps/integration/risks/study: YCoCg transform correctness guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dds-yuyv`
- Purpose/keys: YUYV-packed DDS decode checksum.
- Deps/integration/risks/study: Packed 4:2:2 chroma ordering validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/delphine-cin-audio`
- Purpose/keys: Delphine CIN audio decode reference, mono PCM 22050 with one large then many 1838-sample packets.
- Deps/integration/risks/study: Demux chunking/timestamp increment guard; risk in chunk-size parsing and long-run packet sequence.

### `sources/multimedia/ffmpeg/tests/ref/fate/delphine-cin-video`
- Purpose/keys: Delphine CIN video decode oracle (`320x160`, `1/12`) with long frame sequence and varied CRCs.
- Deps/integration/risks/study: Decoder stateful update coverage; risk at scene transitions and later frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/deluxepaint-anm`
- Purpose/keys: DeluxePaint ANM decode reference (`320x200`, 30 fps), includes repeated/zero-CRC frames late in stream.
- Deps/integration/risks/study: Tests ANM frame timing and RLE/delta behavior; study repeated zero blocks as edge case.

### `sources/multimedia/ffmpeg/tests/ref/fate/detection_bbox`
- Purpose/keys: API behavior test for detection bbox helpers (`av_detection_bbox_alloc/get/create_side_data`) including classify/source fields.
- Deps/integration/risks/study: Covers libavutil side-data struct semantics; risk in ABI/field-order changes; study expected text outputs per API step.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa1`
- Purpose/keys: DFA video decode checksum set (`640x480`, `16/125`) with 25 frames.
- Deps/integration/risks/study: Baseline DFA codec path; sensitive to bitstream parser and pixel decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa10`
- Purpose/keys: DFA variant decode (`320x200`, `71/1000`) short 8-frame sample.
- Deps/integration/risks/study: Adds small-sample branch coverage for DFA parser.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa11`
- Purpose/keys: DFA variant with 9 frames at same timing (`71/1000`).
- Deps/integration/risks/study: Regression pair with dfa10 for alternate stream features.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa2`
- Purpose/keys: DFA sample (`640x480`, `71/1000`) 17-frame sequence.
- Deps/integration/risks/study: Validates higher-resolution DFA path under different rate.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa3`
- Purpose/keys: DFA sample (`320x200`, `1/10`) 10-frame decode reference.
- Deps/integration/risks/study: Timebase variant coverage for DFA.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa4`
- Purpose/keys: DFA stream (`640x480`, `71/500`) with repeated frame CRC block.
- Deps/integration/risks/study: Exercises repeat-frame handling and still-frame runs.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa5`
- Purpose/keys: DFA sample (`320x200`, `1/10`) 15 frames.
- Deps/integration/risks/study: Additional bitstream variant; monitor frame-count consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa6`
- Purpose/keys: DFA sample (`320x200`, `71/1000`) 12 frames.
- Deps/integration/risks/study: Variant coverage for parser/decode paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa7`
- Purpose/keys: DFA tiny-frame sample (`46x57`) with 12 frames.
- Deps/integration/risks/study: Edge dimensions catch stride/allocator issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa8`
- Purpose/keys: DFA sample (`218x206`) 36-frame decode reference.
- Deps/integration/risks/study: Nonstandard geometry path coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dfa9`
- Purpose/keys: DFA sample (`338x225`) 6-frame decode reference.
- Deps/integration/risks/study: Short stream edge-case coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dict`
- Purpose/keys: Functional tests for `AVDictionary` parse/stringify/set/set_int including escaping/quoting and key-reuse behavior.
- Deps/integration/risks/study: libavutil dict API contract guard; risks from escaping rule tweaks; study roundtrip forms and explicit `ret 0` success markers.

### `sources/multimedia/ffmpeg/tests/ref/fate/dirac`
- Purpose/keys: Dirac decode framecrc reference (`320x240`, 30 fps, SAR 1:1) with 30 frames.
- Deps/integration/risks/study: Baseline Dirac decoder behavior; risk in motion-comp/interp changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/dirac-low-delay`
- Purpose/keys: Dirac low-delay profile decode reference (same geometry/rate) with distinct CRC sequence.
- Deps/integration/risks/study: Covers profile-specific decode path and reorder behavior differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/display`
- Purpose/keys: Matrix-to-rotation utility checks (fixed-point display matrices and derived degrees: -90, 45, 135, -135).
- Deps/integration/risks/study: libavutil display transform math guard; risk in sign conventions and fixed-point scaling.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhd-mbaff`
- Purpose/keys: Single-frame DNxHD MBAFF decode checksum (`1440x1080`, 30000/1001).
- Deps/integration/risks/study: Interlaced MB-affine path coverage; fragile to deinterlace/field interpretation changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-12bit`
- Purpose/keys: Single-frame DNxHR 12-bit decode reference (`1920x1080`).
- Deps/integration/risks/study: High bit-depth decode path and format conversion guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-444`
- Purpose/keys: Single-frame DNxHR 4:4:4 sample (`1920x839`) decode checksum.
- Deps/integration/risks/study: Chroma format + odd-height handling coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-parse`
- Purpose/keys: DNxHR parser stream (`3840x2160`) with 4-frame deterministic CRCs.
- Deps/integration/risks/study: Parser boundary/splitting correctness at UHD sizes.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-prefix1`
- Purpose/keys: DNXHR prefix parsing case with unusual tall geometry (`256x1536`).
- Deps/integration/risks/study: Prefix length/header parsing edge-case coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-prefix2`
- Purpose/keys: Prefix parsing variant (`256x1716`).
- Deps/integration/risks/study: Incremental geometry change checks parser robustness.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-prefix3`
- Purpose/keys: Prefix parsing variant (`256x2048`).
- Deps/integration/risks/study: Large height and frame-size calculations guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-prefix4`
- Purpose/keys: Prefix parsing variant (`256x2160`).
- Deps/integration/risks/study: Near-UHD-height edge for parser calculations.

### `sources/multimedia/ffmpeg/tests/ref/fate/dnxhr-prefix5`
- Purpose/keys: Prefix parsing extreme-height variant (`256x3212`).
- Deps/integration/risks/study: Stresses frame-size arithmetic and buffer allocation.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpcm-idroq`
- Purpose/keys: id RoQ DPCM audio decode reference, stereo PCM 22050 with many fixed-size packets and final short tail.
- Deps/integration/risks/study: DPCM predictor state/timestamp stepping coverage; watch tail packet handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpcm-interplay`
- Purpose/keys: Interplay DPCM stereo decode reference with mostly 1472-sample packets and periodic 1462 packets.
- Deps/integration/risks/study: Tests cadence irregularity and predictor continuity; risk in off-by-one sample counts.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpcm-sierra`
- Purpose/keys: Digest-only oracle for Sierra DPCM path (`a99402e1...`).
- Deps/integration/risks/study: Coarse pass/fail check; limited localization if broken.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpcm-xan`
- Purpose/keys: Digest-only oracle for Xan DPCM path (`b6da8577...`).
- Deps/integration/risks/study: Similar coarse coverage; use with detailed DPCM refs for diagnosis.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpx`
- Purpose/keys: DPX decode checksum (`768x512`) single-frame reference.
- Deps/integration/risks/study: DPX image decode and pixel interpretation guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpx-probe`
- Purpose/keys: Probe/frame metadata reference for DPX: colorspace/range, bt709 primaries, timecode tag + SMPTE 12-1 side data.
- Deps/integration/risks/study: Validates metadata extraction rather than pixel data; risks in tag parsing and side-data formatting.

### `sources/multimedia/ffmpeg/tests/ref/fate/dpxparser`
- Purpose/keys: DPX parser 4-frame decode (`130x130`) with deterministic CRCs.
- Deps/integration/risks/study: Parser stream splitting/iteration coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dss-lp`
- Purpose/keys: DSS LP mode audio decode (mono PCM 8kHz), fixed 240-sample packets.
- Deps/integration/risks/study: Dictation format demux/decode coverage; packet count/timing sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/dss-sp`
- Purpose/keys: DSS SP mode audio decode (mono PCM 11025), fixed 264-sample packets.
- Deps/integration/risks/study: SP profile path and sample-rate-specific stepping check.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxa-feeble`
- Purpose/keys: DXA video decode (`640x480`) with repeated frame pairs (same CRC every two frames).
- Deps/integration/risks/study: Tests frame duplication/timing logic in DXA demux/decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxa-scummvm`
- Purpose/keys: DXA sample (`640x200`, `8333/100000`) with repeated pairs similar to ScummVM content.
- Deps/integration/risks/study: Validates compatibility with ScummVM-produced stream characteristics.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxtory`
- Purpose/keys: Single-frame Dxtory codec decode checksum (`1280x720`).
- Deps/integration/risks/study: Guards dxtory decoder output conversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv-dxt1`
- Purpose/keys: DXV stream using DXT1-like path, single-frame checksum (`1920x1080`).
- Deps/integration/risks/study: DXV block decode baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv-dxt5`
- Purpose/keys: DXV DXT5 variant checksum (same final raw checksum here as dxv-dxt1 sample).
- Deps/integration/risks/study: Ensures variant tag parsing while output remains expected.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv3-dxt1`
- Purpose/keys: DXV3 DXT1 single-frame decode reference.
- Deps/integration/risks/study: Version-specific parser/decoder branch coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv3-dxt5`
- Purpose/keys: DXV3 DXT5 decode reference.
- Deps/integration/risks/study: Confirms DXT5 variant behavior under DXV3 container/bitstream.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv3-ycg6`
- Purpose/keys: DXV3 YCG6 format decode checksum (`256x256`).
- Deps/integration/risks/study: Tests alternate color model conversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv3-yg10`
- Purpose/keys: DXV3 YG10 format decode checksum.
- Deps/integration/risks/study: High-precision luma/chroma path guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/dxv3enc-dxt1`
- Purpose/keys: Encoder-side check: output codec is `dxv` (not raw), packet checksum at `1/1` tb.
- Deps/integration/risks/study: Validates dxv encoder bitstream determinism for one frame.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-cdata`
- Purpose/keys: Digest-only reference for EA cdata path.
- Deps/integration/risks/study: Coarse binary pass/fail; pair with richer EA refs for debugging.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-cmv`
- Purpose/keys: EA CMV video decode oracle (`200x200`, 10 fps) with long framecrc sequence.
- Deps/integration/risks/study: Covers EA CMV codec state across many frames; risk in predictor/state resets.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-mad`
- Purpose/keys: EA MAD video decode reference (`720x496`, `33/1000`) with extended frame list.
- Deps/integration/risks/study: Tests long-running decode stability; repeated CRC blocks at end are key edge markers.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-tgq`
- Purpose/keys: EA TGQ video decode (`208x112`) with initial repeated identical frames then changing content.
- Deps/integration/risks/study: Useful for detecting keyframe/deferred-update handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-tgv-1`
- Purpose/keys: EA TGV variant 1 decode (`320x240`) with long repeated start then dynamic frames.
- Deps/integration/risks/study: Covers one TGV profile’s update cadence and decode state transitions.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-tgv-2`
- Purpose/keys: EA TGV variant 2 decode (`320x200`) consistently changing frame CRCs.
- Deps/integration/risks/study: Complements variant 1; catches profile-specific parser differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/ea-tqi`
- Purpose/keys: EA TQI decode (`400x192`) with initial repeated CRC block then evolving frames.
- Deps/integration/risks/study: Tests TQI decode state initialization and transition correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/enhanced-flv-av1`
- Purpose/keys: Enhanced FLV AV1 demux/decode reference with AV1 extradata, 320x176 stream, many packet sizes/flags.
- Deps/integration/risks/study: Validates enhanced-FLV AV1 signaling + packet timing; sensitive to CTS/DTS mapping and keyframe flag handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/enhanced-flv-hevc`
- Purpose/keys: Enhanced FLV HEVC + AAC A/V reference with md5/filesize, dual stream timebase 1/1000, extradata hashes, negative DTS for video reordering.
- Deps/integration/risks/study: Exercises modern FLV extensions, B-frame timestamping, AAC interleave; high risk around CTS offsets and flag semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/enhanced-flv-hevc-hdr10`
- Purpose/keys: HEVC HDR10(+) metadata probe: verifies frame + HDR side data (mastering display, CLL, SMPTE2094-40) and BT.2020/PQ signaling.
- Deps/integration/risks/study: Critical for HDR metadata propagation through demux/decode; fragile to side-data formatting and units/scales.

### `sources/multimedia/ffmpeg/tests/ref/fate/enhanced-flv-multitrack`
- Purpose/keys: Large multitrack enhanced-FLV reference with 10 streams (H.264/VP9/AV1/HEVC + AAC/Opus/FLAC/AC3, plus duplicate H.264/AAC tracks), extradata hashes, and dense interleave.
- Deps/integration/risks/study: Stress test for stream discovery/order, per-track codec init, and timestamp interleaving; major risk in track index mapping and per-codec parser start-up.

### `sources/multimedia/ffmpeg/tests/ref/fate/enhanced-flv-vp9`
- Purpose/keys: Enhanced FLV VP9 sample with md5/filesize, VP9 extradata and 10 packets.
- Deps/integration/risks/study: Validates VP9-in-FLV extension signaling; small sample primarily catches metadata/parser regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/enhanced-flv-vvc`
- Purpose/keys: Enhanced FLV VVC sample with md5/filesize, VVC extradata, and packet CRC timeline.
- Deps/integration/risks/study: New codec-in-container compatibility guard; risk in evolving VVC bitstream/extradata parsing.

### `sources/multimedia/ffmpeg/tests/ref/fate/eval`
- Purpose/keys: Comprehensive expression evaluator test log for parsing, functions, constants, units, errors, control flow (`while`, `if`), and bit operations.
- Deps/integration/risks/study: Covers `av_expr_parse_and_eval` semantics; highly sensitive to parser grammar and numeric corner-case handling; study expected failures (`nan` + failure lines) as part of contract, not errors.

