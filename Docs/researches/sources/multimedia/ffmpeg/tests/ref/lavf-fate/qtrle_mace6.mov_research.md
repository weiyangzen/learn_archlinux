# Research: sources/multimedia/ffmpeg/tests/ref/lavf-fate/qtrle_mace6.mov

Source group: `group-023677-349d82ef7aad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/apv.mp4`
- **Purpose:** Golden reference for a `lavf` FATE muxing test producing `lavf.apv.mp4`.
- **Important symbols/config:**  
  - MD5: `58c85fdeea33804041933f72800e6ad5`  
  - Size: `121328` bytes  
  - CRC: `0x92c54d9a`
- **Dependencies/integration:** Used by FATE harness to compare generated artifact checksum/size/CRC against expected output for APV-in-MP4 path.
- **Risks:** Any legitimate muxer metadata/layout change can break this strict reference even if playback remains valid.
- **Study notes:** This file encodes only outcome fingerprints, not command details; correlate with matching `fate-lavf-*` rule definitions for generation args.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/av1.mkv`
- **Purpose:** Reference fingerprint for AV1-in-Matroska muxing output.
- **Important symbols/config:** MD5 `ba198efa114b4db3c9f772728f84978b`, size `55656`, CRC `0x7c27cc15`.
- **Dependencies/integration:** Validates lavf AV1/MKV mux path in regression suite.
- **Risks:** Hash-based checks are sensitive to deterministic-ordering details (timestamps, muxer defaults).
- **Study notes:** Shares CRC with `av1.mp4`, suggesting same decoded essence despite container differences.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/av1.mp4`
- **Purpose:** Reference for AV1-in-MP4 muxing test.
- **Important symbols/config:** MD5 `d6afef355cf1bcf1a71b9cfb98c32fba`, size `55976`, CRC `0x7c27cc15`.
- **Dependencies/integration:** Paired coverage with AV1/MKV to check container-specific behavior.
- **Risks:** MP4 box ordering/version tweaks can invalidate MD5/size quickly.
- **Study notes:** Same CRC as AV1/MKV indicates stream-level parity; differing MD5/size capture container overhead variation.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/cram.avi`
- **Purpose:** Golden reference for CRAM codec in AVI muxing.
- **Important symbols/config:** MD5 `6fc88702c23b895c305c5e1f51a0904e`, size `928260`, CRC `0xa4770de2`.
- **Dependencies/integration:** Ensures legacy codec/container handling remains stable.
- **Risks:** Legacy formats are brittle; small index/chunking changes can trigger failures.
- **Study notes:** Large size relative to many others hints this test likely stresses older intra-frame data packing.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/evc.mp4`
- **Purpose:** Reference for EVC-in-MP4 mux test.
- **Important symbols/config:** MD5 `bebb66fc3e13ece081d1aa96802e3c1f`, size `37386`, CRC `0x48063f85`.
- **Dependencies/integration:** Guards newer codec support in MP4 muxer path.
- **Risks:** Evolving standard/tooling may cause intentional bitstream signaling updates that require reference refresh.
- **Study notes:** Small artifact size makes it a fast regression sentinel for EVC integration.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/h264.mp4`
- **Purpose:** Baseline reference for common H.264-in-MP4 mux path.
- **Important symbols/config:** MD5 `3e4893fa201d74d7b057eae8c4387436`, size `547927`, CRC `0x9da2c999`.
- **Dependencies/integration:** High-value regression guard for one of the most widely used output combinations.
- **Risks:** Changes in SPS/PPS placement, edit lists, or timestamp normalization can cause false-positive regression failures.
- **Study notes:** Useful anchor test when diagnosing broader MP4 mux regressions.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/hevc.flv`
- **Purpose:** Reference for HEVC carried in FLV.
- **Important symbols/config:** MD5 `c9e8b5df15135d21bd2781558f32f269`, size `11819`, CRC `0xd29da885`.
- **Dependencies/integration:** Verifies less-common codec/container compatibility path.
- **Risks:** Non-mainstream mappings may be less exercised and easier to regress silently.
- **Study notes:** Small sample likely targets signaling correctness more than performance.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/hevc.mp4`
- **Purpose:** Reference for HEVC-in-MP4 mux output.
- **Important symbols/config:** MD5 `37b3a3e84df2350380b05b2af4dc97f5`, size `151340`, CRC `0xc0a771de`.
- **Dependencies/integration:** Core coverage for modern MP4 video muxing.
- **Risks:** Box-level metadata changes (e.g., `hvcC` details) can break deterministic hashes.
- **Study notes:** Complementary with `mv_hevc.mov` for cross-container HEVC behavior.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/latm`
- **Purpose:** Reference for LATM output (`lavf.latm`) test.
- **Important symbols/config:** MD5 `eb13788e71c9b5bc7d62ceb748312bbb`, size `67876`, CRC `0xcf94c59d`.
- **Dependencies/integration:** Validates raw/elementary LATM muxing path rather than boxed container output.
- **Risks:** Framing or header bitfield adjustments can invalidate checksum while remaining decodable.
- **Study notes:** Absence of extension in ref name mirrors raw format nature.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/mp3`
- **Purpose:** Reference for MP3 muxing output (`lavf.mp3`).
- **Important symbols/config:** MD5 `f231c5316357fd747573cbcb02f889c5`, size `96016`, CRC `0x6c9850fe`.
- **Dependencies/integration:** Checks classic audio-only lavf path stability.
- **Risks:** ID3/tagging default changes can alter bytes without affecting audio payload.
- **Study notes:** Good canary for metadata policy changes in audio muxer code.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/mv_hevc.mov`
- **Purpose:** Reference for multiview HEVC in MOV container.
- **Important symbols/config:** MD5 `60baf7bdf2b0d8a4ceccfb0f8c6b4875`, size `145383`, CRC `0xb71b4938`.
- **Dependencies/integration:** Covers advanced HEVC feature signaling under QuickTime/MOV muxing.
- **Risks:** Multiview metadata is complex; subtle structural changes may break strict refs.
- **Study notes:** Distinct from regular `hevc.mp4`; useful when investigating stereoscopic/multiview regressions.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/qtrle_mace6.mov`
- **Purpose:** Reference for MOV containing QTRLE video + MACE6 audio combination.
- **Important symbols/config:** MD5 `f0ae34fb90e11342624e092094273aef`, size `1270415`, CRC `0x9320cd26`.
- **Dependencies/integration:** Regression coverage for older QuickTime-era codec pairing.
- **Risks:** Legacy codec interop paths may suffer from low maintenance and accidental breakage.
- **Study notes:** Large file and dual-legacy codec mix make this a broad compatibility sentinel.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/vp3.ogg`
- **Purpose:** Reference for VP3-in-Ogg muxing.
- **Important symbols/config:** MD5 `4bd51dac3194fa88ae33767c25b4b1e6`, size `417621`, CRC `0x037e3e79`.
- **Dependencies/integration:** Validates Ogg video stream muxing for older VPx lineage.
- **Risks:** Ogg page granule/timestamp policy changes can break hash comparisons.
- **Study notes:** Helps distinguish Ogg mux regressions from Matroska/MP4 VPx paths.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/vp8.ogg`
- **Purpose:** Reference for VP8-in-Ogg mux output.
- **Important symbols/config:** MD5 `20f1e9b1714513a0ba85ca636e818784`, size `95009`, CRC `0xa5857a66`.
- **Dependencies/integration:** Complements VP3 coverage with newer VPx codec in same container family.
- **Risks:** Similar to VP3/Ogg: framing/granule rule updates can invalidate refs.
- **Study notes:** Comparing VP3 vs VP8 Ogg references helps isolate codec-specific vs container-common issues.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/vvc.mkv`
- **Purpose:** Reference for VVC-in-Matroska muxing.
- **Important symbols/config:** MD5 `88113d8aa98b2cac4a25c7228814ea9a`, size `16350`, CRC `0x895790b1`.
- **Dependencies/integration:** Ensures early/modern VVC support in MKV path remains deterministic.
- **Risks:** Rapidly evolving codec ecosystem may require frequent expected-output updates.
- **Study notes:** Paired with `vvc.mp4`; same CRC indicates equivalent stream-level payload checks.

### FILE: `sources/multimedia/ffmpeg/tests/ref/lavf-fate/vvc.mp4`
- **Purpose:** Reference for VVC-in-MP4 muxing.
- **Important symbols/config:** MD5 `c6813fd47c553b214fd20bda871211b4`, size `16624`, CRC `0x895790b1`.
- **Dependencies/integration:** Container-specific validation for VVC in ISO BMFF.
- **Risks:** MP4 signaling for emerging codecs is a moving target; strict hashes can churn.
- **Study notes:** Same CRC as VVC/MKV but different MD5/size reflects container encapsulation differences.

