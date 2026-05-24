# Research: sources/gaming/wine/libs/lcms2/src/cmsnamed.c

Source group: `group-020155-27e7079e449c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/lcms2/src/cmsio0.c`
- **Purpose**: Core ICC profile I/O and profile object lifecycle. Implements stream backends (null, memory, file, `FILE*`), header/tag directory parsing/serialization, tag CRUD/linking, and open/save/close entrypoints.
- **Important symbols/configuration**:
  - I/O backends: `cmsOpenIOhandlerFromNULL`, `cmsOpenIOhandlerFromMem`, `cmsOpenIOhandlerFromFile`, `cmsOpenIOhandlerFromStream`.
  - Profile lifecycle: `cmsCreateProfilePlaceholder`, `cmsOpenProfileFrom*`, `cmsSaveProfileTo*`, `cmsCloseProfile`.
  - Tag table ops: `_cmsSearchTag`, `_cmsNewTag`, `_cmsDeleteTagByPos`, `cmsReadTag`, `cmsWriteTag`, `cmsReadRawTag`, `cmsWriteRawTag`, `cmsLinkTag`.
  - Header validation/writing: `_cmsReadHeader`, `_cmsWriteHeader`, `_validatedVersion`, `validDeviceClass`.
  - Two-pass serialization via NULL handler (`UsedSpace` precompute pass).
- **Dependencies**: Internal memory/error/mutex/time/endian helpers (`_cmsMalloc*`, `_cmsFree`, `cmsSignalError`, `_cmsLockMutex`, `_cmsAdjustEndianess*`), tag descriptor/type-handler registry, pipeline/tag type serializers.
- **Integration role**: This is the central bridge between external profile bytes and in-memory `_cmsICCPROFILE`; higher-level transform building depends on correctly populated header/tag metadata and lazy tag decode.
- **Risks**:
  - Potential subtle size/overflow edges in offset+size arithmetic and clipping behavior.
  - Mixed raw/cooked tag usage can create surprising behavior (explicitly warned in code).
  - Thread safety relies on per-profile mutex discipline; external misuse of returned pointers can bypass safety.
  - Write-mode close auto-saves to physical file path; failure handling can be surprising for callers.
- **Study notes**:
  - Track `TagPtrs` ownership transitions carefully (raw vs typed free paths).
  - Follow two-pass save flow (`cmsSaveProfileToIOhandler`) before changing serialization.
  - Review link handling (`TagLinked`) plus compatibility checks for shared blocks.

## `sources/gaming/wine/libs/lcms2/src/cmsio1.c`
- **Purpose**: Builds usable processing LUT pipelines from ICC tags, including intent selection, float/16-bit tag precedence, Lab/XYZ normalization, and matrix-shaper fallback synthesis.
- **Important symbols/configuration**:
  - Intent tag maps: `Device2PCS16/Float`, `PCS2Device16/Float`.
  - LUT readers: `_cmsReadInputLUT`, `_cmsReadOutputLUT`, `_cmsReadDevicelinkLUT`.
  - Float normalization wrappers: `_cmsReadFloatInputTag`, `_cmsReadFloatOutputTag`, `_cmsReadFloatDevicelinkTag`.
  - Fallback constructors: `BuildGrayInputMatrixPipeline`, `BuildRGBInputMatrixShaper`, `BuildGrayOutputPipeline`, `BuildRGBOutputMatrixShaper`.
  - Interpolation tweak: `ChangeInterpolationToTrilinear` for Lab-indexed CLUT behavior.
  - Metadata helpers: `_cmsReadMediaWhitePoint`, `_cmsReadCHAD`, `_cmsReadProfileSequence`, `_cmsWriteProfileSequence`, profile info getters.
