# Research: sources/multimedia/ffmpeg/libavcodec/bsf/vp9_superframe_split.c

Source group: `group-023425-e4b8a4870b85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/bsf/noise.c`
- **Purpose:** Expression-driven packet corruption/drop BSF for fuzzing/robustness tests.
- **Important symbols/config:**
  - `NoiseContext`: `amount_str`, `drop_str`, `dropamount`, parsed `AVExpr*`, RNG-like `state`, `pkt_idx`.
  - Variables exposed to expressions: packet index/timestamps/size/key/state (`var_names` + `VAR_*`).
  - Options: `amount`, `drop`, `dropamount`.
- **Dependencies:** `ff_bsf_get_packet_ref`, `av_expr_parse/eval`, `av_packet_make_writable`, `av_log`.
- **Integration role:** Generic BSF in pipeline; can mutate payload bytes and/or drop packets by returning `AVERROR(EAGAIN)`.
- **Risks:** Non-cryptographic state; intentional data corruption; `dropamount` and `drop` interaction can surprise users; unsupported for `AV_CODEC_ID_WRAPPED_AVFRAME` when noising enabled.
- **Study notes:** Negative `amount`/`drop` trigger pseudo-random behavior based on evolving `state`; `VAR_STATE` is fed back into expressions.

## `sources/multimedia/ffmpeg/libavcodec/bsf/null.c`
- **Purpose:** No-op/pass-through BSF.
- **Important symbols/config:** `ff_null_bsf` with `.filter = ff_bsf_get_packet_ref`.
- **Dependencies:** `bsf_internal.h` packet fetch helper.
- **Integration role:** Baseline/testing placeholder in BSF chains.
- **Risks:** None beyond normal packet forwarding.
- **Study notes:** Smallest possible BSF implementation pattern.

## `sources/multimedia/ffmpeg/libavcodec/bsf/opus_metadata.c`
- **Purpose:** Rewrite Opus header output gain in extradata.
- **Important symbols/config:**
  - `OpusBSFContext.gain` (signed 16-bit range).
  - `opus_metadata_init()` writes little-endian gain at `extradata + 16`.
  - Option: `gain` (amplification formula documented in option help).
- **Dependencies:** `AV_WL16`, codec gating via `codec_ids = { AV_CODEC_ID_OPUS }`.
- **Integration role:** Metadata-only adjuster; packet payload untouched (`ff_bsf_get_packet_ref` filter).
- **Risks:** Fails if `extradata_size < 19`; assumes standard OpusHead layout.
- **Study notes:** One-time init mutation of `par_out->extradata`, not per-packet work.

## `sources/multimedia/ffmpeg/libavcodec/bsf/pcm_rechunk.c`
- **Purpose:** Repacketize PCM into fixed sample counts or fixed packet-rate cadence.
- **Important symbols/config:**
  - `PCMContext`: output sizing (`nb_out_samples` / `frame_rate`), `pad`, packet buffers, sample counter `n`.
  - `get_next_nb_samples()` supports variable packet sizes when `frame_rate` is set.
  - Options: `nb_out_samples` (`n`), `pad` (`p`), `frame_rate` (`r`).
- **Dependencies:** packet allocation/copy APIs, timestamp rescale, sample format bits via `av_get_bits_per_sample`.
- **Integration role:** Audio stream shaping before muxers/decoders expecting specific packetization.
- **Risks:** Strict assumptions on valid channel count/sample rate; timestamp arithmetic depends on clean input; tail behavior differs with `pad` on/off.
- **Study notes:** Maintains partial output packet buffering and drains input incrementally; pads trailing packet with codec-specific “silence” byte patterns.

## `sources/multimedia/ffmpeg/libavcodec/bsf/pgs_frame_merge.c`
- **Purpose:** Merge fragmented PGS subtitle segment packets into complete display sets.
- **Important symbols/config:**
  - Segment type enum (`PALETTE`, `OBJECT`, `PRESENTATION`, `WINDOW`, `END_DISPLAY_SET`).
  - `PGSMergeContext`: `buffer_pkt`, `in`, `presentation_found`, accumulated `pkt_flags`.
- **Dependencies:** packet helpers, `AV_RB16`, logging.
- **Integration role:** Subtitle stream normalizer; outputs one packet per complete display set when possible.
- **Risks:** Malformed segment parsing marks output `CORRUPT`; partial leftovers at EOF are forced out as corrupt.
- **Study notes:** Detects keyframe semantics from presentation segment state bits; supports passthrough when packet already complete.

## `sources/multimedia/ffmpeg/libavcodec/bsf/prores_metadata.c`
- **Purpose:** Patch ProRes frame header color metadata fields in-band.
- **Important symbols/config:**
  - `ProresMetadataContext`: `color_primaries`, `transfer_characteristics`, `matrix_coefficients`.
  - `prores_metadata_init()` validates allowed primaries/colorspace values.
  - Filter edits bytes at `buf[22..24]` (`8+14..16`) after header checks.
