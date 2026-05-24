# Research: sources/multimedia/ffmpeg/libavcodec/hevc/pred_template.c

Source group: `group-023429-356dd8ad3fab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/hevc/pred_template.c`
- **Purpose:** Bit-depth-templated intra prediction core for HEVC blocks (planar/DC/angular), including neighbor sample preparation and optional reference smoothing.
- **Important symbols/config:** `FUNC(intra_pred)`, `FUNC(pred_planar)`, `FUNC(pred_dc)`, `FUNC(pred_angular)`, `ref_filter_3tap`, `ref_filter_strong`; heavy macro layer (`POS`, `EXTEND*`, `IS_INTRA`, `MIN_TB_ADDR_ZS`) and `BIT_DEPTH`/`pixel` template types.
- **Dependencies:** `bit_depth_template.c` template machinery, `pred.h` for HEVC DSP function table (`s->hpc.*`), SPS/PPS geometry (`log2_*`, `tb_mask`, chroma shifts), MV map for constrained intra prediction checks.
- **Integration role:** Called during TU intra reconstruction; prepares top/left references with availability/CIP rules, applies smoothing policy, then dispatches to function pointers used by architecture-optimized implementations.
- **Risks:** Pointer arithmetic around sentinel samples (`top[-1]`, `left[-1]`), boundary-sensitive extension logic, many mode/size/chroma conditionals, and SIMD-oriented assumptions (extra padding for NEON load behavior).
- **Study notes:** Trace in order: neighbor availability → CIP filtering of unavailable refs → fallback sample inference → optional strong/3-tap filtering → mode switch dispatch.

### `sources/multimedia/ffmpeg/libavcodec/hevc/ps.c`
- **Purpose:** Full HEVC parameter-set parser/manager (VPS/SPS/PPS), plus PTL/HRD/VUI/scaling-list parsing and POC computation.
- **Important symbols/config:** `ff_hevc_decode_nal_vps`, `ff_hevc_parse_sps`, `ff_hevc_decode_nal_sps`, `ff_hevc_decode_nal_pps`, `setup_pps`, `ff_hevc_decode_short_term_rps`, `decode_vps_ext`, `decode_vui`, `ff_hevc_compute_poc2`; defaults for scaling lists and chroma subsampling tables.
- **Dependencies:** `get_bits` + Golomb readers, `h2645_vui` helpers, `profiles/data` tables, `AVCodecContext` error policy (`AV_EF_*`), refcounted structs (`av_refstruct_*`), image size/pixfmt utilities.
- **Integration role:** Produces validated `HEVCVPS/HEVCSPS/HEVCPPS` objects consumed by slice decoding, prediction, tiling, DPB/raster↔tile-scan mapping, cropping, and format setup.
- **Risks:** Very large attack surface for malformed bitstreams; many early exits and partial-support branches (`AVERROR_PATCHWELCOME`), multilayer assumptions (practically 2-layer subset), alternate VUI retry heuristics, and dense bounds checks that must stay aligned with spec.
- **Study notes:** Start with object lifecycle (`remove_vps/remove_sps`, `*_free`) and parse flow VPS→SPS→PPS; then focus on inferred fields (`ctb_*`, `tb_mask`, `min_tb_addr_zs`) because downstream decode correctness depends on them.

### `sources/multimedia/ffmpeg/libavcodec/hevc/ps.h`
- **Purpose:** Public internal schema for HEVC parameter sets and related syntax payloads.
- **Important symbols/config:** Structs `HEVCVPS`, `HEVCSPS`, `HEVCPPS`, `HEVCParamSets`, `ShortTermRPS`, `HEVCHdrParams`, `PTL`, `VUI`, `ScalingList`; `HEVC_VPS_MAX_LAYERS` constrained to `2`; parser/decoder function declarations.
- **Dependencies:** Core codec constants/types from `hevc.h`, `AVCodecContext`, `get_bits`, pixfmt/rational/H2645 VUI+SEI types.
- **Integration role:** Contract between parsing (`ps.c`) and decode runtime (prediction, refs, slices, output/cropping, threading).
- **Risks:** Layout is dense and partly spec-derived; small semantic mismatches (units/offset meanings, inferred vs coded fields) can break multiple modules. Fixed-size arrays reflect supported subset and are a compatibility boundary.
- **Study notes:** Map comments like “minus1/+1” to actual stored values; these normalized fields are what later code assumes.

