# Research: sources/multimedia/ffmpeg/tests/ref/lavf/zip16.gbrapf32le.exr

Source group: `group-023676-02d0234223e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/ref/lavf/aiff`
- **Purpose/role:** Golden reference for lavf AIFF muxing output verification.
- **Key refs:** MD5 `655b5bd68e7a59599ab6663de0015324`, size `88284`, CRC `0x3a1da17e`.
- **Deps/integration:** Used by FATE `lavf` comparison logic against `tests/data/lavf/lavf.aiff`.
- **Risks/study notes:** Same CRC appears in several PCM-container refs, suggesting identical decoded payload across containers.

## `sources/multimedia/ffmpeg/tests/ref/lavf/al`
- **Purpose/role:** Golden reference for `.al` mux output.
- **Key refs:** MD5 `652d96e474869ddb01403743deb35117`, size `44100`, CRC `0xf9643112`.
- **Deps/integration:** Consumed by lavf FATE hash/size checks.
- **Risks/study notes:** Small binary reference; fragile to encoder/muxer default changes.

## `sources/multimedia/ffmpeg/tests/ref/lavf/apng`
- **Purpose/role:** Reference for APNG muxing (animated PNG stream).
- **Key refs:** MD5 `963d078c8702a77b362c5b7c508fa447`, size `3911913`, CRC `0x87b3c15f`.
- **Deps/integration:** Compared against generated `lavf.apng`.
- **Risks/study notes:** Large output; sensitive to frame ordering/chunk writing behavior.

## `sources/multimedia/ffmpeg/tests/ref/lavf/apng.png`
- **Purpose/role:** Reference for PNG image mux path tied to APNG-related coverage.
- **Key refs:** MD5 `7dc975747cdcfc3d6a2586a6229767f4`, size `156647`, CRC `0xd8c7b7a1`.
- **Deps/integration:** FATE image output check.
- **Risks/study notes:** PNG chunk/metadata differences can break MD5 while image may still decode.

