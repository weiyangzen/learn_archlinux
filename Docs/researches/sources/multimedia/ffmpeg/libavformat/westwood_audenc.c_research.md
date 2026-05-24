# Research: sources/multimedia/ffmpeg/libavformat/westwood_audenc.c

Source group: `group-023577-e234acb7c030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/vqf.c`
- **Purpose:** Demuxer for TwinVQ (`.vqf/.vql/.vqe`) audio containers.
- **Important symbols/config:** `VqfContext` bit-level state; `vqf_probe`; `vqf_read_header`; `vqf_read_packet`; `vqf_read_seek`; metadata conversion table `vqf_metadata_conv`.
- **Dependencies:** `avformat` core, bit/IO helpers (`avio_*`, `ffio_read_size`), metadata utilities, `AV_CODEC_ID_TWINVQ`.
- **Integration role:** Registers `ff_vqf_demuxer`; parses COMM/DATA chunks, sets codec params/extradata, emits framed packets with leading bit-offset bytes for decoder consumption.
- **Risks/study notes:** Strict mode table (sample-rate/bitrate combos) rejects unsupported streams; header/chunk-length validation is critical; packet framing depends on persisted `remaining_bits/last_frame_bits`, so seek math correctness is sensitive.

## `sources/multimedia/ffmpeg/libavformat/vvc.c`
- **Purpose:** H.266/VVC muxer-side helpers: Annex B → MP4 length-prefixed conversion and `vvcC` decoder configuration record generation.
- **Important symbols/config:** `VVCDecoderConfigurationRecord`, `VVCPTLRecord`, `VVCCNALUnitArray`; PTL parsers (`vvcc_parse_vps/sps/ptl`); writers (`vvcc_write`); public helpers `ff_vvc_annexb2mp4*`, `ff_isom_write_vvcc`.
- **Dependencies:** `libavcodec` bit readers/golomb/vvc constants, `nal` RBSP extraction/parsing, `avio` writers, `av_reallocp_array`.
- **Integration role:** Shared utility used by MP4/ISOBMFF-family muxers to create compliant VVC extradata and filtered payloads.
- **Risks/study notes:** Highly spec-coupled bit parsing; partial support for some NAL types (OPI/DCI handling limited); malformed bitstreams can stress bounds/consistency checks; `num_of_arrays` and completeness flags must match signaling expectations.

## `sources/multimedia/ffmpeg/libavformat/vvc.h`
- **Purpose:** Internal header declaring VVC muxing helper APIs.
- **Important symbols/config:** `ff_vvc_annexb2mp4`, `ff_vvc_annexb2mp4_buf`, `ff_isom_write_vvcc`.
- **Dependencies:** `AVIOContext` and FFmpeg integer types.
- **Integration role:** Contract between `vvc.c` and muxers needing VVC AnnexB/`vvcC` handling.
- **Risks/study notes:** Behavior depends on `filter_ps` and `ps_array_completeness`; callers must pass valid Annex B or prebuilt `vvcC`.

## `sources/multimedia/ffmpeg/libavformat/vvcdec.c`
- **Purpose:** Raw H.266/VVC elementary-stream demuxer probe module.
- **Important symbols/config:** `check_temporal_id`; `vvc_probe`; macro registration `FF_DEF_RAWVIDEO_DEMUXER(vvc, ...)`.
- **Dependencies:** `libavcodec/vvc.h` NAL type constants and raw demux framework.
- **Integration role:** Enables autodetection/opening of raw `.vvc/.h266` streams as `AV_CODEC_ID_VVC`.
- **Risks/study notes:** Probe is heuristic; false positives/negatives hinge on SPS/PPS/IRAP ordering and temporal-id checks.

## `sources/multimedia/ffmpeg/libavformat/w64.c`
- **Purpose:** Defines canonical Wave64 GUID constants.
- **Important symbols/config:** `ff_w64_guid_riff/wave/fmt/fact/data/summarylist`.
- **Dependencies:** `w64.h`.
- **Integration role:** Shared identifiers used by W64 demuxer/muxer logic in WAV modules.
- **Risks/study notes:** Constants must remain exact; any mismatch breaks chunk discovery.