- **Dependencies**: `cmsReadTag`/tag true-type from `cmsio0`, pipeline/stage constructors from `cmslut`, matrix ops from `cmsmtrx`, MLU and sequence structures from `cmsnamed`.
- **Integration role**: Converts raw ICC tag availability/versions into executable pipelines consumed by transform creation; this is where compatibility and fallback policy is enforced.
- **Risks**:
  - Behavior differences between v2/v4 Lab encoding conversions can introduce precision/compatibility regressions.
  - Fallback-to-perceptual intent when specific tags missing may mask profile incompleteness.
  - Trilinear override for Lab CLUT is heuristic and may trade smoothness vs accuracy.
- **Study notes**:
  - Keep a matrix of intent/class/tag precedence when debugging transform mismatches.
  - Validate float normalization stage insertion order (begin vs end) for Lab/XYZ spaces.

## `sources/gaming/wine/libs/lcms2/src/cmslut.c`
- **Purpose**: Defines LUT/pipeline/stage infrastructure and core evaluators (curves, matrix, CLUT, Lab/XYZ conversion, normalization), including duplication, composition, sampling, and reverse evaluation.
- **Important symbols/configuration**:
  - Stage allocation core: `_cmsStageAllocPlaceholder`, `cmsStageAllocIdentity`, `cmsStageAllocToneCurves`, `cmsStageAllocMatrix`, `cmsStageAllocCLut16bit/Float`.
  - Pipeline core: `cmsPipelineAlloc`, `cmsPipelineInsertStage`, `cmsPipelineDup`, `cmsPipelineEval16/Float`, `cmsPipelineCat`.
  - Sampling/slicing: `cmsStageSampleCLut16bit`, `cmsStageSampleCLutFloat`, `cmsSliceSpace16/Float`.
  - Color-space conversion stages: `_cmsStageAllocLab2XYZ`, `_cmsStageAllocXYZ2Lab`, `_cmsStageAllocLabV2ToV4`, `_cmsStageNormalizeTo/FromLabFloat`, `_cmsStageNormalizeTo/FromXyzFloat`.
  - Reverse solve: `cmsPipelineEvalReverseFloat` (Newton/Jacobian-based, 3-output only).
- **Dependencies**: Tone-curve APIs, interpolation parameter engine (`_cmsComputeInterpParamsEx`), matrix solver (`_cmsMAT3solve`), base numeric helpers.
- **Integration role**: Foundational execution graph abstraction used by tag readers, optimizer, and transforms.
- **Risks**:
  - Reverse evaluation may fail/non-converge; relies on local Jacobian stability and good initial guess.
  - CLUT size math is guarded but still a high-risk area for overflow/perf in large dimensions.
  - Precision changes across float/16-bit evaluation paths can diverge subtly.
- **Study notes**:
  - `BlessLUT` channel-chain consistency checks are critical invariants.
  - Track `Implements` vs `Type`; optimizers use `Implements` for semantic simplification.

## `sources/gaming/wine/libs/lcms2/src/cmsmtrx.c`
- **Purpose**: Minimal 3D vector and 3x3 matrix math utilities used across color transforms.
- **Important symbols/configuration**:
  - Vector ops: `_cmsVEC3init`, `_cmsVEC3minus`, `_cmsVEC3cross`, `_cmsVEC3dot`, `_cmsVEC3length`, `_cmsVEC3distance`.
  - Matrix ops: `_cmsMAT3identity`, `_cmsMAT3isIdentity`, `_cmsMAT3per`, `_cmsMAT3inverse`, `_cmsMAT3solve`, `_cmsMAT3eval`.
  - Numerical guard: determinant tolerance via `MATRIX_DET_TOLERANCE`.
- **Dependencies**: Standard math (`sqrt`, `fabs`) and internal constants/types.
- **Integration role**: Shared numeric backend for matrix-shaper paths, adaptation transforms, optimizer matrix fusion, and reverse LUT solver.
- **Risks**:
  - Near-singular inversion sensitivity around determinant tolerance can cause instability/branch changes.
  - No higher-dimensional/general solver fallback; strictly 3x3 domain.
- **Study notes**:
  - `_cmsMAT3solve` currently inverts then multiplies; direct solve could improve robustness/perf in hot paths.