## `sources/multimedia/ffmpeg/tests/ref/lavf/asf`
- **Purpose/role:** ASF container mux regression baseline.
- **Key refs:** MD5 `776cd99d73857d4ef824e3936c6a0932`, size `333585`, CRC `0xf6340a10`.
- **Deps/integration:** lavf FATE comparator.
- **Risks/study notes:** ASF header/index layout changes commonly invalidate binary fingerprints.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ast`
- **Purpose/role:** AST audio container reference.
- **Key refs:** MD5 `2b5c8870fbf4e469e30161921d357064`, size `176816`, CRC `0xe61e3bd0`.
- **Deps/integration:** Target file under `tests/data/lavf/lavf.ast`.
- **Risks/study notes:** Audio packetization defaults can alter size/hash.

## `sources/multimedia/ffmpeg/tests/ref/lavf/au`
- **Purpose/role:** AU mux baseline.
- **Key refs:** MD5 `5228ad3783888c45a08dac5ab6118794`, size `88240`, CRC `0x3a1da17e`.
- **Deps/integration:** FATE lavf binary/CRC reference.
- **Risks/study notes:** Shares payload CRC with AIFF/CAF/WAV family refs.

## `sources/multimedia/ffmpeg/tests/ref/lavf/avi`
- **Purpose/role:** AVI mux regression reference.
- **Key refs:** MD5 `ab696052289d8dfea193e4cf94a94a6f`, size `330814`, CRC `0xec6c3c68`.
- **Deps/integration:** Compared in lavf test run.
- **Risks/study notes:** Index interleaving or RIFF padding changes are high-churn points.

## `sources/multimedia/ffmpeg/tests/ref/lavf/bmp`
- **Purpose/role:** Image-sequence BMP mux output reference.
- **Key refs:** MD5 `71f4d64a6b3c71f43a4eff526f84841c`, size `304182`, CRC `0xe6c71946`.
- **Deps/integration:** Pattern path `tests/data/images/bmp/%02d.bmp`.
- **Risks/study notes:** Sequence tests depend on deterministic frame naming/order.

## `sources/multimedia/ffmpeg/tests/ref/lavf/caf`
- **Purpose/role:** CAF container reference.
- **Key refs:** MD5 `c3c38cba600722c87c0e75bd0688b7fc`, size `88323`, CRC `0x3a1da17e`.
- **Deps/integration:** lavf FATE baseline.
- **Risks/study notes:** Header metadata differences can break MD5 even with same decoded PCM.

## `sources/multimedia/ffmpeg/tests/ref/lavf/dfpwm`
- **Purpose/role:** DFPWM muxing reference.
- **Key refs:** MD5 `5f070e76586d0ddac277ad10dfd43d7e`, size `5513`, CRC `0x21dfe683`.
- **Deps/integration:** Validates niche audio format support.
- **Risks/study notes:** Very small artifact; even tiny bitstream changes are obvious.

## `sources/multimedia/ffmpeg/tests/ref/lavf/dpx`
- **Purpose/role:** DPX image-sequence reference.
- **Key refs:** MD5 `1ac8708e2d140b63915f0abfbdeb953f`, size `305792`, CRC `0x6da01946`.
- **Deps/integration:** Uses `%02d.dpx` sequence path.
- **Risks/study notes:** DPX header field defaults/endianness can alter fingerprints.

## `sources/multimedia/ffmpeg/tests/ref/lavf/drawvg.all`
- **Purpose/role:** Script-style reference corpus for drawvg interpreter translation behavior.
- **Key symbols/config:** Exercises commands: gradients, colorstops, path ops (`M/l/h/v/z`), transforms, dashes, procedures, variables, conditions/repeat, metadata (`getmetadata`), color defs (`defrgba/defhsla`).
- **Deps/integration:** Used by `make fate-filter-drawvg-interpreter`; depends on drawvg parser/interpreter and cairo backend mapping.
- **Risks/study notes:** High semantic coverage; parser grammar or execution-order changes can break many expectations at once.

## `sources/multimedia/ffmpeg/tests/ref/lavf/drawvg.video`
- **Purpose/role:** Minimal drawvg render script for video-path test.
- **Key symbols/config:** `setvar pixel (p(10,10))`, square path, `setcolor pixel`, `fill`.
- **Deps/integration:** Used by `make fate-filter-drawvg-video`.
- **Risks/study notes:** Validates sampling + fill pipeline; coordinate or pixel-read semantics are sensitive.

## `sources/multimedia/ffmpeg/tests/ref/lavf/dv`
- **Purpose/role:** DV mux baseline (generic).
- **Key refs:** MD5 `2fb332aab8f2ba9c33b1b2368194392a`, size `3600000`, CRC `0xbdaf7f52`.
- **Deps/integration:** FATE lavf compare file.
- **Risks/study notes:** DV block formatting must remain deterministic.

## `sources/multimedia/ffmpeg/tests/ref/lavf/dv_ntsc`
- **Purpose/role:** NTSC-specific DV baseline.
- **Key refs:** MD5 `d28a4c67aa8e3413458de9ca7e6f00ed`, size `3480000`, CRC `0xaa69ba6a`.
- **Deps/integration:** Variant coverage for frame-rate/geometry differences.
- **Risks/study notes:** Guards against regressions hidden by PAL-only testing.

## `sources/multimedia/ffmpeg/tests/ref/lavf/dv_pal`
- **Purpose/role:** PAL-specific DV baseline.
- **Key refs:** MD5 `7830f9c6716ceb6011f865f1e521b951`, size `3600000`, CRC `0xd428d3ee`.
- **Deps/integration:** Complement to NTSC variant.
- **Risks/study notes:** Region-standard differences are explicit test dimensions.

## `sources/multimedia/ffmpeg/tests/ref/lavf/flm`
- **Purpose/role:** FLM muxing baseline.
- **Key refs:** MD5 `ef4783171ebbc38855331c9ead978322`, size `10137636`, CRC `0xcdf15757`.
- **Deps/integration:** lavf FATE reference.
- **Risks/study notes:** Large output; indexing/timestamp changes can cascade.

## `sources/multimedia/ffmpeg/tests/ref/lavf/flv`
- **Purpose/role:** FLV mux baseline.
- **Key refs:** MD5 `0d229f87b3aad778074ace499359d137`, size `329554`, CRC `0x4eac88c5`.
- **Deps/integration:** Compared in FATE lavf.
- **Risks/study notes:** Tag ordering/metadata writes are common breakpoints.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrap.fits`
- **Purpose/role:** FITS output reference for `gbrap` pixel format.
- **Key refs:** MD5 `d953a6a2c719de9d922d0624a7eb796b`, size `10224000`, CRC `0x883af247`.
- **Deps/integration:** Pixel-format + container cross-validation.
- **Risks/study notes:** Plane order/alpha handling is the key invariant.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrap16be.fits`
- **Purpose/role:** FITS reference for `gbrap16be`.
- **Key refs:** MD5 `e9a04d25104fc43ddc62b58eb33ecd08`, size `20376000`, CRC `0xa981271b`.
- **Deps/integration:** Validates 16-bit big-endian planar+alpha writes.
- **Risks/study notes:** Endianness regressions are primary risk.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrp.fits`
- **Purpose/role:** FITS reference for `gbrp`.
- **Key refs:** MD5 `3952247f7f9669f968826c909852bbd7`, size `7704000`, CRC `0x80745c5e`.
- **Deps/integration:** Used for planar RGB non-alpha path.
- **Risks/study notes:** Distinguishes planar RGB from packed conversions.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrp10le.dpx`
- **Purpose/role:** DPX sequence reference for `gbrp10le`.
- **Key refs:** MD5 `79aa69bb78c4422a883a7d2323f6b066`, size `407168`, CRC `0xe6663fba`.
- **Deps/integration:** `%02d.gbrp10le.dpx` image sequence check.
- **Risks/study notes:** 10-bit packing behavior is critical.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrp12le.dpx`
- **Purpose/role:** DPX sequence reference for `gbrp12le`.
- **Key refs:** MD5 `6969191e30f9f8b0d895784dc4d07f96`, size `609920`, CRC `0x1c755633`.
- **Deps/integration:** 12-bit path validation.
- **Risks/study notes:** Bit-depth-specific serialization can regress independently.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrp16be.fits`
- **Purpose/role:** FITS reference for `gbrp16be`.
- **Key refs:** MD5 `caf72fec125df9c7a1d59c9d1bc70b80`, size `15336000`, CRC `0x9573fb2b`.
- **Deps/integration:** Big-endian planar RGB test path.
- **Risks/study notes:** Byte order and scaling invariants.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrpf32be.pfm`
- **Purpose/role:** PFM sequence reference for float planar RGB (BE).
- **Key refs:** MD5 `4ac5ecc53ff2ca0c9360031ea4c13236`, size `1216532`, CRC `0x4b73053f`.
- **Deps/integration:** `%02d.gbrpf32be.pfm`.
- **Risks/study notes:** Floating-point endian/sign conventions can be subtle.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gbrpf32le.pfm`
- **Purpose/role:** PFM sequence reference for float planar RGB (LE).
- **Key refs:** MD5 `887bd04126ce36509578c51e692f3d62`, size `1216533`, CRC `0x95e1053f`.
- **Deps/integration:** LE variant companion test.
- **Risks/study notes:** 1-byte size delta vs BE is expected in header/sign metadata conventions.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gif`
- **Purpose/role:** GIF mux baseline.
- **Key refs:** MD5 `e35f5ea283bbcb249818e0078ec72664`, size `2011766`, CRC `0x37f4d323`.
- **Deps/integration:** FATE animated image mux verification.
- **Risks/study notes:** Palette generation and frame disposal are sensitive.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray.fits`
- **Purpose/role:** FITS grayscale baseline.
- **Key refs:** MD5 `e690dc6db533b87f5f843737007ed070`, size `2664000`, CRC `0x7aa0122f`.
- **Deps/integration:** Gray pixel-format regression coverage.
- **Risks/study notes:** Grayscale pathway consistency shared with gray y4m/pipe refs.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray.pam`
- **Purpose/role:** PAM sequence ref for gray pixel format.
- **Key refs:** MD5 `35cb9e42b2d3181be494f8693af1ddea`, size `101445`, CRC `0x0ff205be`.
- **Deps/integration:** `%02d.gray.pam` pattern.
- **Risks/study notes:** Header/value scaling consistency check.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray.xwd`
- **Purpose/role:** XWD sequence ref for gray format.
- **Key refs:** MD5 `85e9b8b814a1dea71d143aac2e487037`, size `101487`, CRC `0x0ff205be`.
- **Deps/integration:** Alternate container same gray payload CRC as gray PAM.
- **Risks/study notes:** Container differences isolated from content CRC.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray.y4m`
- **Purpose/role:** Y4M grayscale baseline.
- **Key refs:** MD5 `c779de1e2e93cde0adeaa21b64111cec`, size `2534607`, CRC `0x7aa0122f`.
- **Deps/integration:** YUV4MPEG text-header + frame payload test.
- **Risks/study notes:** Header token changes can break MD5 without payload change.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray16be.fits`
- **Purpose/role:** 16-bit BE grayscale FITS reference.
- **Key refs:** MD5 `1f28e6932eb1221c87195e7fc5ef71f0`, size `5184000`, CRC `0x72f6ddb0`.
- **Deps/integration:** High-bit-depth mono validation.
- **Risks/study notes:** Endian and 16-bit scale preservation.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray16be.pam`
- **Purpose/role:** PAM sequence ref for `gray16be`.
- **Key refs:** MD5 `19396a632d63dc5b0948c312b976d238`, size `202823`, CRC `0xa917000f`.
- **Deps/integration:** `%02d.gray16be.pam`.
- **Risks/study notes:** Useful to compare with same-format PNG below.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gray16be.png`
- **Purpose/role:** PNG sequence ref for `gray16be`.
- **Key refs:** MD5 `270ea6edef4930ae2dda4073d3e5b1e1`, size `66316`, CRC `0xa917000f`.
- **Deps/integration:** `%02d.gray16be.png`.
- **Risks/study notes:** Same payload CRC as PAM indicates container-only differences.

## `sources/multimedia/ffmpeg/tests/ref/lavf/grayf32be.pfm`
- **Purpose/role:** Float grayscale PFM reference (BE).
- **Key refs:** MD5 `d2c3a37f7bf52be25f3f56239b5fdd92`, size `405524`, CRC `0xe3fda443`.
- **Deps/integration:** `%02d.grayf32be.pfm`.
- **Risks/study notes:** Float serialization and endianness check.

## `sources/multimedia/ffmpeg/tests/ref/lavf/grayf32le.pfm`
- **Purpose/role:** Float grayscale PFM reference (LE).
- **Key refs:** MD5 `ea7aad8650d06c7cc8c80cc57cbac672`, size `405525`, CRC `0x5443a443`.
- **Deps/integration:** LE companion ref.
- **Risks/study notes:** BE/LE CRC differences are expected and important.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gxf`
- **Purpose/role:** GXF mux baseline.
- **Key refs:** MD5 `0638c4d073ac224608baaba16732b68f`, size `795876`, CRC `0x5ade0285`.
- **Deps/integration:** Broadcast container regression test.
- **Risks/study notes:** Timestamp/index placement can change hashes.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gxf_ntsc`
- **Purpose/role:** GXF NTSC variant baseline.
- **Key refs:** MD5 `5071abe1fd46a3ca3d669203c6d45883`, size `793900`, CRC `0xb73f184e`.
- **Deps/integration:** Standard-specific test split.
- **Risks/study notes:** Needed for frame-rate-specific packetization checks.

## `sources/multimedia/ffmpeg/tests/ref/lavf/gxf_pal`
- **Purpose/role:** GXF PAL variant baseline.
- **Key refs:** MD5 `4d1bd16c6d52468c05711d8301e4e302`, size `795880`, CRC `0x1dbfef76`.
- **Deps/integration:** Complements NTSC reference.
- **Risks/study notes:** Prevents PAL regressions masked by NTSC behavior.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ircam`
- **Purpose/role:** IRCAM audio file mux reference.
- **Key refs:** MD5 `45d9a4667030e95d1d8fb6ab012f1aa0`, size `89224`, CRC `0x3a1da17e`.
- **Deps/integration:** lavf audio-container matrix.
- **Risks/study notes:** Another container carrying same decoded PCM CRC group.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ismv`
- **Purpose/role:** ISMV (fragmented MP4 variant) baseline with multiple accepted outputs.
- **Key refs:** Three MD5/size/CRC tuples, with CRCs `0x9d9a638a` and `0xc5569484`.
- **Deps/integration:** Likely tied to differing mux options/build paths captured in one ref file.
- **Risks/study notes:** Multi-baseline entries indicate controlled nondeterminism or option matrix; edits must preserve all accepted forms.

## `sources/multimedia/ffmpeg/tests/ref/lavf/jpg`
- **Purpose/role:** JPEG sequence output reference.
- **Key refs:** MD5 `d3e2dbc1a4aae6a50ac50ccddbc1e3ba`, size `26054`, CRC `0x1b5b9a1c`.
- **Deps/integration:** `%02d.jpg` sequence check.
- **Risks/study notes:** Quantization table defaults can alter binary outputs.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mka`
- **Purpose/role:** Matroska-audio mux baseline.
- **Key refs:** MD5 `b9c2d23dffba449cf1111f062b93c93f`, size `43588`, CRC `0x3a1da17e`.
- **Deps/integration:** Audio-only Matroska coverage.
- **Risks/study notes:** Timestamp/EBML writing changes can shift hashes.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mkv`
- **Purpose/role:** Matroska video mux baseline.
- **Key refs:** MD5 `3d79de7fc1c67016e864b40cdb207ff7`, size `320454`, CRC `0xb05f51a3`.
- **Deps/integration:** Main MKV container regression check.
- **Risks/study notes:** Cue/index generation is typical regression surface.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mkv_attachment`
- **Purpose/role:** MKV attachment-feature baseline.
- **Key refs:** MD5 `2d9ed072357227c31cb68534f7483a81`, size `472604`, CRC `0xb05f51a3`.
- **Deps/integration:** Ensures attachments do not alter decoded media payload CRC.
- **Risks/study notes:** File size jump vs plain MKV reflects attachment data presence.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mmf`
- **Purpose/role:** MMF audio container reference.
- **Key refs:** MD5 `643fadf7482f6d937ed75ec4f508e4f1`, size `22611`, CRC `0x8dea1388`.
- **Deps/integration:** Audio mux matrix test.
- **Risks/study notes:** Small-file headers are sensitive to metadata defaults.

## `sources/multimedia/ffmpeg/tests/ref/lavf/monob.pam`
- **Purpose/role:** Monochrome-black PAM sequence reference.
- **Key refs:** MD5 `d2f5eb2f959ca3a90c02f1887b6e0c4f`, size `101447`, CRC `0xab19200d`.
- **Deps/integration:** `%02d.monob.pam`.
- **Risks/study notes:** Bit polarity and threshold semantics are key.

## `sources/multimedia/ffmpeg/tests/ref/lavf/monow.xwd`
- **Purpose/role:** Monochrome-white XWD sequence reference.
- **Key refs:** MD5 `796e2e309ac0844cfb2f4959816508ee`, size `12783`, CRC `0xc9a20204`.
- **Deps/integration:** Alternate monochrome container path.
- **Risks/study notes:** Different mono polarity than `monob` coverage.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mov`
- **Purpose/role:** MOV mux baseline with multiple accepted signatures.
- **Key refs:** Three tuples; CRCs `0xbb2b949b` and `0xc75fc595`.
- **Deps/integration:** Captures option/config variant outputs for same target path.
- **Risks/study notes:** Multi-entry refs imply known variability (e.g., metadata/fragment behavior); avoid over-tightening to one fingerprint.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mov_hybrid_frag`
- **Purpose/role:** MOV hybrid-fragmentation mode baseline.
- **Key refs:** MD5 `b79a7ecf125aef1f97c8e9b7df7066a0`, size `358464`, CRC `0xbb2b949b`.
- **Deps/integration:** Specialized mov mux option coverage.
- **Risks/study notes:** Fragment index/box layout sensitivity.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mov_rtphint`
- **Purpose/role:** MOV with RTP hinting baseline.
- **Key refs:** MD5 `e5e994cd3885a28304229f5e277c1917`, size `365761`, CRC `0xbb2b949b`.
- **Deps/integration:** Tests hint-track generation path.
- **Risks/study notes:** Hint metadata can change without payload CRC changes.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mp4`
- **Purpose/role:** MP4 mux baseline with multi-accepted outputs.
- **Key refs:** Three tuples; CRCs `0x9d9a638a` and `0xc5569484`.
- **Deps/integration:** Mirrors ISMV-style variant acceptance.
- **Risks/study notes:** Fragment/default-brand/timing differences likely source of dual baselines.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mpg`
- **Purpose/role:** MPEG-PS mux baseline with multiple variants.
- **Key refs:** Three tuples; CRCs `0x000e23ae` and `0x9264985a`.
- **Deps/integration:** FATE accepts more than one canonical output.
- **Risks/study notes:** Pack/system header cadence can differ by config.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf`
- **Purpose/role:** MXF general mux baseline with multiple accepted signatures.
- **Key refs:** Three tuples; CRCs `0x8dddfaab` and `0xf091e687`.
- **Deps/integration:** Captures known MXF output variability.
- **Risks/study notes:** Metadata set ordering/index table details often differ.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_d10`
- **Purpose/role:** MXF D-10 profile baseline.
- **Key refs:** MD5 `963758bdb2a5d64f4e68c205fc5aba96`, size `5332013`, CRC `0x6c74d488`.
- **Deps/integration:** Profile-specific compliance coverage.
- **Risks/study notes:** Broadcast profile constraints must remain intact.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_dv25`
- **Purpose/role:** MXF DV25 baseline.
- **Key refs:** MD5 `59d632e097e6f45c28445b2ab862ffe8`, size `3834413`, CRC `0xbdaf7f52`.
- **Deps/integration:** DV-in-MXF profile path.
- **Risks/study notes:** CRC linkage with DV baseline helps cross-container sanity checking.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_dvcpro100`
- **Purpose/role:** MXF DVCPRO100 baseline.
- **Key refs:** MD5 `efa5cdde54ac38b02827ee8b6d7f03a4`, size `14637613`, CRC `0x245e9a5f`.
- **Deps/integration:** High-bitrate DVCPRO profile coverage.
- **Risks/study notes:** Large profile-specific sample catches packetization regressions.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_dvcpro50`
- **Purpose/role:** MXF DVCPRO50 baseline.
- **Key refs:** MD5 `8494122b2a8e8e5998ace60d4d508d46`, size `7431213`, CRC `0xe3bbe4b4`.
- **Deps/integration:** Mid-tier DVCPRO profile test.
- **Risks/study notes:** Distinct bitrate/profile behavior from DV25/DV100.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_ffv1`
- **Purpose/role:** MXF with FFV1 codec baseline.
- **Key refs:** MD5 `0426b93bbf06aedf083f00cd4ebaf36f`, size `5587001`, CRC `0x02354cdc`.
- **Deps/integration:** Codec-container integration coverage.
- **Risks/study notes:** FFV1 metadata mapping into MXF is a known interoperability surface.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_opatom`
- **Purpose/role:** MXF OP-Atom baseline (single essence style).
- **Key refs:** MD5 `6418766ca9b8b23fae74a80d66f26f3e`, size `4717625`, CRC `0xb13ba2f8`.
- **Deps/integration:** OP-Atom formatting path.
- **Risks/study notes:** Operational pattern metadata correctness is core.

## `sources/multimedia/ffmpeg/tests/ref/lavf/mxf_opatom_audio`
- **Purpose/role:** Audio-only MXF OP-Atom baseline.
- **Key refs:** MD5 `633b6d373009416f214edcf456208580`, size `102969`, CRC `0xd155c6ff`.
- **Deps/integration:** Audio essence OP-Atom specialization.
- **Risks/study notes:** Guards OP-Atom audio-only edge case.

## `sources/multimedia/ffmpeg/tests/ref/lavf/none.gbrapf32le.exr`
- **Purpose/role:** EXR reference for `gbrapf32le` with `none` compression mode.
- **Key refs:** CRC-only `0x068aca4e` on `%02d.none.gbrapf32le.exr`.
- **Deps/integration:** Sequence-level EXR compressor option coverage.
- **Risks/study notes:** No MD5/size recorded here; comparator likely CRC-frame oriented.

## `sources/multimedia/ffmpeg/tests/ref/lavf/none.gbrpf32le.exr`
- **Purpose/role:** EXR `none` compression for `gbrpf32le`.
- **Key refs:** CRC `0x95e1053f`.
- **Deps/integration:** Planar RGB float EXR path.
- **Risks/study notes:** Tracks compression-mode invariance for decoded data.

## `sources/multimedia/ffmpeg/tests/ref/lavf/none.grayf32le.exr`
- **Purpose/role:** EXR `none` compression for `grayf32le`.
- **Key refs:** CRC `0x5443a443`.
- **Deps/integration:** Float grayscale EXR pathway.
- **Risks/study notes:** Paired with `rle/zip` variants below for codec-mode comparison.

## `sources/multimedia/ffmpeg/tests/ref/lavf/nut`
- **Purpose/role:** NUT mux baseline.
- **Key refs:** MD5 `424e8037d7b6f3d3c09cf76bf06a63cb`, size `319958`, CRC `0xec6c3c68`.
- **Deps/integration:** Alternative container against AVI-like payload CRC.
- **Risks/study notes:** Useful for cross-container payload equivalence checks.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ogg`
- **Purpose/role:** OGG audio baseline.
- **Key refs:** MD5 `81b9366cacb23644c2803585dced9996`, size `13516`, CRC `0x3a1da17e`.
- **Deps/integration:** Audio mux matrix.
- **Risks/study notes:** Container page segmentation changes can affect hash.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pam`
- **Purpose/role:** PAM image-sequence baseline.
- **Key refs:** MD5 `0dce5565222cf0f8b309467f279aecd2`, size `304191`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.pam` path.
- **Risks/study notes:** Header fields and tuple types are common drift points.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pbmpipe`
- **Purpose/role:** PBM pipe-output baseline.
- **Key refs:** MD5 `8b974da7f48f9e6d5ae327b4444a71fb`, size `317075`, CRC `0xfc010c66`.
- **Deps/integration:** Raw/pipe image mux behavior.
- **Risks/study notes:** ASCII/binary PBM mode changes can break expectations.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pcx`
- **Purpose/role:** PCX image-sequence reference.
- **Key refs:** MD5 `c4faf65ecc812ec8412cc26140c13bd5`, size `364147`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.pcx`.
- **Risks/study notes:** RLE packing specifics are key.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pdv`
- **Purpose/role:** PDV mux baseline.
- **Key refs:** MD5 `f341a3cdce502dc622d45fb076c246e8`, size `21760`, CRC `0x2e80dfe2`.
- **Deps/integration:** Specialized codec/container validation.
- **Risks/study notes:** Small ref; sensitive to intra/inter packing logic.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pdv-intra`
- **Purpose/role:** PDV intra-only variant baseline.
- **Key refs:** MD5 `096dbc4b16d7e013a46e8d8fe7ffd58a`, size `9554`, CRC `0x9f1c773f`.
- **Deps/integration:** Intra-mode specialization companion to PDV.
- **Risks/study notes:** Ensures mode switch remains deterministic.

## `sources/multimedia/ffmpeg/tests/ref/lavf/peak.wav`
- **Purpose/role:** WAV with peak metadata baseline.
- **Key refs:** MD5 `105805963fb767d00da056f42f32d9f3`, size `89094`, CRC `0x3a1da17e`.
- **Deps/integration:** Tests optional peak chunk emission.
- **Risks/study notes:** Chunk ordering/metadata inclusion are potential regressions.

## `sources/multimedia/ffmpeg/tests/ref/lavf/peak_only.wav`
- **Purpose/role:** WAV peak-only artifact reference.
- **Key refs:** MD5 `f1a8aeeae8069f3992c4d780436c3d23`, size `832`; no CRC line present.
- **Deps/integration:** Edge-case WAV metadata-only behavior.
- **Risks/study notes:** Missing CRC in ref implies comparator may rely only on md5/size for this case.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pgm`
- **Purpose/role:** PGM image-sequence reference.
- **Key refs:** MD5 `cc777c5fc4d116d4c5a996eac8d3133e`, size `101391`, CRC `0x0ff205be`.
- **Deps/integration:** `%02d.pgm`.
- **Risks/study notes:** Grayscale family consistency point.