## `sources/multimedia/ffmpeg/libavformat/w64.h`
- **Purpose:** Declarations for Wave64 GUID constants.
- **Important symbols/config:** `extern const uint8_t ...[16]` for RIFF/WAVE/FMT/FACT/DATA/SUMMARYLIST.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Public internal include for `wavdec.c`/`wavenc.c`.
- **Risks/study notes:** Header is simple; consistency with `w64.c` is the only concern.

## `sources/multimedia/ffmpeg/libavformat/wady.c`
- **Purpose:** Demuxer for Marble WADY (`.way`) DPCM audio.
- **Important symbols/config:** `wady_probe`; `wady_read_header`; `ff_wady_demuxer`; codec fixed to `AV_CODEC_ID_WADY_DPCM`.
- **Dependencies:** PCM helper packet/seek routines (`ff_pcm_read_packet/seek`), channel layout helpers.
- **Integration role:** Lightweight parser that sets parameters then delegates packet IO to generic PCM helpers.
- **Risks/study notes:** Header is minimally validated; relies on fixed offset seek to `0x30`; malformed headers can propagate bad stream params.

## `sources/multimedia/ffmpeg/libavformat/wavarc.c`
- **Purpose:** Demuxer for Waveform Archiver (`.wa`) containers with embedded RIFF-like metadata/extradata.
- **Important symbols/config:** `WavArcContext.data_end`; `wavarc_probe`; `wavarc_read_header`; `wavarc_read_packet`.
- **Dependencies:** AVIO helpers, extradata alloc/read APIs, chunk scanning with `ffio_read_size`.
- **Integration role:** Exposes codec `AV_CODEC_ID_WAVARC`, copies format block into extradata, streams fixed-size packet chunks.
- **Risks/study notes:** Trusts embedded RIFF markers in extradata; `data_end` arithmetic and chunk-length integrity are key to avoiding overread.

## `sources/multimedia/ffmpeg/libavformat/wavdec.c`
- **Purpose:** Main RIFF WAV + RF64/BW64 + Sony W64 demuxer implementation.
- **Important symbols/config:** `WAVDemuxContext`; options `ignore_length`, `max_size`; chunk scanners (`find_tag`, `find_guid`), header parsers (`wav_parse_fmt_tag`, `wav_parse_xma2_tag`, `wav_parse_bext_tag`), packet/seek functions.
- **Dependencies:** RIFF/WAV helpers (`ff_get_wav_header`, `ff_riff_info_conv`), ID3v2 parser, PCM and SPDIF helpers, W64 GUID tables.
- **Integration role:** Core audio ingest path for many WAV variants; also supports SMV-in-WAV dual audio/video mode and metadata/chapter extraction.
- **Risks/study notes:** Very branch-heavy legacy compatibility; chunk-size/seek handling is subtle (unaligned ID3, 64-bit ds64 sizes, unknown trailing chunks); SPDIF probing and SMV interleaving add complexity and edge-case risk.

## `sources/multimedia/ffmpeg/libavformat/wavenc.c`
- **Purpose:** WAV/W64 muxers with RF64 support, BWF `bext`, and optional peak-envelope chunk generation.
- **Important symbols/config:** `WAVMuxContext`; RF64 modes (`auto/always/never`); peak options (`write_peak`, `peak_block_size`, `peak_format`, `peak_ppv`); writers `wav_write_*` and `w64_write_*`.
- **Dependencies:** RIFF helpers (`ff_put_wav_header`, `ff_start_tag`), time APIs, metadata dictionary, W64 GUID constants.
- **Integration role:** Standard PCM/ADPCM export path for `.wav` and `.w64`; updates sizes/fact/ds64 at trailer for seekable outputs.
- **Risks/study notes:** Non-seekable outputs limit correctness of final sizes; RF64 rewriting logic and peak accumulation buffers are error-prone areas; codec constraints for peak chunk are strict.