## `sources/gaming/wine/libs/lcms2/src/cmsnamed.c`
- **Purpose**: Implements localized text (`cmsMLU`), named color lists, profile sequence data structures, and lightweight dictionary linked-list utilities.
- **Important symbols/configuration**:
  - MLU lifecycle: `cmsMLUalloc`, `cmsMLUsetASCII/UTF8/Wide`, `cmsMLUgetASCII/UTF8/Wide`, `cmsMLUdup`, `cmsMLUfree`.
  - UTF conversion internals: `decodeUTF8`, `encodeUTF8`.
  - Named colors: `cmsAllocNamedColorList`, `cmsAppendNamedColor`, `cmsNamedColorInfo`, `cmsNamedColorIndex`, `_cmsStageAllocNamedColor`.
  - Sequence metadata: `cmsAllocProfileSequenceDescription`, `cmsDupProfileSequenceDescription`, `cmsFreeProfileSequenceDescription`.
  - Dict API: `cmsDictAlloc`, `cmsDictAddEntry`, `cmsDictDup`, `cmsDictGetEntryList`.
- **Dependencies**: Memory helpers, tone/pipeline stage framework (`_cmsStageAllocPlaceholder`), string helpers (`cmsstrcasecmp`), MLU used by profile info functions in `cmsio1`.
- **Integration role**: Supplies metadata and named-color lookup primitives consumed by profile reading/writing and named-color transform pipelines.
- **Risks**:
  - UTF conversion logic is custom and may have edge-case Unicode behavior.
  - Some APIs use `strcpy` for compatibility with legacy apps; caller buffer sizing remains risky.
  - Named color list growth has hard cap behavior that can null out list on overflow condition path.
- **Study notes**:
  - Validate language/country fallback semantics in `_cmsMLUgetWide` when localization-sensitive behavior matters.
  - Named color stage treats input as index quantized from `[0,1]`; caller formatting precision matters.

## `sources/gaming/wine/libs/lcms2/src/cmsopt.c`
- **Purpose**: Pipeline optimizer framework plus built-in optimization passes (identity cleanup, matrix fusion, curve joining, matrix-shaper fast path, CLUT resampling/prelinearization), with plugin extensibility.
- **Important symbols/configuration**:
  - Structural pre-pass: `PreOptimize`, `_Remove1Op`, `_Remove2Op`, `_MultiplyMatrix`.
  - Resampling path: `OptimizeByResampling`, `XFormSampler16`, `FixWhiteMisalignment`, `PatchLUT`.
  - Prelinearization path: `OptimizeByComputingLinearization`, `SlopeLimiting`, `PrelinEval8`, `PrelinEval16`.
  - Curve-only fast path: `OptimizeByJoiningCurves`, `FastEvaluateCurves8/16`, `FastIdentity16`.
  - Matrix-shaper fast path: `OptimizeMatrixShaper`, `MatShaperEval16`, `SetMatShaper`.
  - Plugin chain: `_cmsRegisterOptimizationPlugin`, `_cmsOptimizePipeline`, `DefaultOptimization`.
- **Dependencies**: Deeply coupled to `cmslut` stage/pipeline internals, interpolation params, matrix math (`cmsmtrx`), formatter macros/flags, endpoint helpers.
- **Integration role**: Final performance/shape rewrite layer before transforms run; decides precision/perf tradeoffs and evaluator replacement hooks.
- **Risks**:
  - Many optimizations are explicitly lossy for non-float paths; can alter fidelity.
  - White-point patching heuristics may hide profile issues or produce edge-case artifacts.
  - Fast-path evaluators rely on format assumptions (notably 8-bit packing shortcuts).
  - Plugin order affects behavior; external plugins can bypass built-in expectations.
- **Study notes**:
  - When investigating color deltas, first confirm which optimization path was selected in `_cmsOptimizePipeline`.
  - `cmsFLAGS_*` materially changes graph shape (force CLUT, pre/post linearization, no-optimize, no-cache).

