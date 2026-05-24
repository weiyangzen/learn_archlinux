# Research: sources/multimedia/sof/src/include/sof/audio/cadence/aac_dec/xa_aac_dec_api.h

Source group: `group-025873-a8cbeff72a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/audio/cadence/aac_dec/xa_aac_dec_api.h`

**Purpose**
- Public API contract for Cadence AAC/DAB+ decoder integration in SOF: configuration parameter IDs, stream/channel enums, error-code namespaces, metadata structs, and exported codec entry points.
- Acts as the ABI-facing header between generic codec framework code and Cadence decoder implementation (`xa_aac_dec`, `xa_dabplus_dec`).

**Important symbols / configuration**
- `enum xa_config_param_aac_dec`: core control surface for set/get config commands (downsampling, bitstream format, channel routing/map, SBR/DRC/PRL, concealment, sync-loss reset, frame-by-frame decode, etc.).
- Backward-compat aliases:
  - `XA_AACDEC_CONFIG_PARAM_EXTERNALSAMPLINGRATE` -> `...EXTERNAL_SAMPLERATE`
  - `XA_AACDEC_CONFIG_PARAM_SAMP_FREQ` -> `...OUT_SAMPLERATE`
- `XA_AACDEC_CHANNELMODE`: channel-layout IDs including MPEG-4 Amendment 4 variants and overlapping aliases (`..._7_CHANNEL` and `..._7_CHANNEL_FRONT` both `11`; `..._7_1_CHANNEL` and `..._7_1_CHANNEL_FRONT` both `19`).
- `XA_AACDEC_EBITSTREAM_TYPE`: ADIF/ADTS/LATM/LOAS/RAW/DAB+ stream typing; comments note some formats must be explicitly signaled (not auto-detectable).
- Error domains via `XA_ERROR_CODE(...)` with codec id `#define XA_CODEC_AAC_DEC 3`:
  - API class
  - Config class
  - Execute class
  - Fatal and nonfatal sets are both defined.
- Metadata/side-info structs:
  - `xa_aac_dec_dwnmix_metadata_t`
  - `xa_aac_dec_dwnmix_level_dvb_info_t`
  - `xa_aac_dec_parsed_drc_info_t`
  - `xa_aac_dec_parsed_pce_info_t`
- Exported function objects:
  - `DLL_SHARED xa_codec_func_t xa_aac_dec;`
  - `DLL_SHARED xa_codec_func_t xa_dabplus_dec;`

**Dependencies**
- Includes:
  - `xa_apicmd_standards.h` (command protocol)
  - `xa_error_standards.h` (error encoding macros/types)
  - `xa_type_def.h` (fixed-width types like `UWORD8`, `UWORD`, and `xa_codec_func_t`)
- Platform/export macros depend on `USE_DLL`, `_WIN32`, `_WINDLL`.
- C/C++ interop via `extern "C"`.

**Integration role**
- Used by higher-level codec wrapper/control paths to:
  - issue standardized config IDs,
  - interpret runtime errors consistently,
  - parse decoder-reported stream/channel metadata,
  - bind to Cadence decoder entry points in plugin/codec registry.
- Establishes compatibility expectations across multiple Cadence build flavors (AAC+, LOAS, DAB+, metadata-enabled builds).

**Risks / gotchas**
- Many params/errors are marked deprecated in comments but still present; callers may rely on stale IDs or expect behaviors no longer implemented.
- Numeric aliasing in channel modes can cause ambiguous telemetry/logging if code assumes one-to-one enum-to-string mapping.
- Several features are build-conditional (“for Loas build only”, “only if metadata support is present”); integration must guard unsupported controls.
- RAW/LATM detection limitations require explicit stream-type signaling; wrong format config likely causes parse failures.
- Typo/legacy comments (“Depricated/Depreciated”) indicate long-lived compatibility surface; treat as stable ABI despite documentation noise.

**Study notes**
- Trace where `XA_AACDEC_CONFIG_PARAM_*` IDs are consumed in SOF control path to map which knobs are actually wired.
- Verify enum-to-string utilities handle duplicate values safely.
- Audit handling of nonfatal execute errors (`INSUFFICIENT_FRAME_DATA`, `STREAM_CHANGE`, `HEADER_NOT_FOUND`) for recovery vs. reset behavior.
- Check whether DRC/PRL and DVB downmix structs are plumbed upstream or currently unused in pipeline logic.