- **Dependencies:** `AV_RL32/AV_RB16`, writable packet conversion, AVOption enums.
- **Integration role:** Video metadata correction without re-encode.
- **Risks:** Only limited enum values validated (TRC less constrained in init); invalid/short frame rejected.
- **Study notes:** Uses `"icpf"` frame signature and minimum header size checks before mutation.

## `sources/multimedia/ffmpeg/libavcodec/bsf/remove_extradata.c`
- **Purpose:** Strip in-band parameter/header units from packet starts for multiple codecs.
- **Important symbols/config:**
  - Splitters: `av1_split`, `h264_split`, `hevc_split`, `mpegvideo_split`, `mpeg4video_split`, `vc1_split`.
  - `freq` option controls when stripping applies: keyframes/all/non-keyframes.
- **Dependencies:** codec parsers/start-code scanners (`avpriv_find_start_code`, AV1/VC1 helpers, HEVC/H264 constants).
- **Integration role:** Makes payload cleaner/leaner when extradata already carried out-of-band.
- **Risks:** Pointer/size adjusted in-place (`pkt->data += i`); wrong split heuristic can remove needed bytes; codec-specific assumptions.
- **Study notes:** BSF name is `"remove_extra"` though file/context says remove_extradata; option alias mapping should be reviewed (`"k"` maps non-keyframe).

## `sources/multimedia/ffmpeg/libavcodec/bsf/setts.c`
- **Purpose:** Expression-based rewrite of packet `pts/dts/duration` with optional output timebase conversion.
- **Important symbols/config:**
  - `SetTSContext`: expressions (`ts`, `pts`, `dts`, `duration`), `time_base`, `prescale`, prev/current packet history.
  - Rich expression vars (`PREV_*`, `NEXT_*`, `START*`, `TB`, `TB_OUT`, `SR`, `NOPTS`).
  - Options: `ts`, `pts`, `dts`, `duration`, `time_base`, `prescale`.
- **Dependencies:** `av_expr_*`, packet buffering/ref APIs, rescale utilities.
- **Integration role:** Timing retimer for A/V/subtitle packet streams.
- **Risks:** One-packet lookahead buffering means delayed emission and EOF edge behavior; bad expressions can produce invalid/non-monotonic timestamps.
- **Study notes:** `cur_pkt` holds previous input while next packet seeds `NEXT_*` variables.

## `sources/multimedia/ffmpeg/libavcodec/bsf/showinfo.c`
- **Purpose:** Log packet-level diagnostics (`size`, `pts/dts/duration`, Adler32).
- **Important symbols/config:** `ShowinfoContext.nb_packets`; `showinfo_filter()` emits `AV_LOG_INFO`.
- **Dependencies:** `av_adler32_update`, timestamp formatting helpers.
- **Integration role:** Observability/debug BSF; payload unchanged.
- **Risks:** Logging overhead on high-throughput streams.
- **Study notes:** Simple counter-based packet index `n`.

## `sources/multimedia/ffmpeg/libavcodec/bsf/smpte436m_to_eia608.c`
- **Purpose:** Convert SMPTE-436M ANC payload packets into EIA-608 subtitle packets.
- **Important symbols/config:**
  - `init` rewrites output codec params to subtitle/EIA-608.
  - Iterates ANC blocks (`av_smpte_436m_anc_iter_*`), decodes SMPTE-291m 8-bit ANC, extracts CTA-708 CC triplets.
- **Dependencies:** `libavcodec/smpte_436m.h` ANC iterator/decode helpers.
- **Integration role:** Bridge from MXF ANC carriage to subtitle stream packets.
- **Risks:** Drops non-caption ANC content by design; returns `EAGAIN` when no CC in a packet; parse errors unref output.
- **Study notes:** Allocates output as `3 * cc_count` bytes and copies input packet props.

## `sources/multimedia/ffmpeg/libavcodec/bsf/trace_headers.c`
- **Purpose:** Decode-and-log codec headers/syntax elements via coded-bitstream (CBS) tracing.
- **Important symbols/config:**
  - `TraceHeadersContext`: `CodedBitstreamContext *cbc`, reusable fragment.
  - Init enables trace callbacks/log level; also traces extradata.
  - Filter logs packet summary, optional side-data parsing, then payload parse.
- **Dependencies:** CBS framework (`cbs.h`, `cbs_bsf.h`, `ff_cbs_*`).
- **Integration role:** Deep bitstream introspection tool across `ff_cbs_all_codec_ids`.
- **Risks:** Parse failures drop packet; high log volume.
- **Study notes:** `ff_cbs_fragment_reset` used after each read to reuse fragment buffer safely.

## `sources/multimedia/ffmpeg/libavcodec/bsf/truehd_core.c`
- **Purpose:** Strip TrueHD extension/substreams to produce core-compatible access units.
- **Important symbols/config:**
  - Parses MLP/TrueHD AU headers (`MLPHeaderInfo`, per-substream `AccessUnit` fields).
  - Rewrites AU header parity/size and possibly major sync metadata.