## `sources/multimedia/ffmpeg/tests/ref/lavf/pgmpipe`
- **Purpose/role:** PGM pipe-output baseline.
- **Key refs:** MD5 `c34e37ea49237c2d1ea81a5944328e59`, size `2534775`, CRC `0x7aa0122f`.
- **Deps/integration:** Streamed grayscale output path.
- **Risks/study notes:** Pipe mode can differ from sequence mode in header framing.

## `sources/multimedia/ffmpeg/tests/ref/lavf/png`
- **Purpose/role:** PNG image-sequence baseline.
- **Key refs:** MD5 `a59706d17b3c6096bfb9c1963b9978db`, size `157081`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.png`.
- **Risks/study notes:** Compression-level defaults affect file hash.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ppm`
- **Purpose/role:** PPM image-sequence baseline.
- **Key refs:** MD5 `16d5dadf0b362fc8ba3cb676c5dde985`, size `304143`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.ppm`.
- **Risks/study notes:** Raw RGB consistency anchor for many color formats.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ppmpipe`
- **Purpose/role:** PPM pipe-output baseline.
- **Key refs:** MD5 `74f1f6651ad8f192a7b4c11c2b6c71e5`, size `7603575`, CRC `0x87b3c15f`.
- **Deps/integration:** Streamed color output path.
- **Risks/study notes:** Useful comparator with APNG/QOI pipe refs sharing CRC domain.

