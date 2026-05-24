# Research: sources/multimedia/sof/src/include/module/iadk/adsp_error_code.h

Source group: `group-025861-d5b85c06f624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/module/iadk/adsp_error_code.h`

### Purpose
Defines a shared ADSP error-code contract for IADK/ADSP-facing C interfaces. It standardizes numeric return values so modules, factories, and system-agent paths report failures consistently.

### Important symbols / configuration
- `typedef uint32_t AdspErrorCode;`
  - Fixed-width, C-friendly error type for ABI stability.
- Core/general codes:
  - `ADSP_NO_ERROR (0)`
  - `ADSP_INVALID_PARAMETERS (1)`
  - `ADSP_BUSY_RESOURCE (4)`
  - `ADSP_FATAL_FAILURE (6)` (critical condition; caller/system should stop interacting with the module instance)
  - `ADSP_OUT_OF_MEMORY (15)`
  - `ADSP_INVALID_TARGET (142)`
  - `ADSP_SERVICE_UNAVAILABLE (143)`
- Interface-scoped codes:
  - System agent: `ADSP_MODULE_CREATION_FAILURE (16)`
  - Processing module factory: `ADSP_INVALID_IBS (17)`, `ADSP_INVALID_OBS (18)`, `ADSP_INVALID_CPC (19)`, `ADSP_INVALID_SETTINGS (20)`
  - Processing module interface: `ADSP_INVALID_CONFIGURATION (21)`, `ADSP_NO_CONFIGURATION (22)`
- Comment note indicates intended future merge with `intel_adsp::ErrorCode` into this namespaceless C type.

### Dependencies
- Only standard dependency: `<stdint.h>` for `uint32_t`.
- No external macros, enums, or platform headers required.

### Integration role
- Low-level common header for module/service APIs returning ADSP status.
- Likely consumed across C and C++ boundaries (explicitly namespaceless and 3rd-party C usage intent).
- Serves as a canonical mapping for error handling and control flow decisions in caller code.

### Risks / caveats
- Uses preprocessor `#define` constants rather than `enum`; weaker type safety and easier accidental value collision if extended inconsistently.
- Sparse/non-sequential numeric space (e.g., jump to 142/143) requires care when serializing/logging/bridging to other error domains.
- Merge TODO with `intel_adsp::ErrorCode` signals potential duplication/drift risk between C and C++ error taxonomies.

### Study notes
- Treat `ADSP_FATAL_FAILURE` as a hard-stop contract, not a recoverable warning.
- When reviewing call sites, check whether callers distinguish factory/configuration-specific errors (`17..22`) vs generic parameter errors (`1`).
- Good follow-up: locate translation layers (if any) between this header and `intel_adsp::ErrorCode` to assess consistency gaps.

