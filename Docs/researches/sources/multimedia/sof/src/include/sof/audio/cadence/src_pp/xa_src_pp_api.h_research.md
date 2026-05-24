# Research: sources/multimedia/sof/src/include/sof/audio/cadence/src_pp/xa_src_pp_api.h

Source group: `group-025876-73b7dbdbfb06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/sof/audio/cadence/src_pp/xa_src_pp_api.h`

### Purpose
Public API header for Cadence SRC post-processing codec variants (`xa_src_pp` / `xa_src384k_pp`) used by SOF integration. It defines configuration parameter IDs and standardized error codes for configuring and executing sample-rate conversion (including optional ASRC/cubic/custom modes).

### Important symbols and configuration
- `enum xa_config_param_src_pp`: numeric config keys for control interface.
  - Core runtime params: input/output sample rate, chunk sizes, channels, in/out buffer pointers, bytes per sample.
  - Capability/feature-gated params:
    - `...ENABLE_ASRC`, `...DRIFT_ASRC`, `...GET_DRIFT_FRACT_ASRC` (only with `ASRC_ENABLE` build).
    - `...ENABLE_CUBIC` (only with `POLYPHASE_CUBIC_INTERPOLATION`).
    - `...CUSTOM_MODE` (HiFi2 + `XA_CUSTOM_SRC_IMPL`).
- `#define XA_SRC_PP 3`: module ID used in error-code composition.
- PCM width helpers:
  - `TWO_BYTES_PER_SAMPLE`
  - `THREE_BYTES_PER_SAMPLE`
- Error enums grouped by class/severity:
  - Config non-fatal/fatal (`xa_error_nonfatal_config_src_pp`, `xa_error_fatal_config_src_pp`)
  - Execute non-fatal/fatal (`xa_error_nonfatal_execute_src_pp`, `xa_error_fatal_execute_src_pp`)
- Exported codec entrypoints:
  - `xa_codec_func_t xa_src_pp;`
  - `xa_codec_func_t xa_src384k_pp;`

### Dependencies
- Direct include: `xa_type_def.h`
  - Provides `xa_codec_func_t`, `XA_ERROR_CODE(...)`, and error taxonomy constants (`xa_severity_*`, `xa_class_*`).
- Implicit dependency on build-time feature macros controlling valid config surface.

### Integration role
Acts as the contract between host/framework code and Cadence SRC library:
- Host sets parameters via enum IDs in expected sequence.
- Host interprets error codes consistently using shared encoding macros.
- Linker/runtime resolves one of exposed codec function symbols depending on selected SRC library flavor.

### Risks and gotchas
- Feature flags can expose enum values that are invalid at runtime if library not built with matching macros.
- API-sequence and config-sequence errors are explicitly modeled; wrong init/config order is a realistic integration failure mode.
- Buffer pointer and bytes-per-sample validation are fatal on misconfiguration, so wrapper code must strongly validate before init/execute.
- `CUSTOM_MODE` availability is narrow (HiFi2 + specific compile switch), easy to misuse in portable code.

### Study notes
- Trace where these enum IDs are consumed (set/get command dispatcher) to confirm required order and defaults.
- Verify how SOF layer chooses between `xa_src_pp` and `xa_src384k_pp`.
- Check whether 24-bit PCM packing expectations align with `THREE_BYTES_PER_SAMPLE` usage in surrounding pipeline code.


