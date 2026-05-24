# Research: sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-tinterlace_cvlpf

Source group: `group-023651-ac6ee4d7bb24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-silencedetect`
Purpose: golden metadata trace for `silencedetect` tag emission. Symbols/config: `lavfi.silence_start/end/duration` tags at specific PTS. Dependencies/integration: depends on lavfi audio metadata path and FATE text comparison. Risks/study: timing/rounding changes can break refs even when behavior is acceptable.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-minterpolate-down`
Purpose: verifies downsampled output of `minterpolate`. Symbols/config: `#tb 1/1`, single output frame checksum. Dependencies/integration: motion interpolation filter + framecrc harness. Risks/study: algorithm/rounding tweaks alter checksum.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-minterpolate-up`
Purpose: verifies upsampled/interpolated frame sequence. Symbols/config: `#tb 1/10`, 10 output frames with per-frame CRC. Dependencies/integration: interpolation path at higher FPS. Risks/study: motion estimation changes are checksum-sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-mpdecimate`
Purpose: validates duplicate-frame dropping. Symbols/config: sparse PTS sequence indicates removed frames. Dependencies/integration: `mpdecimate` decision logic + framecrc. Risks/study: threshold logic changes shift kept frame indices.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-mpdecimate-keep`
Purpose: validates `keep` behavior for retained duplicates. Symbols/config: paired repeated checksums/PTS progression. Dependencies/integration: `mpdecimate` keep policy path. Risks/study: cadence rules are brittle to option defaults.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-mpdecimate-keep1`
Purpose: validates stronger keep cadence variant. Symbols/config: stepped PTS with duplicated kept frames. Dependencies/integration: `keep=1`-style logic path. Risks/study: off-by-one in drop windows shows immediately.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-mpdecimate-maxdrop-neg`
Purpose: validates negative/unbounded-style maxdrop behavior. Symbols/config: patterned repetition across blocks then changes. Dependencies/integration: maxdrop branch of `mpdecimate`. Risks/study: long-run cadence regressions likely.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-mpdecimate-maxdrop-pos`
Purpose: validates positive maxdrop cap behavior. Symbols/config: regular stride in kept PTS. Dependencies/integration: bounded-drop branch in `mpdecimate`. Risks/study: rate-control style logic changes affect stride.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-negate`
Purpose: golden output for `negate` video filter over 50 frames. Symbols/config: YUV rawvideo `352x288`, `tb 1/25`, per-frame CRCs. Dependencies/integration: pixel inversion math + framecrc. Risks/study: colorspace path changes alter all hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-null`
Purpose: identity baseline (`null`) as MD5 sentinel. Symbols/config: single label+hash line. Dependencies/integration: used to prove no-op transform stability. Risks/study: pipeline/container formatting drift can invalidate hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay`
Purpose: core overlay compositing reference in YUV path. Symbols/config: 50-frame CRC sequence at `352x288`. Dependencies/integration: alpha blend/composition + format negotiation. Risks/study: blend rounding or chroma siting changes break refs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay-dvdsub-2397`
Purpose: mixed-stream overlay regression with DVD sub + audio/video mux timing. Symbols/config: video `tb 100/2997`, interleaved DTS audio packets and many CRC rows. Dependencies/integration: subtitle-to-video overlay scheduling with A/V sync. Risks/study: timestamp rescaling or packet interleave logic is highly brittle.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_gbrap_gbrap`
Purpose: overlay in planar GBR + alpha both inputs. Symbols/config: single-frame `128x128` CRC. Dependencies/integration: RGB planar alpha compositing path. Risks/study: channel-order mistakes are caught here.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_gbrp_gbrap`
Purpose: overlay mixing non-alpha base and alpha overlay in GBR. Symbols/config: one `128x128` CRC, size reflects format. Dependencies/integration: implicit alpha handling/format conversion. Risks/study: alpha premultiply assumptions may regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_rgb`
Purpose: overlay in packed RGB pipeline. Symbols/config: 50-frame RGB CRC sequence (`size 304128`). Dependencies/integration: packed RGB blender path. Risks/study: packed stride/channel-order regressions likely.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_rgb_rgba`
Purpose: RGB base + RGBA overlay variant. Symbols/config: one `128x128` frame CRC. Dependencies/integration: packed RGB with alpha source path. Risks/study: alpha channel extraction errors surface here.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_rgba_rgba`
Purpose: RGBA-on-RGBA compositing baseline. Symbols/config: one-frame CRC with 4-byte/pixel size. Dependencies/integration: full-alpha packed path. Risks/study: premultiply/unpremultiply changes can shift checksum.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv420`
Purpose: YUV420 overlay baseline across many frames. Symbols/config: `352x288`, 50 frame CRC entries. Dependencies/integration: subsampled chroma compositing. Risks/study: chroma interpolation/placement is sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv420_yuva420`
Purpose: alpha-enabled YUVA overlay onto YUV420 base. Symbols/config: one `128x128` CRC. Dependencies/integration: YUV420 + alpha compositing. Risks/study: plane alignment bugs are possible.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv420p10`
Purpose: 10-bit YUV420 overlay coverage. Symbols/config: three CRC frames, doubled payload size. Dependencies/integration: high-bit-depth blend math. Risks/study: bit-depth scaling/rounding regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv422`
Purpose: YUV422 overlay baseline. Symbols/config: 50 CRC frames, `size 304128`. Dependencies/integration: horizontal chroma subsampling blend path. Risks/study: chroma horizontal offset mistakes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv422_yuva422`
Purpose: YUVA422 overlay onto YUV422. Symbols/config: one-frame CRC at `128x128`. Dependencies/integration: 4:2:2 alpha compositing branch. Risks/study: alpha/chroma plane coupling errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv422p10`
Purpose: 10-bit YUV422 overlay check. Symbols/config: three output frame CRCs. Dependencies/integration: high-bit-depth 4:2:2 compositor. Risks/study: quantization drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv444`
Purpose: YUV444 overlay baseline. Symbols/config: 50-frame CRC sequence, full chroma resolution. Dependencies/integration: per-pixel blend path without subsampling shortcuts. Risks/study: blend coefficient updates change all frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv444_yuva444`
Purpose: YUVA444 overlay variant. Symbols/config: single `128x128` CRC. Dependencies/integration: full-res alpha planes. Risks/study: alpha plane indexing bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuv444p10`
Purpose: 10-bit YUV444 overlay check. Symbols/config: three CRC frames with large payload. Dependencies/integration: full-res high-depth compositor. Risks/study: bit-depth normalization issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuva420_yuva420`
Purpose: yuva420-on-yuva420 compositing identity/alpha behavior. Symbols/config: one-frame CRC. Dependencies/integration: alpha-preserving overlay path. Risks/study: output alpha compositing policy changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuva422_yuva422`
Purpose: yuva422-on-yuva422 compositing variant. Symbols/config: one-frame CRC. Dependencies/integration: 4:2:2 alpha pipeline. Risks/study: chroma/alpha sampling mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-overlay_yuva444_yuva444`
Purpose: yuva444-on-yuva444 compositing variant. Symbols/config: one-frame CRC. Dependencies/integration: full-res alpha overlay. Risks/study: exact blend formula drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pad`
Purpose: pad filter MD5 reference. Symbols/config: single label/hash. Dependencies/integration: frame geometry/padding fill logic. Risks/study: default color or rounding changes break hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pal100bars`
Purpose: PAL 100% color bars generator reference. Symbols/config: constant CRC repeated across 5 frames. Dependencies/integration: testsrc palette generator path. Risks/study: generator constants must remain stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pal75bars`
Purpose: PAL 75% color bars generator reference. Symbols/config: constant 5-frame CRC pattern. Dependencies/integration: alternate amplitude bars generation. Risks/study: coefficient changes alter CRC.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-palettegen-1`
Purpose: palette generation baseline scenario 1. Symbols/config: single `16x16` palette frame CRC. Dependencies/integration: `palettegen` quantization path. Risks/study: median-cut/tie-break changes alter palette.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-palettegen-2`
Purpose: palette generation baseline scenario 2. Symbols/config: single `16x16` palette CRC, different hash from case 1. Dependencies/integration: alternate config path in `palettegen`. Risks/study: option-default drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-paletteuse-bayer`
Purpose: palette application with Bayer dithering reference sequence. Symbols/config: 71 CRC frames at `320x180`. Dependencies/integration: `paletteuse` Bayer dither engine. Risks/study: dither matrix or seed changes strongly affect outputs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-paletteuse-bayer0`
Purpose: Bayer mode variant (`bayer_scale`/strength change) reference. Symbols/config: same frame count/resolution, different CRC stream. Dependencies/integration: alternate Bayer branch. Risks/study: parameter interpretation regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-paletteuse-nodither`
Purpose: no-dither quantization reference for `paletteuse`. Symbols/config: 71-frame CRC stream. Dependencies/integration: nearest-color/noise-free path. Risks/study: quantizer tie-break behavior can shift hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-paletteuse-sierra2_4a`
Purpose: Sierra2_4A dithering reference sequence. Symbols/config: 71-frame CRC stream. Dependencies/integration: error-diffusion branch. Risks/study: diffusion kernel changes ripple across all frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-downmix1`
Purpose: audio downmix reference to stereo. Symbols/config: `pcm_s16le`, `44100 Hz`, `4096`-sample packets. Dependencies/integration: `pan` matrixing and channel map resolver. Risks/study: coefficient normalization can alter checksums.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-downmix2`
Purpose: downmix/reference to 5-channel layout. Symbols/config: larger packet byte size (`40960`) for 5 channels. Dependencies/integration: `pan` multi-output routing path. Risks/study: layout naming/parsing changes can break.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-mono1`
Purpose: mono extraction/remix reference variant 1. Symbols/config: mono layout, 20 audio packets. Dependencies/integration: `pan` single-channel matrix path. Risks/study: channel-selection default changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-mono2`
Purpose: mono conversion variant 2 (`1 channels` naming). Symbols/config: same structure with distinct CRCs. Dependencies/integration: layout alias handling in `pan`. Risks/study: channel-layout alias resolution regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-stereo1`
Purpose: stereo remix reference variant 1. Symbols/config: stereo `s16le`, 20 packet CRCs. Dependencies/integration: standard two-channel matrixing path. Risks/study: coefficient precision changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-stereo2`
Purpose: stereo remix variant 2. Symbols/config: same packetization with different CRC stream. Dependencies/integration: alternative coefficient map. Risks/study: matrix parser behavior drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-stereo3`
Purpose: stereo remix variant 3. Symbols/config: distinct CRC sequence, same container metadata. Dependencies/integration: additional pan expression coverage. Risks/study: expression evaluator changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-stereo4`
Purpose: stereo remix variant 4 (`2 channels` name form). Symbols/config: same packet sizing as stereo refs. Dependencies/integration: layout alias normalization path. Risks/study: naming/stringification differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-upmix1`
Purpose: upmix reference to 4 channels. Symbols/config: packet size doubles vs stereo. Dependencies/integration: channel replication/zero-fill rules in `pan`. Risks/study: silent-channel policy changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pan-upmix2`
Purpose: upmix reference to 9 channels. Symbols/config: packet size `73728` confirms 9ch output. Dependencies/integration: high-channel-count matrixing path. Risks/study: rare-layout handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-phase`
Purpose: `phase` video filter reference over 50 frames. Symbols/config: `352x288` YUV CRC timeline. Dependencies/integration: field-phase correction logic. Risks/study: interlacing/phase detection tweaks impact checksums.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixdesc-*` (each listed file, manifest order)
For each `filter-pixdesc-<fmt>` file below: Purpose is a golden MD5 for the `pixdesc` filter output for that exact pixel format; symbols/config are only `<test-name> <hash>` (no frame metadata); dependency/integration is lavfi pixel-format descriptor tables + FATE md5 comparator; risks/study are descriptor-field/order/endian/alias updates causing intentional hash churn.

**files covered in order:**  
`filter-pixdesc-0bgr`, `0rgb`, `abgr`, `argb`, `ayuv`, `ayuv64be`, `ayuv64le`, `bgr0`, `bgr24`, `bgr444be`, `bgr444le`, `bgr48be`, `bgr48le`, `bgr4_byte`, `bgr555be`, `bgr555le`, `bgr565be`, `bgr565le`, `bgr8`, `bgra`, `bgra64be`, `bgra64le`, `gbrap`, `gbrap10be`, `gbrap10le`, `gbrap12be`, `gbrap12le`, `gbrap14be`, `gbrap14le`, `gbrap16be`, `gbrap16le`, `gbrapf32be`, `gbrapf32le`, `gbrp`, `gbrp10be`, `gbrp10le`, `gbrp10msbbe`, `gbrp10msble`, `gbrp12be`, `gbrp12le`, `gbrp12msbbe`, `gbrp12msble`, `gbrp14be`, `gbrp14le`, `gbrp16be`, `gbrp16le`, `gbrp9be`, `gbrp9le`, `gbrpf32be`, `gbrpf32le`, `gray`, `gray10be`, `gray10le`, `gray10msbbe`, `gray10msble`, `gray12be`, `gray12le`, `gray12msbbe`, `gray12msble`, `gray14be`, `gray14le`, `gray16be`, `gray16le`, `gray9be`, `gray9le`, `grayf32be`, `grayf32le`, `monob`, `monow`, `nv12`, `nv16`, `nv20be`, `nv20le`, `nv21`, `nv24`, `nv42`, `p010be`, `p010le`, `p012be`, `p012le`, `p016be`, `p016le`, `p210be`, `p210le`, `p212be`, `p212le`, `p216be`, `p216le`, `p410be`, `p410le`, `p412be`, `p412le`, `p416be`, `p416le`, `rgb0`, `rgb24`, `rgb444be`, `rgb444le`, `rgb48be`, `rgb48le`, `rgb4_byte`, `rgb555be`, `rgb555le`, `rgb565be`, `rgb565le`, `rgb8`, `rgba`, `rgba64be`, `rgba64le`, `uyva`, `uyvy422`, `v30xle`, `vuya`, `vuyx`, `vyu444`, `x2bgr10le`, `x2rgb10le`, `xv30le`, `xv36be`, `xv36le`, `xv48be`, `xv48le`, `xyz12be`, `xyz12le`, `y210le`, `y212le`, `y216le`, `ya16be`, `ya16le`, `ya8`, `yuv410p`, `yuv411p`, `yuv420p`, `yuv420p10be`, `yuv420p10le`, `yuv420p12be`, `yuv420p12le`, `yuv420p14be`, `yuv420p14le`, `yuv420p16be`, `yuv420p16le`, `yuv420p9be`, `yuv420p9le`, `yuv422p`, `yuv422p10be`, `yuv422p10le`, `yuv422p12be`, `yuv422p12le`, `yuv422p14be`, `yuv422p14le`, `yuv422p16be`, `yuv422p16le`, `yuv422p9be`, `yuv422p9le`, `yuv440p`, `yuv440p10be`, `yuv440p10le`, `yuv440p12be`, `yuv440p12le`, `yuv444p`, `yuv444p10be`, `yuv444p10le`, `yuv444p10msbbe`, `yuv444p10msble`, `yuv444p12be`, `yuv444p12le`, `yuv444p12msbbe`, `yuv444p12msble`, `yuv444p14be`, `yuv444p14le`, `yuv444p16be`, `yuv444p16le`, `yuv444p9be`, `yuv444p9le`, `yuva420p`, `yuva420p10be`, `yuva420p10le`, `yuva420p16be`, `yuva420p16le`, `yuva420p9be`, `yuva420p9le`, `yuva422p`, `yuva422p10be`, `yuva422p10le`, `yuva422p12be`, `yuva422p12le`, `yuva422p16be`, `yuva422p16le`, `yuva422p9be`, `yuva422p9le`, `yuva444p`, `yuva444p10be`, `yuva444p10le`, `yuva444p12be`, `yuva444p12le`, `yuva444p16be`, `yuva444p16le`, `yuva444p9be`, `yuva444p9le`, `yuvj411p`, `yuvj420p`, `yuvj422p`, `yuvj440p`, `yuvj444p`, `yuyv422`, `yvyu422`.

---

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixelize-avg`
Purpose: MD5 oracle for `pixelize` average mode. Symbols/config: single label/hash. Dependencies/integration: block reducer in avg mode. Risks/study: block-edge handling changes hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixelize-max`
Purpose: MD5 oracle for `pixelize` max mode. Symbols/config: single hash line. Dependencies/integration: max-aggregation branch. Risks/study: tie behavior and per-plane selection.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixelize-min`
Purpose: MD5 oracle for `pixelize` min mode. Symbols/config: single hash line. Dependencies/integration: min-aggregation branch. Risks/study: signed/unsigned compare mistakes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-copy`
Purpose: per-format identity transform matrix for `copy`. Symbols/config: huge `<fmt> <md5>` table. Dependencies/integration: generic frame copy across pix_fmts. Risks/study: any plane packing/stride bug shows as format-specific mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-crop`
Purpose: per-format crop behavior matrix. Symbols/config: `<fmt> <md5>` table. Dependencies/integration: crop filter + format-specific line-size/offset logic. Risks/study: subsampling-aware crop math errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-field`
Purpose: per-format `field` filter output matrix. Symbols/config: format/hash mapping table. Dependencies/integration: field extraction/interlaced path by format. Risks/study: parity and plane offset bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-fieldmatch`
Purpose: limited-format fieldmatch support matrix (`yuv410p..yuv444p`). Symbols/config: 5 hash lines only. Dependencies/integration: verifies supported formats and deterministic output. Risks/study: support expansion requires ref updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-fieldorder`
Purpose: per-format fieldorder transform matrix. Symbols/config: many format/hash pairs. Dependencies/integration: field order swap logic across pixel layouts. Risks/study: interlaced metadata+data handling drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-hflip`
Purpose: horizontal flip matrix across formats. Symbols/config: extensive format/hash map. Dependencies/integration: scanline reversal per plane/packing. Risks/study: byte-group reversal bugs in packed 10/12-bit formats.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-histeq`
Purpose: histogram equalization support subset regression. Symbols/config: only RGB-family formats listed with hashes. Dependencies/integration: ensures format gating and output stability. Risks/study: LUT precision tweaks shift hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-il`
Purpose: interleave/deinterleave-related (`il`) matrix per format. Symbols/config: format/hash table. Dependencies/integration: format-specific plane interleaving paths. Risks/study: endian/packing subtleties.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-kerndeint`
Purpose: `kerndeint` support matrix (small subset). Symbols/config: limited format/hash lines. Dependencies/integration: deinterlacer format constraints. Risks/study: filter enable/disable support changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-lut`
Purpose: `lut` filter matrix for supported formats. Symbols/config: mixed RGB/YUV/alpha format hash table. Dependencies/integration: per-plane LUT application correctness. Risks/study: component range/scaling bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-null`
Purpose: per-format no-op (`null`) matrix baseline. Symbols/config: same style as `copy` table. Dependencies/integration: validates pass-through by format. Risks/study: negotiation/auto-convert side effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-pad`
Purpose: per-format pad filter matrix. Symbols/config: format/hash table with broad but not all formats. Dependencies/integration: border fill + stride padding correctness. Risks/study: chroma-plane padding mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-pullup`
Purpose: pullup filter output matrix on compatible YUV formats. Symbols/config: small format/hash list. Dependencies/integration: cadence reconstruction path. Risks/study: cadence detection heuristics drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-rotate`
Purpose: rotate filter matrix on selected formats. Symbols/config: format/hash table (subset). Dependencies/integration: dimension/stride transposition by format. Risks/study: odd-dimension and subsampling edge handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-scale`
Purpose: large cross-format scale regression matrix. Symbols/config: broad format/hash list covering packed/planar/high-bit-depth. Dependencies/integration: swscale + lavfi negotiation correctness. Risks/study: swscale algorithm or rounding changes create wide churn.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-super2xsai`
Purpose: `super2xsai` support matrix (RGB-focused formats). Symbols/config: subset table with packed RGB variants. Dependencies/integration: scaler algorithm compatibility set. Risks/study: unsupported format handling and algorithm revisions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-swapuv`
Purpose: swap U/V chroma planes matrix. Symbols/config: YUV-family format/hash table. Dependencies/integration: chroma plane index manipulation across bit depths. Risks/study: endian and packed-plane confusion.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-tinterlace_cvlpf`
Purpose: `tinterlace` CVLPF mode format matrix. Symbols/config: YUV/gray/yuva hash map. Dependencies/integration: interlace low-pass mode correctness by format. Risks/study: filter kernel changes ripple.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-tinterlace_merge`
Purpose: `tinterlace` merge mode matrix. Symbols/config: similar supported-format hash map. Dependencies/integration: field merge path across depths/layouts. Risks/study: field alignment and output height logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-tinterlace_pad`
Purpose: `tinterlace` pad mode matrix. Symbols/config: format/hash table. Dependencies/integration: padded field insertion path. Risks/study: padding color/line placement sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-tinterlace_vlpf`
Purpose: `tinterlace` VLPF mode matrix. Symbols/config: supported format hashes. Dependencies/integration: vertical low-pass interlace path. Risks/study: kernel coefficient drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-transpose`
Purpose: transpose matrix across many formats. Symbols/config: large format/hash list. Dependencies/integration: dimension swap and plane remap correctness. Risks/study: packed format pixel grouping errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pixfmts-vflip`
Purpose: vertical flip matrix across formats. Symbols/config: broad format/hash map. Dependencies/integration: line-order reversal per plane. Risks/study: negative stride and alignment bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-pp7`
Purpose: `pp7` denoise/postprocess reference. Symbols/config: first output starts at PTS 1, 5 frames total. Dependencies/integration: postproc filter path + framecrc. Risks/study: threshold/kernel changes alter CRCs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-blockdetect-yuv`
Purpose: objective `blockdetect` metric reference. Symbols/config: per-frame `lavfi.block` floats with PTS. Dependencies/integration: refcmp metadata emission path. Risks/study: float precision/output formatting sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-blurdetect-yuv`
Purpose: `blurdetect` metric reference. Symbols/config: `lavfi.blur` per frame. Dependencies/integration: blur metric computation and metadata printer. Risks/study: kernel changes/precision drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-psnr-rgb`
Purpose: RGB PSNR reference metrics. Symbols/config: per-channel MSE/PSNR and average values. Dependencies/integration: psnr filter math and metadata labels. Risks/study: channel weighting or float formatting changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-psnr-yuv`
Purpose: YUV PSNR reference metrics. Symbols/config: `mse/psnr` for Y/U/V and average. Dependencies/integration: YUV-specific weighting path. Risks/study: chroma subsampling weighting differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-siti-yuv`
Purpose: SI/TI metric regression reference. Symbols/config: per-frame `lavfi.siti.si` and `.ti`. Dependencies/integration: spatio-temporal activity metric implementation. Risks/study: edge detector or normalization changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-ssim-rgb`
Purpose: RGB SSIM metric reference. Symbols/config: R/G/B/All + dB per frame. Dependencies/integration: SSIM filter and metadata writer. Risks/study: windowing/rounding updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-ssim-yuv`
Purpose: YUV SSIM metric reference. Symbols/config: Y/U/V/All + dB sequence. Dependencies/integration: SSIM with YUV planes. Risks/study: plane weighting differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-xpsnr-rgb`
Purpose: RGB XPSNR metric reference. Symbols/config: `lavfi.xpsnr.xpsnr.{r,g,b}` per frame. Dependencies/integration: experimental perceptual metric path. Risks/study: model/constant changes likely churn.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-refcmp-xpsnr-yuv`
Purpose: YUV XPSNR metric reference. Symbols/config: per-plane xpsnr values. Dependencies/integration: YUV branch of xpsnr implementation. Risks/study: perceptual model revisions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-removegrain-mode-00` through `...-24`
Purpose: one-frame CRC oracle per `removegrain` mode variant (25 modes). Symbols/config: each file has same video metadata, single frame, distinct CRC (except noted equalities like mode 11/12). Dependencies/integration: mode-switch logic coverage for `removegrain`. Risks/study: any neighborhood rule tweak changes specific mode refs; equal hashes across modes are useful invariants to monitor.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc`
Purpose: base RGB test pattern generator reference. Symbols/config: 5 identical-frame CRCs at `320x240`. Dependencies/integration: source generator determinism. Risks/study: generator constant changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc-gbrap`
Purpose: `rgbtestsrc` converted/generated as `gbrap`. Symbols/config: constant CRC repeated for 5 frames, larger frame size. Dependencies/integration: colorspace/format output path. Risks/study: channel order/alpha fill issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc-gbrap12`
Purpose: 12-bit `gbrap` testsrc reference. Symbols/config: constant 5-frame CRC, doubled payload. Dependencies/integration: high-bit-depth generator path. Risks/study: bit packing precision.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc-gbrp`
Purpose: planar RGB (`gbrp`) testsrc reference. Symbols/config: stable repeated CRC. Dependencies/integration: planar RGB path determinism. Risks/study: plane order mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc-gbrp12`
Purpose: 12-bit planar RGB testsrc reference. Symbols/config: repeated CRC, 460800-byte frames. Dependencies/integration: high-bit-depth planar pipeline. Risks/study: scaling/quantization constants.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc-rgba`
Purpose: RGBA testsrc reference. Symbols/config: repeated CRCs with alpha plane present. Dependencies/integration: alpha initialization path. Risks/study: alpha default value changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-rgbtestsrc-x2rgb10le`
Purpose: packed 10-bit RGB testsrc reference. Symbols/config: repeated CRC with `x2rgb10le` payload size. Dependencies/integration: packed 10-bit writer path. Risks/study: packing endian/bitfield errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-scale-premultiply`
Purpose: scale + premultiply-alpha regression sequence. Symbols/config: 10 RGBA frames with CRCs. Dependencies/integration: scaler + alpha premultiplication interplay. Risks/study: order-of-operations and alpha math drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-scale200`
Purpose: legacy scale test MD5 sentinel (`scale200`). Symbols/config: single label/hash. Dependencies/integration: fixed scenario in scale tests. Risks/study: swscale changes require synchronized ref refresh.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-scale2ref_keep_aspect`
Purpose: `scale2ref` keep-aspect checksum trace. Symbols/config: framecrc v2 header, output `160x120`, 5 hashes. Dependencies/integration: two-input scaling with aspect preservation rules. Risks/study: aspect rounding policy changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-scale500`
Purpose: second legacy scale MD5 sentinel (`scale500`). Symbols/config: single label/hash. Dependencies/integration: alternate fixed scale scenario. Risks/study: same swscale sensitivity as `scale200`.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-scalechroma`
Purpose: chroma-scaling regression over 25 frames. Symbols/config: YUV framecrc sequence at `352x288`. Dependencies/integration: chroma plane resampling path. Risks/study: chroma siting/filter kernel changes cause broad checksum churn.

---

Study note across this whole group: these are reference artifacts, not implementations. Best follow-up is mapping each reference file to its generating FATE rule (`tests/fate/filter-*.mak`) and related filter source so checksum/metric diffs can be triaged quickly when behavior changes.