## `sources/multimedia/ffmpeg/tests/ref/lavf/qoi`
- **Purpose/role:** QOI image-sequence reference.
- **Key refs:** MD5 `3887a856d13f6444e213e9e268d58d55`, size `307658`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.qoi` path.
- **Risks/study notes:** Newer format; encoder changes can alter binary while preserving image CRC.

## `sources/multimedia/ffmpeg/tests/ref/lavf/qoipipe`
- **Purpose/role:** QOI pipe-output reference.
- **Key refs:** MD5 `3ce74fde1220ae2501fdfab48035efd8`, size `7681407`, CRC `0x87b3c15f`.
- **Deps/integration:** Stream output variant.
- **Risks/study notes:** Complements sequence QOI for streaming behavior coverage.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb48be.pam`
- **Purpose/role:** PAM sequence baseline for `rgb48be`.
- **Key refs:** MD5 `032538f0313b4f240b44a5bef115f5bf`, size `608321`, CRC `0x5984c023`.
- **Deps/integration:** `%02d.rgb48be.pam`.
- **Risks/study notes:** High-bit-depth RGB correctness.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb48be.png`
- **Purpose/role:** PNG sequence baseline for `rgb48be`.
- **Key refs:** MD5 `82b60351aa1409f4cac200955b16fe71`, size `370698`, CRC `0x5984c023`.
- **Deps/integration:** `%02d.rgb48be.png`.
- **Risks/study notes:** Same CRC as PAM confirms payload parity across container types.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb48le.dpx`
- **Purpose/role:** DPX sequence baseline for `rgb48le`.
- **Key refs:** MD5 `35376cc1ff5f1b934cdfc1bf0776cf48`, size `609920`, CRC `0xe5b9c023`.
- **Deps/integration:** `%02d.rgb48le.dpx`.
- **Risks/study notes:** LE encoding and DPX packing interaction.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb48le_10.dpx`
- **Purpose/role:** DPX sequence baseline for 10-bit packed `rgb48le_10`.
- **Key refs:** MD5 `46533558d2f7ff875756dcd9227b9907`, size `407168`, CRC `0xf38d5830`.
- **Deps/integration:** `%02d.rgb48le_10.dpx`.
- **Risks/study notes:** Distinct packing mode requires separate guard.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb4_byte.xwd`
- **Purpose/role:** XWD sequence baseline for 4-bit byte RGB.
- **Key refs:** MD5 `fe1af954966a40c2cd35fc27094ff823`, size `104559`, CRC `0xce042dcc`.
- **Deps/integration:** `%02d.rgb4_byte.xwd`.
- **Risks/study notes:** Palette/index semantics are sensitive.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb555be.xwd`
- **Purpose/role:** XWD baseline for `rgb555be`.
- **Key refs:** MD5 `1300938325d5ac12caa09a43bd58f37c`, size `202863`, CRC `0x14555d6e`.
- **Deps/integration:** `%02d.rgb555be.xwd`.
- **Risks/study notes:** 5:5:5 packing correctness.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb565be.xwd`
- **Purpose/role:** XWD baseline for `rgb565be`.
- **Key refs:** MD5 `c0866e9e710fce735423594a93bee604`, size `202863`, CRC `0x53209216`.
- **Deps/integration:** `%02d.rgb565be.xwd`.
- **Risks/study notes:** Differentiates 565 from 555 bit layouts.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgb8.xwd`
- **Purpose/role:** XWD baseline for indexed/8-bit RGB form.
- **Key refs:** MD5 `c6f3cb7c45f7238474a89d2ad61a1caf`, size `104559`, CRC `0xf217a95e`.
- **Deps/integration:** `%02d.rgb8.xwd`.
- **Risks/study notes:** Palette mapping is primary invariant.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgba.pam`
- **Purpose/role:** PAM sequence baseline for RGBA.
- **Key refs:** MD5 `2ed31ca8d8de560afb3e0fd7a873cde5`, size `405573`, CRC `0xf07d29cd`.
- **Deps/integration:** `%02d.rgba.pam`.
- **Risks/study notes:** Alpha channel correctness/ordering check.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgba.xwd`
- **Purpose/role:** XWD sequence baseline for RGBA.
- **Key refs:** MD5 `1cdb43599c956dc8563f1e09fac5df00`, size `405615`, CRC `0xf07d29cd`.
- **Deps/integration:** `%02d.rgba.xwd`.
- **Risks/study notes:** Shared CRC with RGBA PAM isolates container differences.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rgba64le.dpx`
- **Purpose/role:** DPX sequence baseline for `rgba64le`.
- **Key refs:** MD5 `89f545002e21044b01378aeccc437dcd`, size `812672`, CRC `0xe72ce131`.
- **Deps/integration:** `%02d.rgba64le.dpx`.
- **Risks/study notes:** High-bit-depth + alpha + LE serialization path.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rle.gbrapf32le.exr`
- **Purpose/role:** EXR RLE compression baseline for `gbrapf32le`.
- **Key refs:** CRC `0x068aca4e`.
- **Deps/integration:** Compression-mode variant test.
- **Risks/study notes:** Same CRC as `none/zip*` suggests decoded equivalence across EXR compression modes.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rle.gbrpf32le.exr`
- **Purpose/role:** EXR RLE baseline for `gbrpf32le`.
- **Key refs:** CRC `0x95e1053f`.
- **Deps/integration:** Planar RGB float compression variant.
- **Risks/study notes:** Confirms compression should not alter decoded sample CRC.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rle.grayf32le.exr`
- **Purpose/role:** EXR RLE baseline for `grayf32le`.
- **Key refs:** CRC `0x5443a443`.
- **Deps/integration:** Grayscale float compression variant.
- **Risks/study notes:** Good sentinel for mono float EXR pipeline.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rm`
- **Purpose/role:** RM container baseline.
- **Key refs:** MD5 `a7b0ac6e5131bbf662a07ccc82ab8618`, size `346424`; no CRC line shown.
- **Deps/integration:** FATE lavf compare by available metrics.
- **Risks/study notes:** Missing CRC indicates partial-style reference format for this case.

