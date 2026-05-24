# Research: sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/inc/ToneMapGenerator.h

Source group: `group-020732-a2733aea3b8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/inc/ToneMapGenerator.h`

- **Purpose**: Declares the tone-mapping generator state and public API for producing tone-mapping LUT/config outputs from source/destination HDR metadata and transfer/primaries settings.
- **Important symbols/configuration**:
  - `SrcTmParams` / `DstTmParams`: compact cacheable input descriptors (metadata + transfer/primaries).
  - `ToneMapGenerator`: owns `AGMGenerator`, selected algorithm `tmAlgo`, allocator-init flag `memAllocSet`, and cached src/dst params.
  - `ToneMapGenerator_GenerateToneMappingParameters(...)`: main generation entrypoint; takes metadata, input/output transfer functions, output primaries, LUT dimension, and output struct.
  - `ToneMapGenerator_SetInternalAllocators(...)`: injects custom alloc/free and memory context.
- **Dependencies**:
  - Internal types from `ToneMapTypes.h` (`ToneMapHdrMetaData`, enums, `ToneMappingParameters`, `TMGReturnCode`, allocator typedefs).
  - `AGMGenerator.h` for AGM algorithm implementation/state.
- **Integration role**:
  - Serves as the API boundary between callers (likely driver/display pipeline code) and algorithm-specific LUT generation.
  - Caching fields suggest repeated calls may avoid recomputation when src/dst parameters are unchanged.
  - Allocator injection indicates integration with external memory-management policies.
- **Risks / sharp edges**:
  - `memAllocSet` implies initialization ordering requirements; missing allocator setup may produce `NOT_INITIALIZED`-style failures.
  - Raw pointer outputs (`ToneMappingParameters*`, likely with owned buffers) can create ownership/lifetime ambiguity.
  - `lutDim` is caller-provided; invalid dimensions need strict validation to avoid buffer/math issues.
- **Study notes**:
  - Trace implementation to confirm cache invalidation logic and when `tmAlgo` is selected.
  - Verify allocation/free ownership contract for `lutData` and `formattedLutData`.
  - Check whether `Generate...` is thread-safe per `ToneMapGenerator` instance.

## `sources/graphics/mesa/src/amd/gmlib/ToneMapGenerator/inc/ToneMapTypes.h`

- **Purpose**: Defines core data model, enums, constants, and return codes used across tone-mapping generation APIs.
- **Important symbols/configuration**:
  - Constants: `MAX_LUMINANCE` (`10000.0`), `INPUT_NORMALIZATION_FACTOR` (`4000` nits).
  - Allocator hooks: `TMGAlloc`, `TMGFree` with `void*` context.
  - `ToneMapHdrMetaData`: mastering/display metadata and light-level fields used as generation inputs.
  - Enums:
    - `ToneMapTransferFunction`: includes SDR/HDR options (`SRGB`, `BT709`, `PQ`, `HLG`, etc.).
    - `ToneMapColorPrimaries`: `BT601`, `BT709`, `BT2020`, `DCIP3`.
    - `ToneMapAlgorithm`: `AGM`, `BT2390`, `BT2390_4`.
    - `TMGReturnCode`: OK + initialization/param/GMLIB error classes.
  - `ToneMappingParameters`: LUT IO color spaces, shaper/output TF, dimension, raw/formatted LUT pointers, normalization factor.
- **Dependencies**:
  - Only standard `<stdbool.h>` at header level; otherwise self-contained type contract for the module.
- **Integration role**:
  - Acts as the shared ABI-style contract between callers and generator internals.
  - Encodes algorithm and transfer/primaries choices used by higher-level display/video paths.
- **Risks / sharp edges**:
  - Mixed integer widths (`unsigned short` / `unsigned int`) for metadata can overflow or lose precision if units/scales are mishandled.
  - Pointer fields in `ToneMappingParameters` have no explicit ownership semantics in this header.
  - Enum extensibility risk: downstream `switch` statements may break if new transfer functions/algorithms are added without default handling.
- **Study notes**:
  - Confirm expected units/ranges for chromaticity and luminance fields in `ToneMapHdrMetaData`.
  - Find producer/consumer of `formattedLutData` to understand format and packing requirements.
  - Validate how `inputNormalizationFactor` interacts with `INPUT_NORMALIZATION_FACTOR` constant and HDR modes.

