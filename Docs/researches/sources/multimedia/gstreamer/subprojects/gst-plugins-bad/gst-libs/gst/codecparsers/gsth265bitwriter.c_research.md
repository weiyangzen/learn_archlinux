# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265bitwriter.c

Source group: `group-024372-139feb5fe461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth264parser.c`

**Purpose**
- Core H.264 codecparser implementation for GStreamer: identifies NAL units (Annex B + AVC), parses SPS/PPS/slice/SEI, maintains parser state (`last_sps`, `last_pps`), and can also write/insert selected SEI NALs.

**Important symbols/configuration**
- State + lifecycle: `gst_h264_nal_parser_new/free`, internal SPS/PPS tables.
- NAL identification: `gst_h264_parser_identify_nalu[_unchecked]`, `gst_h264_parser_identify_nalu_avc`, `gst_h264_parser_identify_and_split_nalu_avc`.
- Parameter set parsing/updating: `gst_h264_parser_parse_sps/pps/subset_sps`, `gst_h264_parser_update_sps/pps`.
- Slice parsing: `gst_h264_parser_parse_slice_hdr` plus helpers for ref list mods, pred weight, dec-ref-pic marking.
- SEI parsing/writing: `gst_h264_parser_parse_sei`, `gst_h264_create_sei_memory[_avc]`, `gst_h264_parser_insert_sei[_avc]`.
- Utility transforms: zigzag/raster quant matrix conversion; framerate estimation from VUI + pic timing.
- Static spec tables: default scaling lists, zigzag maps, SAR map (`aspect_ratios`).

**Dependencies**
- `nalutils.h` (`NalReader`, `NalWriter`, start-code scan, EPB handling).
- GStreamer base bit/byte readers and GLib memory/array utilities.
- Public ABI/types from `gsth264parser.h`.

**Integration role**
- Shared library layer used by depayloaders/parsers/encoders/decoders to interpret and rewrite H.264 elementary streams consistently, including HRD/VUI/SEI metadata paths.

**Risks / caveats**
- API contract drift risk: `gst_h264_parser_parse_slice_hdr()` takes `parse_pred_weight_table` and `parse_dec_ref_pic_marking` flags but current body parses those sections unconditionally when syntax requires.
- Heavy dynamic allocation in MVC subset SPS copy/parse and SEI payload handling; misuse can leak if callers skip corresponding clear/free APIs.
- Many spec-bound checks use warnings + fallback behavior; malformed streams may parse “successfully” with sanitized fields.
- `gst_h264_parser_identify_and_split_nalu_avc()` intentionally tolerates malformed packetized NALs; downstream must not assume pristine input.

**Study notes**
- Track stateful dependencies: slice/SEI parsing correctness depends on previously parsed SPS/PPS and `last_sps`.
- Review `nalutils.h` macros (`READ_*`, `WRITE_*`) to understand bounds/error flow.
- SEI handling is selective; unsupported SEI is preserved as raw payload (`UNHANDLED_PAYLOAD`) rather than decoded.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth264parser.h`

**Purpose**
- Public unstable API surface for H.264 parsing structures/enums/functions used by codecparser clients.

**Important symbols/configuration**
- Limits/macros: `GST_H264_MAX_SPS_COUNT`, `GST_H264_MAX_PPS_COUNT`, slice-type helper macros, MVC/SVC NAL checks.
- Core enums: `GstH264Profile`, `GstH264NalUnitType`, parser result codes, SEI payload types, slice types, levels.
- Public structs: `GstH264NalUnit`, `GstH264SPS`, `GstH264PPS`, `GstH264SliceHdr`, VUI/HRD, SEI payload structs, decoder config record.
- API entry points mirror `.c`: identify/parse/update/clear, SEI creation/insertion, avcC parsing, utility conversions.

**Dependencies**
- GStreamer core types + codecparsers prelude.
- Coupled to implementation in `gsth264parser.c`.

**Integration role**
- ABI contract between codecparser library and all users in plugins/elements relying on detailed bitstream metadata.

**Risks / caveats**
- Explicit unstable API warning (`GST_USE_UNSTABLE_API`); fields/functions may change across releases.
- Large exposed structs require callers to respect init/clear semantics precisely; shallow copies are unsafe for pointer-owning members.
- Documentation has minor typos/inconsistencies (non-functional but can mislead codegen/readers).

**Study notes**
- Treat this header as authoritative data model for parsed H.264 syntax.
- Pay attention to “Since:” tags for compatibility gating in downstream code.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265bitwriter.c`

**Purpose**
- H.265/HEVC bitstream writer: serializes VPS/SPS/PPS/slice headers/SEI/AUD/filler and converts raw RBSP to NAL format (Annex B or packetized).

**Important symbols/configuration**
- Writer result path uses `GstH265BitWriterResult` + `have_space` to distinguish invalid data vs output buffer exhaustion.
- Core public functions: `gst_h265_bit_writer_vps/sps/pps/slice_hdr/sei/aud/filler/convert_to_nal`.
- Critical helpers: profile-tier-level writer, HRD/VUI writers, scaling-list writer, short-term RPS writer, pred-weight writer.
- Extensive syntax constraints via `WRITE_UE_MAX`, `WRITE_SE_RANGE`, and profile/feature support checks.

**Dependencies**
- `gsth265bitwriter.h` + `gsth265parser.h` data model.
- `nalutils.h` `NalWriter` for RBSP/trailing bits/emulation prevention.
- `gst/base/gstbitwriter.h` and GLib/GStreamer utilities.

**Integration role**
- Emission path counterpart to parser side: enables constructing compliant HEVC parameter/header NALs from structured metadata (useful for muxers, transcoders, metadata insertion pipelines).

**Risks / caveats**
- Many feature paths intentionally unsupported (multi-layer, 3D, some sub-layer profile data, prefix SEI), returning errors.
- Buffer sizing is caller-managed; insufficient output returns `NO_MORE_SPACE`.
- High bug risk area in SEI writer implementation: payload-type/size decrement logic uses `-= -0xff` (sign error), and loop-local bitwriter handling appears inconsistent; warrants focused validation before production use.
- Bit-exact conformance depends on accurate pre-filled parser structs (no deep semantic validation beyond bounds checks).

**Study notes**
- Start validation with round-trip tests: parser -> struct -> writer -> parser for VPS/SPS/PPS/slice/SEI.
- Prioritize auditing `gst_h265_bit_writer_sei()` and payload length encoding behavior.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265bitwriter.h`

**Purpose**
- Public API header for HEVC bitstream writing helpers.

**Important symbols/configuration**
- `GstH265BitWriterResult` enum (`OK`, `INVALID_DATA`, `NO_MORE_SPACE`, `ERROR`).
- Function prototypes for writing VPS/SPS/PPS/slice/SEI/AUD/filler and RBSP->NAL conversion with format controls (`start_code`, `packetized`, prefix size, trailing bits).

**Dependencies**
- Depends on `gsth265parser.h` struct definitions for input models.

**Integration role**
- Stable entry layer for components that need to synthesize/patch HEVC headers without manual bit packing.

**Risks / caveats**
- API expects fully-populated, internally consistent parser structs; mismatch between linked objects (e.g., `pps->sps`, `sps->vps`) causes failures.
- No automatic buffer growth in public APIs; caller must provision sufficient output.

**Study notes**
- Use this header with parser-populated structs for safest field consistency.
- Keep explicit version gating (`Since: 1.30`) in downstream compatibility code.