## `sources/multimedia/ffmpeg/tests/ref/lavf/rso`
- **Purpose/role:** RSO audio reference.
- **Key refs:** MD5 `443b72346065d6318ca18c8395aa1d87`, size `44108`, CRC `0x298fd284`.
- **Deps/integration:** Audio container matrix entry.
- **Risks/study notes:** Close relationship with VOC CRC family.

## `sources/multimedia/ffmpeg/tests/ref/lavf/s16.voc`
- **Purpose/role:** VOC baseline for 16-bit sample variant.
- **Key refs:** MD5 `1193331ea592eeae53aca59f7c95c747`, size `176483`, CRC `0xe61e3bd0`.
- **Deps/integration:** Variant of VOC test coverage.
- **Risks/study notes:** Useful pair with `voc` and `ast` CRC parallels.

## `sources/multimedia/ffmpeg/tests/ref/lavf/sgi`
- **Purpose/role:** SGI image-sequence baseline.
- **Key refs:** MD5 `d446e540a7c18da5fd3cc0e9942cd46f`, size `307287`, CRC `0x36e71946`.
- **Deps/integration:** `%02d.sgi`.
- **Risks/study notes:** Legacy image codec path coverage.

## `sources/multimedia/ffmpeg/tests/ref/lavf/smjpeg`
- **Purpose/role:** SMJPEG mux baseline.
- **Key refs:** MD5 `26db66f0d43f2fb13c37c673791fbb49`, size `728176`, CRC `0x74dbcf53`.
- **Deps/integration:** Legacy multimedia container regression check.
- **Risks/study notes:** Rare format; regressions may go unnoticed without this ref.

