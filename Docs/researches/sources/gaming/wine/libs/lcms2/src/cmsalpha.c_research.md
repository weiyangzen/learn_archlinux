# Research: sources/gaming/wine/libs/lcms2/src/cmsalpha.c

Source group: `group-020154-52557d92326f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/lcms2/src/cmsalpha.c`

- **Purpose**: Implements extra-channel (typically alpha) copy/conversion during transforms, including format width conversion (8/16/16SE/half/float/double) and planar/chunky layout traversal.
- **Key symbols/config**: `CHANGE_ENDIAN`, `_cmsQuickSaturateByte`, `FormatterPos`, `_cmsGetFormatterAlpha`, `ComputeIncrementsForChunky`, `ComputeIncrementsForPlanar`, `ComputeComponentIncrements`, `_cmsHandleExtraChannels`; format macros like `T_BYTES`, `T_FLOAT`, `T_EXTRA`, `T_CHANNELS`, `T_PLANAR`, `T_DOSWAP`, `T_SWAPFIRST`.
- **Dependencies**: Core lcms internals (`lcms2_internal.h`), half-float helpers (`_cmsFloat2Half`, `_cmsHalf2Float`), saturation helpers (`_cmsQuickSaturateWord`), transform structures (`_cmsTRANSFORM`, `cmsStride`), and error signaling (`cmsSignalError`).
- **Integration role**: Called in transform execution path when `cmsFLAGS_COPY_ALPHA` is enabled; preserves non-color channels while core pipeline handles color channels.
- **Risks**: Silent early returns on mismatch/failure (unsupported format, bad increments) can skip alpha propagation; correctness depends heavily on format macro semantics and stride values; half support paths compile out under `CMS_NO_HALF_SUPPORT`.
- **Study notes**: The 6x6 formatter dispatch table is central; the single-extra-channel fast path is performance-critical and easier to reason about than the general multi-extra loop.

---

## `sources/gaming/wine/libs/lcms2/src/cmscnvrt.c`

- **Purpose**: Builds profile-link pipelines for rendering intents (ICC default and non-ICC black-preserving intents), including PCS bridging, BPC/absolute adaptations, and plugin-overridable intent handlers.
- **Key symbols/config**: `DefaultICCintents`, `BlackPreservingKOnlyIntents`, `BlackPreservingKPlaneIntents`, `ComputeConversion`, `AddConversion`, `_cmsLinkProfiles`, `DefaultIntents`, `cmsIntentsList`, `_cmsRegisterRenderingIntentPlugin`; intent constants (`INTENT_*`), flags (`cmsFLAGS_NONEGATIVES`).
- **Dependencies**: Pipeline/stage APIs (`cmsPipeline*`, `cmsStage*`), profile metadata/tag readers (`_cmsRead*`), color math (`cmsMAT3`, `cmsVEC3`, `cmsDeltaE`), transform API (`cmsCreateTransformTHR`, `cmsDoTransform`), gamut/TAC helpers (`cmsDetectTAC`, `_cmsBuildKToneCurve`).
- **Integration role**: Core linker from profile chain + intents into executable LUT pipeline; central to transform construction behavior across standard and specialty rendering modes.
- **Risks**: Complex branch logic around devicelinks/abstract/input-output direction can be regression-prone; several paths rely on assumptions (CMYK endpoints, last profile output class); some loops append devicelinks without explicit local frees after concat (worth auditing ownership semantics).
- **Study notes**: Start from `_cmsLinkProfiles` dispatch flow, then trace `DefaultICCintents`; black-preserving modes are effectively LUT resampling wrappers over default ICC transforms plus K constraints.

---

## `sources/gaming/wine/libs/lcms2/src/cmserr.c`

- **Purpose**: Provides utility/runtime infrastructure: version query, case-insensitive compare/file length helpers, memory allocator plugin system, suballocator, error logger plugin, mutex plugin, and parallelization plugin registration.
- **Key symbols/config**: `_cmsMemPluginChunk`, `_cmsRegisterMemHandlerPlugin`, `_cmsMalloc/_cmsCalloc/_cmsRealloc/_cmsFree`, `_cmsSubAlloc*`, `_cmsLogErrorChunk`, `cmsSignalError`, `_cmsRegisterMutexPlugin`, `_cmsRegisterParallelizationPlugin`; hard cap `MAX_MEMORY_FOR_ALLOC` (512 MiB).
- **Dependencies**: Context chunk system (`_cmsContextGetClientChunk`, context `chunks[]`), standard C alloc/stdio/varargs, mutex primitives (`_cmsInitMutexPrimitive` etc.).
- **Integration role**: Foundational cross-cutting layer used by almost every lcms subsystem for memory lifecycle, diagnostics, and optional threading behavior.
- **Risks**: Allocation cap may surprise large workloads unless custom allocator plugin is installed; `cmsSignalError` is callback-only (no control flow enforcement); plugin misconfiguration can destabilize global behavior across contexts.
- **Study notes**: Understand context chunk initialization/duplication first; many “plugins” are just function-pointer tables in per-context storage.

---

## `sources/gaming/wine/libs/lcms2/src/cmsgamma.c`

