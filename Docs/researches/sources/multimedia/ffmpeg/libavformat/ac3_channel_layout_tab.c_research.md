# Research: sources/multimedia/ffmpeg/libavformat/ac3_channel_layout_tab.c

Source group: `group-023544-3d454f307629`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/.gitignore`
- **Purpose:** Ignore generated registries: `protocol_list.c`, `muxer_list.c`, `demuxer_list.c`.
- **Key config/symbols:** These files are auto-produced by FFmpeg build tooling, not hand-maintained sources.
- **Integration role:** Prevents accidental commits of machine-generated format/protocol lists used by `allformats.c`.
- **Risks:** Missing generation step in build scripts would break compile even though Git tree looks clean.
- **Study notes:** Trace generation pipeline when investigating missing muxer/demuxer registration.

### `sources/multimedia/ffmpeg/libavformat/3dostr.c`
- **Purpose:** Demuxer for 3DO STR audio (`ff_threedostr_demuxer`).
- **Key symbols/config:** `threedostr_probe`, `threedostr_read_header`, `threedostr_read_packet`; chunk tags `CTRL`, `SNDS`, `SHDR`, `SSMP`; codec support only `SDX2` -> `AV_CODEC_ID_SDX2_DPCM`.
- **Dependencies:** `avformat`, `demux`, `internal`, little/big-endian helpers from `intreadwrite`.
- **Integration role:** Enabled via `CONFIG_THREEDOSTR_DEMUXER` in `Makefile` and declared in `allformats.c`.
- **Risks/study notes:** Narrow codec support (`AVERROR_PATCHWELCOME` for others), strong assumptions on chunk layout, duration math depends on `ctrl_size` heuristics.

### `sources/multimedia/ffmpeg/libavformat/4xm.c`
- **Purpose:** Demuxer for 4X Technologies `.4xm` (`ff_fourxm_demuxer`), handling one video + multiple audio tracks.
- **Key symbols/config:** `FourxmDemuxContext`, `AudioTrack`, `parse_vtrk`, `parse_strk`, `GET_LIST_HEADER` macro; tags like `RIFF`, `4XMV`, `vtrk`, `strk`, `ifrm/pfrm/cfrm`, `snd_`.
- **Dependencies:** `avformat/avio/demux/internal`, `avcodec/internal` (limits/macros), `libavutil` memory/intfloat helpers.
- **Integration role:** Built with `CONFIG_FOURXM_DEMUXER += 4xm.o`; exported in `allformats.c`.
- **Risks/study notes:** Manual chunk scanning and variable offsets are parser-fragile; has integer/overflow checks but row/chunk corruption can still desync packet loop.

### `sources/multimedia/ffmpeg/libavformat/Makefile`
- **Purpose:** Build map for `libavformat` objects, feature gates, test programs, and tools.
- **Key symbols/config:** Massive `OBJS-$(CONFIG_...)` matrix for muxers/demuxers/protocols; `SHLIBOBJS` duplicated tables; `TESTPROGS`, `TOOLS`.
- **Dependencies:** Tied to global configure flags (`CONFIG_*`, `HAVE_*`) and generated list files.
- **Integration role:** Authoritative source for which source files compile into `libavformat` under each configuration.
- **Risks/study notes:** Mis-gating causes unresolved externs or missing formats at runtime; keep aligned with `allformats.c` extern declarations and generated list scripts.

### `sources/multimedia/ffmpeg/libavformat/a64.c`
- **Purpose:** Raw muxer for Commodore 64 A64 video (`ff_a64_muxer`).
- **Key symbols/config:** `a64_write_header`; supports `AV_CODEC_ID_A64_MULTI` and `A64_MULTI5`; uses extradata.
- **Dependencies:** `rawenc` for `ff_raw_write_packet`, codec parameter APIs.
- **Integration role:** Enabled by `CONFIG_A64_MUXER`.
- **Risks/study notes:** Header buffer initializes 5 bytes but only writes 2 (`avio_write(..., 2)`), which looks intentional/legacy but easy to misread as bug.

### `sources/multimedia/ffmpeg/libavformat/aacdec.c`
- **Purpose:** Raw ADTS AAC demuxer (`ff_aac_demuxer`) with ID3/APE metadata handling.
- **Key symbols/config:** `adts_aac_probe`, `adts_aac_resync`, `adts_aac_read_packet`, `handle_id3`; `ADTS_HEADER_SIZE=7`.
- **Dependencies:** `id3v1`, `id3v2`, `apetag`, `avio_internal`, parsing helpers.
- **Integration role:** `CONFIG_AAC_DEMUXER += aacdec.o ...`; parser configured with `AVSTREAM_PARSE_FULL_RAW`.
- **Risks/study notes:** Resync on corrupt streams can be expensive; metadata blocks between frames are supported but increase control-flow complexity.

### `sources/multimedia/ffmpeg/libavformat/aadec.c`
- **Purpose:** Audible `.aa` demuxer with TEA-based decryption (`ff_aa_demuxer`).
- **Key symbols/config:** `AADemuxContext`, `aa_fixed_key` option, TOC/dictionary parsing, `aa_read_seek` chapter-aware seeking.
- **Dependencies:** `libavutil/tea`, dict/string/intreadwrite, demux internals.
- **Integration role:** `CONFIG_AA_DEMUXER`; exposes decoding option `aa_fixed_key`.
- **Risks/study notes:** Security-sensitive key derivation logic; strict assumptions about codec names (`mp332/acelp16/acelp85`) and fixed block sizes.

### `sources/multimedia/ffmpeg/libavformat/aaxdec.c`
- **Purpose:** CRI AAX demuxer (`ff_aax_demuxer`) parsing UTF table schema and segmented audio payload.
- **Key symbols/config:** `AAXContext`, `AAXColumn`, `AAXSegment`, column flags/types enums, `get_pts`.
- **Dependencies:** `avio_internal`, demux/internal, memory allocators.
- **Integration role:** `CONFIG_AAX_DEMUXER`; currently handles `"AAX"` codec path mapping to ADX.
- **Risks/study notes:** Schema/table parsing is complex and brittle; segment overlap checks exist, but malformed offsets can still create subtle failures.

### `sources/multimedia/ffmpeg/libavformat/ac3_channel_layout_tab.c`
- **Purpose:** Pulls AC-3 channel layout table object into `libavformat` shared build scope.
- **Key symbols/config:** Includes `libavcodec/ac3_channel_layout_tab.h` only.
- **Dependencies:** Cross-library symbol sharing.
- **Integration role:** Referenced through `SHLIBOBJS-$(CONFIG_HLS_DEMUXER)` / `MOV_DEMUXER` in Makefile.
- **Risks/study notes:** Minimal logic; mainly a build-link artifact.

### `sources/multimedia/ffmpeg/libavformat/ac3dec.c`
- **Purpose:** Raw AC-3 and E-AC-3 demuxers (`ff_ac3_demuxer`, `ff_eac3_demuxer`).
- **Key symbols/config:** Shared `ac3_eac3_probe` with endian-swapped sync handling, header parse via `av_ac3_parse_header`, CRC validation.
- **Dependencies:** `ac3_parser`, CRC utilities, `rawdec`.
- **Integration role:** Compiled conditionally with `CONFIG_AC3_DEMUXER` / `CONFIG_EAC3_DEMUXER`.
- **Risks/study notes:** Probe complexity guards false positives vs MPEG data; keep scoring thresholds aligned with other raw probes.

### `sources/multimedia/ffmpeg/libavformat/ac4dec.c`
- **Purpose:** Raw AC-4 demuxer (`ff_ac4_demuxer`).
- **Key symbols/config:** `ac4_probe` scans sync `0xAC40/0xAC41`; variable length field including `0xFFFF` extended size.
- **Dependencies:** demux/raw packet helpers.
- **Integration role:** `CONFIG_AC4_DEMUXER`.
- **Risks/study notes:** `read_packet` trusts framing once probe passes; truncated/corrupt frame size can propagate read errors.

### `sources/multimedia/ffmpeg/libavformat/ac4enc.c`
- **Purpose:** Raw AC-4 muxer (`ff_ac4_muxer`) with optional CRC footer.
- **Key symbols/config:** `AC4Context.write_crc` AVOption; sync word toggles `AC40` vs `AC41`; 16-bit or extended 24-bit size field.
- **Dependencies:** CRC table, mux API, AVOptions.
- **Integration role:** `CONFIG_AC4_MUXER`.
- **Risks/study notes:** CRC written little-endian (`avio_wl16`) by design of format variant; mismatched reader expectations are a compatibility risk.

### `sources/multimedia/ffmpeg/libavformat/acedec.c`
- **Purpose:** tri-Ace ACE container demuxer (`ff_ace_demuxer`) producing ATRAC3 stream.
- **Key symbols/config:** `ace_probe` validates `AAC ` + `ASC ` structures; builds fixed 14-byte extradata.
- **Dependencies:** demux/internal, endian helpers.
- **Integration role:** `CONFIG_ACE_DEMUXER`.
- **Risks/study notes:** Hardcoded block-align mapping by `codec` values (4/5/else) can reject unknown variants.

### `sources/multimedia/ffmpeg/libavformat/acm.c`
- **Purpose:** Interplay ACM demuxer (`ff_acm_demuxer`) as raw framed stream with extradata.
- **Key symbols/config:** Magic `0x97280301`; `ff_get_extradata(...,14)`; codec `AV_CODEC_ID_INTERPLAY_ACM`.
- **Dependencies:** `rawdec`, demux internals.
- **Integration role:** `CONFIG_ACM_DEMUXER += acm.o rawdec.o`.
- **Risks/study notes:** Duration/sample-rate/channels derived from small extradata header; malformed files fail fast.

### `sources/multimedia/ffmpeg/libavformat/act.c`
- **Purpose:** ACT voice file demuxer (`ff_act_demuxer`) with custom packet byte reordering to G.729 frames.
- **Key symbols/config:** `ACTContext` with chunk tracking and temp packet state; RIFF/WAVE probe heuristic.
- **Dependencies:** WAV header parser (`riff.h`), `avio_internal`.
- **Integration role:** `CONFIG_ACT_DEMUXER`.
- **Risks/study notes:** Legacy/quirky handling of 4400 vs 8000 Hz paths; heavy fixed offsets and chunk assumptions.

### `sources/multimedia/ffmpeg/libavformat/adp.c`
- **Purpose:** ADP/DTK demuxer (`ff_adp_demuxer`) for `AV_CODEC_ID_ADPCM_DTK`.
- **Key symbols/config:** Probe checks repeated 32-byte pattern symmetry; fixed stereo 48k assumption.
- **Dependencies:** channel layout helpers, demux/internal.
- **Integration role:** `CONFIG_ADP_DEMUXER`.
- **Risks/study notes:** Heuristic probe may under-detect short files; packet read is fixed 1024 bytes regardless of source framing.

### `sources/multimedia/ffmpeg/libavformat/ads.c`
- **Purpose:** Sony PS2 ADS/SS2 demuxer (`ff_ads_demuxer`).
- **Key symbols/config:** Header tags `SShd`/`SSbd`; codec switch PCM planar vs ADPCM PSX; block align from channel count and `align`.
- **Dependencies:** channel layout, demux internals.
- **Integration role:** `CONFIG_ADS_DEMUXER`.
- **Risks/study notes:** Duration formula only set for ADPCM path and assumes specific header sizing.

### `sources/multimedia/ffmpeg/libavformat/adtsenc.c`
- **Purpose:** ADTS AAC muxer (`ff_adts_muxer`) with optional ID3v2 and APE trailer tags.
- **Key symbols/config:** `ADTSContext`, `adts_decode_extradata`, PCE copy when `channel_conf==0`, options `write_id3v2`, `write_apetag`, `write_mpeg2`.
- **Dependencies:** MPEG-4 audio config parser, bitstream writers, id3/apetag helpers.
- **Integration role:** `CONFIG_ADTS_MUXER += adtsenc.o ...`.
- **Risks/study notes:** Strict AOT/channel/sample-index validation; frame length cap (`ADTS_MAX_FRAME_BYTES`) prevents oversized packets.

### `sources/multimedia/ffmpeg/libavformat/adxdec.c`
- **Purpose:** CRI ADX/AHX demuxer (`ff_adx_demuxer`).
- **Key symbols/config:** `ADXDemuxerContext.header_size`; probe checks `0x8000` and `(c)CRI`; dual codec path via extradata field (`3` ADPCM_ADX, `16` AHX).
- **Dependencies:** rawdemux context, extradata helpers.
- **Integration role:** `CONFIG_ADX_DEMUXER += adxdec.o rawdec.o`.
- **Risks/study notes:** Packet trimming aligns to block boundaries; malformed remainder handling can mark/clear corruption flags.

### `sources/multimedia/ffmpeg/libavformat/aeadec.c`
- **Purpose:** MD STUDIO AEA demuxer (`ff_aea_demuxer`) for ATRAC1.
- **Key symbols/config:** Probe validates repeated side-info structure; header reads title, channels, fixed 44.1kHz.
- **Dependencies:** `pcm.h` for seek helper, `avio_internal`.
- **Integration role:** `CONFIG_AEA_DEMUXER += aeadec.o pcm.o`.
- **Risks/study notes:** Tight format assumptions; channel bounds check allows up to 8 even though format context comments focus on 1/2.

### `sources/multimedia/ffmpeg/libavformat/aeaenc.c`
- **Purpose:** MD STUDIO AEA muxer (`ff_aea_muxer`) writing 2048-byte header and raw ATRAC1 payload.
- **Key symbols/config:** Validates channels (1/2) and sample rate (44100); optional title metadata; rewrites block count in trailer if seekable.
- **Dependencies:** `ff_raw_write_packet`, `ffio_fill`.
- **Integration role:** `CONFIG_AEA_MUXER += aeaenc.o rawenc.o`.
- **Risks/study notes:** Trailer block count relies on `st->nb_frames`; non-seekable output leaves header count unset.

### `sources/multimedia/ffmpeg/libavformat/afc.c`
- **Purpose:** AFC demuxer (`ff_afc_demuxer`) for stereo ADPCM_AFC.
- **Key symbols/config:** `AFCDemuxContext.data_end`; extradata[0] set to bits/ch; data window from header.
- **Dependencies:** channel layout and demux internals.
- **Integration role:** `CONFIG_AFC_DEMUXER`.
- **Risks/study notes:** No probe; selected mainly by extension/user choice, so mis-detection risk on arbitrary input.

### `sources/multimedia/ffmpeg/libavformat/aiff.c`
- **Purpose:** Shared AIFF codec-tag mapping table used by muxer/demuxer.
- **Key symbols/config:** `ff_codec_aiff_tags`, `ff_aiff_codec_tags_list`.
- **Dependencies:** codec IDs, `internal.h` tag utility macros.
- **Integration role:** Referenced by `aiffdec.c`/`aiffenc.c` via `aiff.h`.
- **Risks/study notes:** Tag collisions/duplicates (`NONE`, `in24`, etc.) are format-legacy quirks to understand during compatibility debugging.

### `sources/multimedia/ffmpeg/libavformat/aiff.h`
- **Purpose:** Shared declarations for AIFF tag tables.
- **Key symbols/config:** externs for `ff_codec_aiff_tags` and list.
- **Dependencies:** `internal.h`.
- **Integration role:** Common contract between AIFF mux/demux translation logic.
- **Risks/study notes:** Minimal, but required for consistent codec tag resolution across components.

### `sources/multimedia/ffmpeg/libavformat/aiffdec.c`
- **Purpose:** AIFF/AIFF-C demuxer (`ff_aiff_demuxer`) with metadata, channel layout, extradata, and chunk parsing.
- **Key symbols/config:** `AIFFInputContext`, `get_aiff_header`, `get_tag`, `get_meta`; handles `COMM`, `SSND`, `ID3 `, `CHAN`, `wave`, `APPL`.
- **Dependencies:** `mov_chan`, `id3v2`, `replaygain`, `pcm` seek helper, AIFF tag table.
- **Integration role:** `CONFIG_AIFF_DEMUXER += aiffdec.o aiff.o ...`.
- **Risks/study notes:** Chunk-order tolerant but complex; many codec-specific paths (QDM2/QCELP/ADPCM variants) make regression risk high.

### `sources/multimedia/ffmpeg/libavformat/aiffenc.c`
- **Purpose:** AIFF/AIFF-C muxer (`ff_aiff_muxer`) with optional ID3v2 and cover-art packet buffering.
- **Key symbols/config:** `AIFFOutputContext`, `aiff_write_header/packet/trailer`, `put_id3v2_tags`, options `write_id3v2`, `id3v2_version`.
- **Dependencies:** `id3v2`, MOV channel writer, packet list utilities.
- **Integration role:** `CONFIG_AIFF_MUXER += aiffenc.o aiff.o id3v2enc.o`.
- **Risks/study notes:** Trailer backpatch requires seekable output; picture handling stores one packet per video stream and warns on extras.

### `sources/multimedia/ffmpeg/libavformat/aixdec.c`
- **Purpose:** CRI AIX demuxer (`ff_aix_demuxer`) for multi-stream ADX packets.
- **Key symbols/config:** Parses segment list / stream list, then `AIXP` chunks carrying per-stream data + duration.
- **Dependencies:** demux/internal helpers.
- **Integration role:** `CONFIG_AIX_DEMUXER`.
- **Risks/study notes:** Offset arithmetic uses fixed structure sizes; malformed segment counts or stream tables can invalidate seek/read flow.

### `sources/multimedia/ffmpeg/libavformat/allformats.c`
- **Purpose:** Central format/protocol registration and iterator implementation for muxers/demuxers.
- **Key symbols/config:** Huge `extern` declarations, includes generated `muxer_list.c`/`demuxer_list.c`, `av_muxer_iterate`, `av_demuxer_iterate`, `avpriv_register_devices`.
- **Dependencies:** `internal.h`, `demux.h`, `mux.h`, atomics.
- **Integration role:** Runtime discovery layer consumed by API callers and CLI tooling.
- **Risks/study notes:** Must stay consistent with generated lists and Makefile selection; mismatch yields missing formats despite compiled objects.

### `sources/multimedia/ffmpeg/libavformat/alp.c`
- **Purpose:** LEGO Racers ALP demuxer and muxer (`ff_alp_demuxer`/`ff_alp_muxer`) for `.tun` and `.pcm`.
- **Key symbols/config:** `ALPHeader`, `ALPMuxContext`, `ALPType` option (`auto/tun/pcm`), `ALP_TAG`.
- **Dependencies:** `avio_internal`, `rawenc`, AVOptions, channel layout utilities.
- **Integration role:** `CONFIG_ALP_DEMUXER/MUXER`.
- **Risks/study notes:** Hard limits: ≤2 channels, sample rate ≤44100, TUN forced 22050; seek implementation only supports `pts==0`.

### `sources/multimedia/ffmpeg/libavformat/amr.c`
- **Purpose:** AMR family demux/mux support: containerized `amr`, raw `amrnb`, raw `amrwb`.
- **Key symbols/config:** Headers `#!AMR...`; packed mode-size tables; probe/read paths under `#if CONFIG_*`.
- **Dependencies:** rawdec/rawenc helpers, parsing flags, channel layout.
- **Integration role:** `CONFIG_AMR_DEMUXER/MUXER`, `CONFIG_AMRNB_DEMUXER`, `CONFIG_AMRWB_DEMUXER`.
- **Risks/study notes:** Raw probes are heuristic and can false-trigger on random data; multichannel header variants are accepted for AMR file demuxer.