- **Dependencies:** bit readers, MLP parser/checksum (`ff_mlp_read_major_sync`, `ff_mlp_checksum16`).
- **Integration role:** Audio compatibility filter for consumers needing reduced TrueHD data.
- **Risks:** Complex bit-level rewrite; malformed packets rejected; relies on accurate header/substream accounting.
- **Study notes:** Keeps up to first 3 substreams, recalculates parity nibble and optional major sync header fields.

## `sources/multimedia/ffmpeg/libavcodec/bsf/vp9_metadata.c`
- **Purpose:** Modify VP9 frame-header color metadata using CBS generic BSF framework.
- **Important symbols/config:**
  - `VP9MetadataContext`: `color_space`, `color_range`, warning bitmask.
  - `vp9_metadata_update_fragment()` mutates key/intra-only headers under profile constraints.
  - Options: `color_space` (`unknown/bt601/.../rgb`), `color_range` (`tv/pc`).
- **Dependencies:** CBS VP9 types (`cbs_vp9.h`), generic CBS BSF helpers.
- **Integration role:** Safe structured header edits rather than raw byte pokes.
- **Risks:** Spec/profile combinations can be invalid; code logs warnings and sometimes coerces range for RGB.
- **Study notes:** Warn-once flags avoid repeated log spam for known incompatibilities.

## `sources/multimedia/ffmpeg/libavcodec/bsf/vp9_raw_reorder.c`
- **Purpose:** Reorder raw VP9 packet output to reconcile decode/output order and displayed frame order (including `show_existing_frame`).
- **Important symbols/config:**
  - 8-slot reference model (`FRAME_SLOTS`), per-frame state (`needs_output`, `needs_display`, `slots`, parsed header fields).
  - `vp9_raw_reorder_frame_parse()` parses minimal VP9 uncompressed header.
  - `vp9_raw_reorder_make_output()` may emit original frame or synthesize tiny `show_existing_frame` packet.
- **Dependencies:** bit read/write (`get_bits`, `put_bits`), packet memory management.
- **Integration role:** Stream-order correction for raw VP9 workflows.
- **Risks:** Not compatible with superframes; complex slot lifecycle can fail on invalid streams; synthesized packets depend on retained slot refs.
- **Study notes:** On slot overwrite, it may force immediate output of pending-to-display frame to preserve validity.

## `sources/multimedia/ffmpeg/libavcodec/bsf/vp9_superframe.c`
- **Purpose:** Merge cached invisible VP9 frames + next visible frame into VP9 superframe syntax.
- **Important symbols/config:**
  - `VP9BSFContext` cache of up to `MAX_CACHE=8` packets.
  - `merge_superframe()` builds index trailer with marker and per-frame sizes.
  - Detects existing superframe syntax and disallows mixing with cached naked frames.
- **Dependencies:** bit parsing for visibility detection; packet allocation/copy props.
- **Integration role:** Encoder/packaging interoperability where alt-ref frames should be bundled.
- **Risks:** Cache overflow on too many invisible frames; mixed syntax unsupported; side-data-only packets invalid when cache non-empty.
- **Study notes:** Invisible frames return `EAGAIN` until a visible frame arrives to trigger merged output.

## `sources/multimedia/ffmpeg/libavcodec/bsf/vp9_superframe_split.c`
- **Purpose:** Split VP9 superframe packets into single-frame packets.
- **Important symbols/config:**
  - `VP9SFSplitContext`: persistent `buffer_pkt`, parsed frame count/sizes/offset.
  - Parses superframe index trailer, validates cumulative sizes.
  - Invisible subframes get `pts = AV_NOPTS_VALUE`.
- **Dependencies:** `bytestream2`, bit parser for visibility bit, packet ref/move APIs.
- **Integration role:** Inverse of superframe merge; needed for consumers requiring one frame per packet.
- **Risks:** Invalid index/size yields hard error; partial-state handling depends on buffered packet integrity.
- **Study notes:** Passthrough for non-superframe packets and zero-sized packets.

## `sources/multimedia/ffmpeg/libavcodec/bsf/vvc_mp4toannexb.c`
- **Purpose:** Convert VVC/H.266 length-prefixed MP4 format to Annex B; prepend parameter sets before IRAP access.
- **Important symbols/config:**
  - `VVCBSFContext`: `length_size`, `extradata_parsed`.
  - `vvc_extradata_to_annexb()` parses `vvcc`, validates NAL types, rewrites `par_out->extradata` to startcode form.
  - Filter scans packet for IRAP, then rewrites each NAL with start codes and optional prepended extradata.
- **Dependencies:** bytestream parsing, VVC NAL constants, grow-packet/memory APIs.
- **Integration role:** Required converter for muxers/decoders expecting Annex B elementary stream.
- **Risks:** Strict size/type validation; malformed length fields cause invalid-data errors; duplicates extradata only once per IRAP packet (intentional).
- **Study notes:** If input already appears Annex B (`00 00 01`/`00 00 00 01`), init leaves packets untouched.