## `sources/multimedia/ffmpeg/libavformat/wc3movie.c`
- **Purpose:** Demuxer for Wing Commander III `.mve` movie files (video + mono PCM audio).
- **Important symbols/config:** `Wc3DemuxContext`; chunk tags (`PALT`, `SHOT`, `VGA `, `AUDI`, etc.); `wc3_read_header/packet/close`.
- **Dependencies:** packet append/read helpers, metadata dictionary, channel-layout utilities.
- **Integration role:** Parses proprietary chunk stream, builds `AV_CODEC_ID_XAN_WC3` video packets and PCM audio packets with shared timeline.
- **Risks/study notes:** Unknown chunk handling is strict (invaliddata on unrecognized tags); palette handling depends on packet accumulation behavior; subtitle text chunks are logged only, not emitted as subtitle stream.

## `sources/multimedia/ffmpeg/libavformat/webm_chunk.c`
- **Purpose:** WebM live chunk muxer writing one init/header file plus per-cluster chunk files.
- **Important symbols/config:** `WebMChunkContext`; options `header`, `audio_chunk_duration`, `chunk_start_index`, `method`; lifecycle `webm_chunk_init`, `chunk_start/end`, `webm_chunk_write_packet`.
- **Dependencies:** Internal WebM muxer context (`ff_webm_muxer`), dynamic buffer IO, filename templating (`ff_bprint_get_frame_filename`).
- **Integration role:** Wrapper muxer around regular WebM writer, splitting output for DASH-like live workflows.
- **Risks/study notes:** Supports only one stream by design; chunk rollover rules differ for audio vs video (keyframe vs duration), so timestamp behavior matters; failure paths around dynamic buffers/IO-open must stay balanced.

## `sources/multimedia/ffmpeg/libavformat/webmdashenc.c`
- **Purpose:** Generates WebM DASH MPD manifests (static and live).
- **Important symbols/config:** `WebMDashMuxContext`, `AdaptationSet`; options like `adaptation_sets`, `live`, `chunk_duration_ms`, `utc_timing_url`; writers for MPD/Period/AdaptationSet/Representation.
- **Dependencies:** stream metadata keys (duration/cues/filename/etc.), codec descriptors, XML text emission through AVIO.
- **Integration role:** Manifest-only muxer (`write_packet` returns EOF) consuming metadata prepared by upstream chunking/transcoding steps.
- **Risks/study notes:** Strong dependence on metadata correctness and filename conventions (`*_representation.hdr/chk` for live); parser for `adaptation_sets` string is strict and easy to misconfigure.

## `sources/multimedia/ffmpeg/libavformat/webp_anim_dec.c`
- **Purpose:** Demuxer for animated WebP files (`VP8X`+animation chunks).
- **Important symbols/config:** `WebPAnimDemuxContext`; delay/loop options (`min_delay`, `default_delay`, `ignore_loop`, `usebgcolor`); chunk parsers for `ANIM`, `ANMF`, `ICCP`, `EXIF`, `XMP`.
- **Dependencies:** RIFF chunk IO, packet side-data APIs, seekback support (`ffio_ensure_seekback`), FFmpeg error-recognition flags.
- **Integration role:** Exposes `AV_CODEC_ID_WEBP_ANIM` packets and associated metadata/side data; implements optional file-loop playback at demux layer.
- **Risks/study notes:** Relies on chunk-order assumptions and loop seekability; duplicate/flag-mismatch chunk handling depends on `AV_EF_EXPLODE`; delay clamping policy affects playback timing.

