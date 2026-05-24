# Research: sources/multimedia/sof/src/include/sof/audio/cadence/mp3_dec/xa_mp3_dec_api.h

Source group: `group-025874-e1cffdb7437a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/audio/cadence/mp3_dec/xa_mp3_dec_api.h`

### Purpose
Defines the public API contract for Cadence MP3 decoder integration: decoder-specific config parameter IDs, status/error code namespaces, metadata structs, and exported codec entry symbol.

### Important symbols and configuration
- `enum xa_config_param_mp3_dec`: numeric IDs used by generic `set/get config` API paths.
- Key params include output format/runtime info (`PCM_WDSZ`, `SAMP_FREQ`, `NUM_CHANNELS`, `BITRATE`), bitstream checks (`CRC_CHECK`), multichannel controls/status (`MCH_*`), channel mapping/config, and nonstandard stream toggles (`NONSTD_STRM_SUPPORT`).
- Conditional params under `#ifdef ENABLE_SCF_CRC` (e.g., `DAB_MP2`) change available config surface.
- `enum xa_mp3_dec_nonstd_strm_support`: currently defines relaxed bitrate/mode combination checking.
- `enum xa_mp3_dec_mch_status`: explicit multichannel capability/presence states.
- Error namespaces:
  - Config nonfatal/fatal enums.
  - Execute nonfatal/fatal enums.
  - All generated via `XA_ERROR_CODE(...)` with `XA_CODEC_MP3_DEC` (`1`) as codec namespace ID.
- `xa_mch_ext_hdr_info_t`: decoded multichannel extension header metadata container.
- Exported entrypoint: `xa_codec_func_t xa_mp3_dec;`.

### Dependencies
- `xa_apicmd_standards.h`: standard command framework (this header adds no MP3-specific commands).
- `xa_error_standards.h`: severity/class/error-code composition macros.
- `xa_type_def.h`: base types (`WORD`, `xa_codec_func_t`).
- Optional build flag dependency: `ENABLE_SCF_CRC`.

### Integration role
Acts as a stable interface layer between SOF/Cadence codec wrapper logic and the MP3 decoder implementation. Other components should treat enum values and error codes as protocol constants for configuring the decoder and interpreting runtime outcomes.

### Risks / gotchas
- Numeric API IDs are part of ABI-like contract; reordering/changing values can break integration.
- `#ifdef ENABLE_SCF_CRC` introduces build-dependent API/error surface; mixed builds may diverge.
- Error handling requires correct nonfatal vs fatal interpretation (`NEED_MORE`, `CRC_FAILED`, stream errors, etc.).
- Commented “apparently unused” fatal code suggests legacy/dead-path ambiguity.
- Pointer-like config (`MCH_COPYRIGHT_ID_PTR`) implies ownership/lifetime must be handled carefully by caller/callee agreement.

### Study notes
- Next step is to trace where these IDs are consumed in decoder command handlers (`set_config/get_config/execute`) to map exact behavior.
- Verify how SOF wrapper translates these Cadence error codes into framework-level statuses.
- Check multichannel extension use-sites to confirm when `xa_mch_ext_hdr_info_t` is filled/read.