### `sources/multimedia/ffmpeg/libavformat/amvenc.c`
- **Purpose:** Dedicated AMV muxer (`ff_amv_muxer`) implementing intentionally nonstandard AVI subset behavior.
- **Key symbols/config:** `AMVContext`; strict V-A interleave enforcement (`amv_pad`), header backpatch fields, dummy audio/video padding packets.
- **Dependencies:** RIFF helpers, mux internals, packet utilities.
- **Integration role:** `CONFIG_AMV_MUXER`.
- **Risks/study notes:** Very format-specific hacks (zero tag sizes, no index) are compatibility-critical; wrong frame order or audio block sizes can break players.

### `sources/multimedia/ffmpeg/libavformat/anm.c`
- **Purpose:** Deluxe Paint Animation demuxer (`ff_anm_demuxer`).
- **Key symbols/config:** `AnmDemuxContext`, fixed `MAX_PAGES=256`, page table parsing, `find_record`.
- **Dependencies:** demux/internal and endian helpers.
- **Integration role:** `CONFIG_ANM_DEMUXER`.
- **Risks/study notes:** Uses page-table offsets and `(page<<16)` positioning assumptions; corruption can produce invalid page transitions.

### `sources/multimedia/ffmpeg/libavformat/apac.c`
- **Purpose:** Raw APAC demuxer (`ff_apac_demuxer`) with short chunked header parse.
- **Key symbols/config:** Probe for `APAC/PROF/NAD ` then `PFMT` and `PAD ` chunks; codec fixed `AV_CODEC_ID_APAC`.
- **Dependencies:** `rawdec`, demux/internal.
- **Integration role:** `CONFIG_APAC_DEMUXER += apac.o rawdec.o`.
- **Risks/study notes:** Relies on chunk order and little-endian size fields; extension is `.apc` here, easy to confuse with Cryo APC demuxer.

### `sources/multimedia/ffmpeg/libavformat/apc.c`
- **Purpose:** CRYO APC demuxer (`ff_apc_demuxer`) for `ADPCM_IMA_APC`.
- **Key symbols/config:** Probe for `"CRYO_APC"`; reads predictor extradata and channel flag.
- **Dependencies:** demux core, channel layout utilities.
- **Integration role:** `CONFIG_APC_DEMUXER`.
- **Risks/study notes:** Very lightweight parser; mostly trusts header values after magic check, so malformed metadata can propagate into decode setup.