## `sources/multimedia/ffmpeg/tests/ref/lavf/sox`
- **Purpose/role:** SOX format audio baseline.
- **Key refs:** MD5 `683635d5cb1344e44fa96df90c3a993c`, size `176432`, CRC `0x3a1da17e`.
- **Deps/integration:** Audio mux matrix.
- **Risks/study notes:** Shared PCM CRC family anchor.

## `sources/multimedia/ffmpeg/tests/ref/lavf/sun`
- **Purpose/role:** Sun raster image sequence baseline.
- **Key refs:** MD5 `07518bcb0841bc677ce6aea8464ea240`, size `304123`, CRC `0xe6c71946`.
- **Deps/integration:** `%02d.sun`.
- **Risks/study notes:** Pairs with BMP/TGA on similar visual payloads.

## `sources/multimedia/ffmpeg/tests/ref/lavf/swf`
- **Purpose/role:** SWF mux baseline.
- **Key refs:** MD5 `11e9e9bf99a0ae6a0ba5434b745eae21`, size `329474`, CRC `0x4eac88c5`.
- **Deps/integration:** Legacy Flash container path.
- **Risks/study notes:** Shared CRC with FLV indicates same decoded media track expectations.

## `sources/multimedia/ffmpeg/tests/ref/lavf/tga`
- **Purpose/role:** TGA image-sequence baseline.
- **Key refs:** MD5 `c0305c53e6d79d4ed9f35f04f671246c`, size `304172`, CRC `0xe6c71946`.
- **Deps/integration:** `%02d.tga`.
- **Risks/study notes:** RLE/raw mode defaults can alter hash.