## `sources/multimedia/ffmpeg/libavformat/webpenc.c`
- **Purpose:** WebP muxer supporting single-frame and animated outputs.
- **Important symbols/config:** `WebpContext`; `loop` option; packet classifier `is_animated_webp_packet`; frame assembler `flush`; trailer patching logic.
- **Dependencies:** bytestream writers, packet side handling through shared `ffformatcontext(s)->pkt`.
- **Integration role:** If input already from `webp_anim` encoder, passthroughs packets; otherwise constructs RIFF/VP8X/ANIM/ANMF wrapper around sequential frames.
- **Risks/study notes:** Header/size patching depends on seekable output and accurate frame-count state; mixed packet formats or malformed internal RIFF chunks can break skip/flag detection.

## `sources/multimedia/ffmpeg/libavformat/webvttdec.c`
- **Purpose:** WebVTT subtitle demuxer with cue parsing and seekable subtitle queue.
- **Important symbols/config:** `WebVTTContext` with `FFDemuxSubtitlesQueue`; `kind` option mapping to disposition; timestamp parser `read_ts`.
- **Dependencies:** subtitle utility layer (`ff_subtitles_*`), side-data APIs for cue identifier/settings.
- **Integration role:** Converts text cues into timed subtitle packets (`AV_CODEC_ID_WEBVTT`) and provides queue-based seeking.
- **Risks/study notes:** Parsing is tolerant but not fully spec-complete (header/style/region handling is skip-based); malformed cue timing breaks out early.

## `sources/multimedia/ffmpeg/libavformat/webvttenc.c`
- **Purpose:** WebVTT subtitle muxer.
- **Important symbols/config:** `webvtt_write_time`; `webvtt_write_header` (“WEBVTT” preamble); `webvtt_write_packet` including optional side-data identifier/settings.
- **Dependencies:** AVPacket side-data accessors and AVIO text output.
- **Integration role:** Serializes timed subtitle packets to standards-style `.vtt`.
- **Risks/study notes:** Assumes packet `pts`/`duration` are valid milliseconds; side-data sizes are bounds-checked to `INT_MAX`.

## `sources/multimedia/ffmpeg/libavformat/westwood_aud.c`
- **Purpose:** Demuxer for Westwood AUD audio (SND1 or IMA ADPCM WS).
- **Important symbols/config:** probabilistic `wsaud_probe`; `wsaud_read_header`; `wsaud_read_packet`; chunk signature `0x0000DEAF`.
- **Dependencies:** channel layout helpers, packet read helpers, Westwood codec IDs.
- **Integration role:** Produces audio packets and durations for legacy game audio assets.
- **Risks/study notes:** No strong file magic, so probe is heuristic; stereo SND1 unsupported (`PATCHWELCOME`); packet signature checks are main corruption guard.

## `sources/multimedia/ffmpeg/libavformat/westwood_audenc.c`
- **Purpose:** Muxer for Westwood AUD in ADPCM IMA WS form.
- **Important symbols/config:** `AUDMuxContext` counters; seekability check in `wsaud_write_init`; header/packet/trailer writers with `AUD_CHUNK_SIGNATURE`.
- **Dependencies:** AVIO seek/write primitives and codec sample-size assumptions.
- **Integration role:** Writes `.aud` files compatible with Westwood ADPCM layout.
- **Risks/study notes:** Requires seekable output to backpatch sizes; hardcoded ADPCM assumptions (no SND1/PCM mux path); packet size capped to fit 16-bit chunk fields.

## `sources/multimedia/ffmpeg/libavformat/westwood_vqa.c`
- **Purpose:** Demuxer for Westwood VQA video with embedded optional audio chunks.
- **Important symbols/config:** `WsVqaDemuxContext`; tag set (`VQHD/FINF/VQFR/VQFL/SND0/1/2`); `wsvqa_read_header` and `wsvqa_read_packet`.
- **Dependencies:** extradata loading, seekback buffering, dynamic stream creation when first audio chunk appears.
- **Integration role:** Emits `AV_CODEC_ID_WS_VQA` video packets and matching Westwood/PCM audio packets from chunked container.
- **Risks/study notes:** VQFL codebook chunks are deferred and appended to next VQFR via seekback, which is subtle and buffer-size sensitive; unknown chunk skipping is permissive but alignment-dependent.