- **Purpose**: Implements tone curve creation, evaluation, inversion, smoothing, monotonicity/linearity checks, parametric curve support (built-in + plugin), and related utilities.
- **Key symbols/config**: `cmsToneCurve`, `AllocateToneCurveStruct`, `DefaultEvalParametricFn`, `cmsBuildSegmentedToneCurve`, `cmsBuildParametricToneCurve`, `cmsEvalToneCurveFloat/16`, `cmsReverseToneCurveEx`, `cmsSmoothToneCurve`, `cmsEstimateGamma`; constants `MAX_NODES_IN_CURVE`, `MINUS_INF`, `PLUS_INF`.
- **Dependencies**: Interpolation framework (`_cmsComputeInterpParams`, lerp ops), memory plugin APIs, error logging, math (`pow/log/sqrt`), plugin registry for parametric evaluators.
- **Integration role**: Supplies transfer functions used in profile TRCs, black-preserving logic, and general color transforms; bridges analytic and tabulated representations.
- **Risks**: Numerical edge cases around near-zero parameters and inverse forms; reversal of non-monotonic tables is heuristic; smoothing can fail or produce degenerate results and relies on caller checking boolean status.
- **Study notes**: Distinguish `Table16` fast path vs segmented float evaluation; parametric type sign convention (`type` vs `-type`) is key to inversion behavior.

---

## `sources/gaming/wine/libs/lcms2/src/cmsgmt.c`

- **Purpose**: Gamut/black-generation utilities: chain-to-Lab helper, K-tone curve derivation for CMYK preservation, gamut-check LUT construction, TAC estimation, Lab desaturation, and RGB linear-gamma detection.
- **Key symbols/config**: `_cmsChain2Lab`, `ComputeKToLstar`, `_cmsBuildKToneCurve`, `_cmsCreateGamutCheckPipeline`, `GamutSampler`, `cmsDetectTAC`, `cmsDesaturateLab`, `cmsDetectRGBProfileGamma`; threshold `ERR_THRESHOLD`.
- **Dependencies**: Transform creation/execution APIs, pipeline/stage sampling, delta-E computation, tone-curve utilities (`cmsJoinToneCurve`, monotonic checks), profile class/colorspace queries.
- **Integration role**: Supports higher-level rendering strategies (black preservation, proofing/gamut checks) and profile analysis/optimization decisions.
- **Risks**: Heuristic gamut decision logic assumes certain intent behavior; TAC sampling grid is finite and approximate; several routines return 0/NULL on unsupported profile classes with minimal diagnostics.
- **Study notes**: `_cmsBuildKToneCurve` is a glue point between this file and black-preserving intent code in `cmscnvrt.c`.

---

## `sources/gaming/wine/libs/lcms2/src/cmshalf.c`

- **Purpose**: Fast IEEE-like half-float <-> float32 conversion via lookup tables.
- **Key symbols/config**: `_cmsHalf2Float`, `_cmsFloat2Half`, giant precomputed tables `Mantissa`, `Offset`, `Exponent`, `Base`, `Shift`; compile guard `#ifndef CMS_NO_HALF_SUPPORT`.
- **Dependencies**: None beyond basic types/macros from lcms internals.
- **Integration role**: Backend conversion primitive used by formatter/conversion code (notably alpha and pixel format handling) when half support is enabled.
- **Risks**: Table-driven implementation is fast but hard to audit manually; behavior entirely absent when `CMS_NO_HALF_SUPPORT` is defined, so callers must compile-guard correctly.
- **Study notes**: This is performance-oriented and intentionally opaque; correctness testing should focus on boundary classes (zero, subnormal, inf/nan, max finite).

---

## `sources/gaming/wine/libs/lcms2/src/cmsintrp.c`

- **Purpose**: Core interpolation engine for LUT evaluation (1D to 15D input), with fixed/floating implementations and selectable tetrahedral vs trilinear strategies; plugin-overridable interpolator factory.
- **Key symbols/config**: `_cmsComputeInterpParamsEx`, `_cmsSetInterpolationRoutine`, `DefaultInterpolatorsFactory`, `LinLerp1D`, `BilinearInterp16/Float`, `TrilinearInterp16/Float`, `TetrahedralInterp16/Float`, `EvalNInputs` macros for 5..15D; flags `CMS_LERP_FLAGS_FLOAT`, `CMS_LERP_FLAGS_TRILINEAR`.
- **Dependencies**: Context/plugin chunk system, memory allocators, fixed-point helper macros (`_cmsToFixedDomain`, `FIXED_*`), LUT table layout via `opta[]` factors.
- **Integration role**: Hot-path evaluator used by tone curves and CLUT stages across transform execution; heavily impacts performance and numeric behavior.
- **Risks**: Highly optimized arithmetic and pointer math are error-prone; boundary handling differs between fixed and float paths (`fclamp`, 0xFFFF checks); plugin factory can override behavior globally per context.
- **Study notes**: First understand `cmsInterpParams` (`Domain`, `opta`, table layout); then compare tetrahedral vs trilinear accuracy/perf tradeoffs and when flags select each.