## `sources/multimedia/ffmpeg/tests/ref/lavf/tiff`
- **Purpose/role:** TIFF image-sequence baseline.
- **Key refs:** MD5 `b3299346a8959553a437e486d8f3bf76`, size `307131`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.tiff`.
- **Risks/study notes:** Tag ordering/compression option drift.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ts`
- **Purpose/role:** MPEG-TS mux baseline.
- **Key refs:** MD5 `371dc016eb3155116bea27e3b4eeb928`, size `389160`, CRC `0x71287e25`.
- **Deps/integration:** Transport stream regression test.
- **Risks/study notes:** PAT/PMT/timing packet cadence can shift binary signatures.

## `sources/multimedia/ffmpeg/tests/ref/lavf/tta`
- **Purpose/role:** TTA audio mux baseline.
- **Key refs:** MD5 `d86c5cccb2554143d34d1786ab460a31`, size `43200`, CRC `0x3a1da17e`.
- **Deps/integration:** Audio format matrix.
- **Risks/study notes:** Compression parameter defaults are sensitivity point.

## `sources/multimedia/ffmpeg/tests/ref/lavf/ul`
- **Purpose/role:** `.ul` audio reference.
- **Key refs:** MD5 `ad492935e361f830f2f8302aa102701d`, size `44100`, CRC `0x4515fa26`.
- **Deps/integration:** Specialized audio mux path.
- **Risks/study notes:** Distinct CRC from common PCM group; good differentiation test.

## `sources/multimedia/ffmpeg/tests/ref/lavf/voc`
- **Purpose/role:** VOC audio baseline.
- **Key refs:** MD5 `330aeb346d67d5db284d061b9d43961e`, size `44173`, CRC `0x298fd284`.
- **Deps/integration:** Companion to `s16.voc` and `rso`.
- **Risks/study notes:** Ensures codec/sample-format variant handling.

## `sources/multimedia/ffmpeg/tests/ref/lavf/w64`
- **Purpose/role:** Wave64 mux baseline.
- **Key refs:** MD5 `82c75c9cb61924fda68d9602ea69c445`, size `88304`, CRC `0x3a1da17e`.
- **Deps/integration:** RIFF-family variant coverage.
- **Risks/study notes:** Chunk alignment differences from WAV are key.

## `sources/multimedia/ffmpeg/tests/ref/lavf/wav`
- **Purpose/role:** WAV mux baseline.
- **Key refs:** MD5 `fc958a32b4fca7b1c40cbdaef2d1416e`, size `88274`, CRC `0x3a1da17e`.
- **Deps/integration:** Core audio container regression test.
- **Risks/study notes:** Acts as central reference for PCM payload consistency.

## `sources/multimedia/ffmpeg/tests/ref/lavf/wbmp`
- **Purpose/role:** WBMP image-sequence baseline.
- **Key refs:** MD5 `ebe2a887bd3098ac50502063257b4275`, size `12678`, CRC `0xab19200d`.
- **Deps/integration:** `%02d.wbmp`.
- **Risks/study notes:** Monochrome mobile-era format; polarity/threshold behavior matters.

## `sources/multimedia/ffmpeg/tests/ref/lavf/wtv`
- **Purpose/role:** WTV mux baseline.
- **Key refs:** MD5 `c5328b1c3e5fe70468c3f587c34ffd82`, size `413696`, CRC `0x71287e25`.
- **Deps/integration:** Windows TV container coverage.
- **Risks/study notes:** Shares payload CRC with TS in this corpus.

## `sources/multimedia/ffmpeg/tests/ref/lavf/wv`
- **Purpose/role:** WavPack container baseline.
- **Key refs:** MD5 `bb085606d40a45530826269fbbcfaa8e`, size `61078`, CRC `0x3a1da17e`.
- **Deps/integration:** Audio compression/container regression path.
- **Risks/study notes:** Compression/library changes can alter binary while CRC target stays consistent.

## `sources/multimedia/ffmpeg/tests/ref/lavf/xbm`
- **Purpose/role:** XBM image-sequence baseline.
- **Key refs:** MD5 `83ed197cc88f382d9253365ffef70ec5`, size `76410`, CRC `0xc9a20204`.
- **Deps/integration:** `%02d.xbm`.
- **Risks/study notes:** Text-based bitmap output can vary with formatting choices.