### `sources/multimedia/ffmpeg/libavcodec/hevc/ps_enc.c`
- **Purpose:** Minimal VPS NAL writer.
- **Important symbols/config:** `ff_hevc_encode_nal_vps`, `write_ptl`, `write_ptl_layer`; uses Golomb and bit writers.
- **Dependencies:** `put_bits`, `put_golomb`, `ps.h` data model.
- **Integration role:** Enables emission of VPS metadata from populated `HEVCVPS`; useful for mux/encoder paths that need parameter set output.
- **Risks:** Feature coverage is intentionally narrow; explicit `AVERROR_PATCHWELCOME` for layer set flags and HRD writing. Also note loop index uses `vps_max_layers` in one place where sub-layer iteration is expected, worth scrutiny.
- **Study notes:** Treat as partial serializer, not a full round-trip counterpart to `ps.c`.

### `sources/multimedia/ffmpeg/libavcodec/hevc/refs.c`
- **Purpose:** DPB/reference lifecycle management: allocate frames, mark/unmark refs, build frame/slice reference lists, and output scheduling.
- **Important symbols/config:** `ff_hevc_unref_frame`, `ff_hevc_set_new_ref`, `ff_hevc_frame_rps`, `ff_hevc_slice_rpl`, `ff_hevc_output_frames`, `add_candidate_ref`, `generate_missing_ref`; uses `HEVC_FRAME_FLAG_*`.
- **Dependencies:** HEVC context/slice structures, PPS CTB mappings (`ctb_addr_rs_to_ts`), threading/progress-frame APIs, container FIFO output, SEI-derived metadata (view ID/stereo/LCEVC).
- **Integration role:** Bridges parsed RPS + current slice state into concrete `RefPicList` entries and ensures decoded frames are retained/output/discarded under DPB constraints.
- **Risks:** Correctness-critical state machine; subtle corruption/recovery policy interactions, missing-ref synthesis path, multilayer/alpha special-casing, and output ordering logic across layers.
- **Study notes:** Follow two stages separately: frame-level RPS construction (`ff_hevc_frame_rps`) then slice-level list materialization/reordering (`ff_hevc_slice_rpl`).

### `sources/multimedia/ffmpeg/libavcodec/hevc/sei.c`
- **Purpose:** HEVC SEI message parser for selected prefix/suffix payloads plus generic H.264/5 common SEI delegation.
- **Important symbols/config:** `ff_hevc_decode_nal_sei`, `decode_nal_sei_message`, `decode_nal_sei_prefix/suffix`; handlers for picture hash, pic timing, recovery point, active parameter sets, timecode, 3D reference displays.
- **Dependencies:** Byte/bitstream readers, Golomb readers, active SPS from `HEVCParamSets`, `ff_h2645_sei_message_decode`.
- **Integration role:** Populates `HEVCSEI` context consumed by decode/output paths (field flags, recovery behavior, timing/timecode, stereoscopic metadata).
- **Risks:** Payload length/type parsing must remain strict; partial handling (CRC/checksum hash modes ignored), odd legacy payload type handling (`256` comment), and dependence on correct active SPS ID.
- **Study notes:** Message framing logic (type/size extension bytes) is central; semantic handlers are straightforward compared to framing robustness.

### `sources/multimedia/ffmpeg/libavcodec/hevc/sei.h`
- **Purpose:** Type definitions for HEVC SEI state and decode API.
- **Important symbols/config:** `HEVCSEI` aggregate and payload structs (`HEVCSEIPictureHash`, `HEVCSEIPictureTiming`, `HEVCSEITimeCode`, `HEVCSEITDRDI`, `HEVCSEIRecoveryPoint`), `ff_hevc_decode_nal_sei`, inline `ff_hevc_reset_sei`.
- **Dependencies:** Generic SEI/H2645 SEI headers, `get_bits`, `hevc.h`.
- **Integration role:** Shared contract for parser (`sei.c`) and decoder context consumers (refs/output/metadata paths).
- **Risks:** Reset semantics are selective (`timecode`, `tdrdi`, common SEI reset); callers must understand persistence of other fields across access units.
- **Study notes:** Check lifecycle boundaries where `ff_hevc_reset_sei` is invoked to avoid stale per-picture metadata.