## `sources/multimedia/ffmpeg/tests/ref/lavf/xbmpipe`
- **Purpose/role:** XBM pipe-output baseline.
- **Key refs:** MD5 `ea7e2d589d25ddd0ad3d78ac0e82e351`, size `1910250`, CRC `0xfc010c66`.
- **Deps/integration:** Streamed monochrome output path.
- **Risks/study notes:** Compare with `pbmpipe` for bitonal pipeline consistency.

## `sources/multimedia/ffmpeg/tests/ref/lavf/xwd`
- **Purpose/role:** XWD image-sequence baseline.
- **Key refs:** MD5 `50baa5560b7d1aa3188b19c1162bf7dc`, size `304239`, CRC `0x6da01946`.
- **Deps/integration:** `%02d.xwd`.
- **Risks/study notes:** XWD header fields can vary across implementation tweaks.

## `sources/multimedia/ffmpeg/tests/ref/lavf/xwdpipe`
- **Purpose/role:** XWD pipe-output baseline.
- **Key refs:** MD5 `e5237d831790a02cf9b7d939557613ed`, size `7605975`, CRC `0x87b3c15f`.
- **Deps/integration:** Streamed XWD output path.
- **Risks/study notes:** Useful pair with `ppmpipe/qoipipe` shared payload CRC family.

## `sources/multimedia/ffmpeg/tests/ref/lavf/y4m`
- **Purpose/role:** Y4M baseline (likely default planar YUV variant).
- **Key refs:** MD5 `54f4ebcffedc886835444bb9d6aba3fb`, size `3801828`, CRC `0x0a941f26`.
- **Deps/integration:** Base Y4M writer behavior.
- **Risks/study notes:** Header tokens + chroma tags can alter binary output.

## `sources/multimedia/ffmpeg/tests/ref/lavf/yuv411p.y4m`
- **Purpose/role:** Y4M baseline for `yuv411p`.
- **Key refs:** MD5 `d7d7776f0784522a214ef8fb3069c277`, size `3801820`, CRC `0x16d61100`.
- **Deps/integration:** Chroma-subsampling-specific variant coverage.
- **Risks/study notes:** Ensures chroma plane geometry mapping is correct.

## `sources/multimedia/ffmpeg/tests/ref/lavf/yuv422p.y4m`
- **Purpose/role:** Y4M baseline for `yuv422p`.
- **Key refs:** MD5 `ad537b0730f3dc46b6f8b82d94570aa5`, size `5069020`, CRC `0x93eac3cf`.
- **Deps/integration:** 4:2:2 subsampling path.
- **Risks/study notes:** Plane stride/size differences from 4:1:1 and 4:4:4 are central.

## `sources/multimedia/ffmpeg/tests/ref/lavf/yuv444p.y4m`
- **Purpose/role:** Y4M baseline for `yuv444p`.
- **Key refs:** MD5 `7acc4122d48078e867aa4a974f41d656`, size `7603420`, CRC `0x898ea94b`.
- **Deps/integration:** Full-chroma path coverage.
- **Risks/study notes:** Acts as high-data-point Y4M variant sentinel.

## `sources/multimedia/ffmpeg/tests/ref/lavf/zip1.gbrapf32le.exr`
- **Purpose/role:** EXR `zip1` compression baseline for `gbrapf32le`.
- **Key refs:** CRC `0x068aca4e`.
- **Deps/integration:** Compression mode matrix for EXR.
- **Risks/study notes:** Same CRC as `none/rle/zip16` indicates decoded data invariance.

## `sources/multimedia/ffmpeg/tests/ref/lavf/zip1.gbrpf32le.exr`
- **Purpose/role:** EXR `zip1` compression for `gbrpf32le`.
- **Key refs:** CRC `0x95e1053f`.
- **Deps/integration:** Planar RGB float compression variant.
- **Risks/study notes:** Confirms compression algorithm changes should remain lossless here.

## `sources/multimedia/ffmpeg/tests/ref/lavf/zip1.grayf32le.exr`
- **Purpose/role:** EXR `zip1` compression for `grayf32le`.
- **Key refs:** CRC `0x5443a443`.
- **Deps/integration:** Mono float EXR compression variant.
- **Risks/study notes:** Part of three-way `none/rle/zip*` consistency set.

## `sources/multimedia/ffmpeg/tests/ref/lavf/zip16.gbrapf32le.exr`
- **Purpose/role:** EXR `zip16` compression baseline for `gbrapf32le`.
- **Key refs:** CRC `0x068aca4e`.
- **Deps/integration:** Additional EXR compressor-mode coverage.
- **Risks/study notes:** Same decoded CRC across all compression modes is expected invariant.

## `sources/multimedia/ffmpeg/tests/ref/lavf/zip16.gbrpf32le.exr`
- **Purpose/role:** EXR `zip16` compression baseline for `gbrpf32le`.
- **Key refs:** CRC `0x95e1053f`.
- **Deps/integration:** Completes planar RGB EXR compression matrix.
- **Risks/study notes:** Any CRC drift likely indicates non-lossless behavior/regression.

## `sources/multimedia/ffmpeg/tests/ref/lavf/zip16.grayf32le.exr`
- **Purpose/role:** EXR `zip16` compression baseline for `grayf32le`.
- **Key refs:** CRC `0x5443a443`.
- **Deps/integration:** Completes grayscale EXR compression matrix.
- **Risks/study notes:** Good end-to-end check for mono float lossless pipeline across compressor modes.

## Cross-cutting notes for this work item
- These files are almost entirely **FATE lavf golden references** (hash/size/CRC manifests), not executable logic.
- **Primary integration role:** define expected muxer/image-writer outputs in `tests/data/...`; test harness compares produced artifacts to these fingerprints.
- **Main risks:** nondeterministic metadata/timestamps, container header/index reordering, endian/bit-depth handling, and compression-mode behavior that changes binary output.
- **Study focus:** track repeated CRC families to understand payload-equivalence across containers, and pay special attention to files with **multiple accepted tuples** (`ismv`, `mov`, `mp4`, `mpg`, `mxf`) or **missing CRC lines** (`rm`, `peak_only.wav`).

