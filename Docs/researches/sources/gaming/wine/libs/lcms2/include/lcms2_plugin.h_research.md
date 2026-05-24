# Research: sources/gaming/wine/libs/lcms2/include/lcms2_plugin.h

Source group: `group-020153-f635ef5097d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/lcms2/include/lcms2.h`

- **Purpose:** Primary public C API for LittleCMS 2.18 (`LCMS_VERSION 2180`), defining portable types, ICC constants/signatures, profile/tag data structures, and the full runtime API for profiles, transforms, pipelines, tone curves, and color conversions.
- **Important symbols/configuration:**
- Compile-time toggles: `CMS_USE_BIG_ENDIAN`, `CMS_DONT_USE_INT64`, `CMS_NO_HALF_SUPPORT`, `CMS_NO_PTHREADS`, `CMS_NO_VISIBILITY`, `CMS_USE_CPP_API`, etc.
- ABI/export macros: `CMSEXPORT`, `CMSAPI`, plus Windows/non-Windows calling-convention branching.
- Core opaque handles: `cmsContext`, `cmsHPROFILE`, `cmsHTRANSFORM`, `cmsPipeline`, `cmsStage`, `cmsToneCurve`.
- ICC model enums/constants: `cmsTagTypeSignature`, `cmsTagSignature`, `cmsColorSpaceSignature`, `cmsProfileClassSignature`, technology/platform IDs.
- Pixel format bitfield system: `COLORSPACE_SH`, `CHANNELS_SH`, `BYTES_SH`, extraction macros `T_*`, many `TYPE_*` format constants.
- Transform/intents/flags: `INTENT_*`, `cmsFLAGS_*`, proofing and optimization controls.
- **Dependencies:** Standard C headers (`stdio.h`, `limits.h`, `time.h`, `stddef.h`) plus heavy reliance on compile-time platform macros (`_WIN32`, `WORDS_BIGENDIAN`, etc.).
- **Integration role:** This header is the boundary contract for any caller (Wine or linked components) doing ICC profile IO, color transforms, gamut/black-point analysis, device-link creation, and localized/profile metadata handling.
- **Risks/footguns:**
- Mis-specified pixel format bitfields (`TYPE_*` / `T_*`) can silently corrupt channel order/alpha/endianness.
- Context mixing (`THR` APIs vs global context) can create thread-safety and plugin-state issues.
- Caller-owned lifetimes are pervasive (`cmsFreeToneCurve`, `cmsDeleteTransform`, `cmsCloseProfile`); leaks/double-free risks are high.
- Some APIs are marked deprecated or legacy-compatible (`cmsDoTransformStride`, `cmsChannelsOf`), so new code should avoid them.
- Build-toggle differences can change ABI/behavior (64-bit types, visibility, threading, half-float support).
- **Study notes:**
- Learn the API in layers: types/signatures → profile/tag IO → transform creation/use → pipeline/stage internals.
- Track object ownership per function family before using advanced APIs (pipelines/stages, MLU, named colors, IT8/CGATS).
- Validate formatter/intents/flags combinations early in integration tests, especially around alpha handling and planar/packed layouts.

## FILE: `sources/gaming/wine/libs/lcms2/include/lcms2_plugin.h`

- **Purpose:** Internal/advanced plugin extension API for LittleCMS; exposes `_cms*` low-level functions, plugin descriptors, callback contracts, and internal structs for extending memory, interpolation, tag handling, transforms, optimization, mutexes, and parallelization.
- **Important symbols/configuration:**
- Includes public API (`#include "lcms2.h"`) and adds plugin-only foundations.
- Plugin base/signatures: `cmsPluginBase`, `cmsPluginMagicNumber`, `cmsPlugin*Sig`.
- Plugin extension structs: `cmsPluginMemHandler`, `cmsPluginInterpolation`, `cmsPluginParametricCurves`, `cmsPluginFormatters`, `cmsPluginTagType`, `cmsPluginTag`, `cmsPluginRenderingIntent`, `cmsPluginOptimization`, `cmsPluginTransform`, `cmsPluginMutex`, `cmsPluginParalellization`.
- Internal helpers: `_cmsMalloc/_cmsFree`, endian/read/write helpers, `_cmsStageAllocPlaceholder`, `_cmsPipelineSetOptimizationParameters`, transform userdata/formatter accessors.
- Internal math and ICC primitives: `cmsVEC3`, `cmsMAT3`, `_cms_io_handler`, `_cmsTagBase`, stage payload structs (`_cmsStageToneCurvesData`, `_cmsStageMatrixData`, `_cmsStageCLutData`).
- **Dependencies:** C runtime headers (`stdlib.h`, `math.h`, `stdarg.h`, `memory.h`, `string.h`), plus full dependency on public `lcms2.h` types and ABI.
- **Integration role:** Used by plugin authors to hook custom behavior into lcms core dispatch paths; not intended for normal application use.
- **Risks/footguns:**
- `_cms*` interfaces are closer to internals; stronger version-coupling and higher breakage risk than public APIs.
- Incorrect callback contracts (formatters/interpolators/transform factories) can cause memory corruption or wrong color results.
- Context-aware allocation/free must be symmetric; mixing allocators across contexts/plugins is unsafe.
- Parallelization and mutex plugins can introduce race/deadlock bugs if lock semantics or worker scheduling are wrong.
- **Study notes:**
- Treat plugin development as ABI-sensitive systems work: verify struct layout assumptions and function pointer signatures exactly.
- Start from one plugin type at a time (e.g., formatter or interpolation) before combining with transform/optimization plugins.
- Use explicit version checks (`ExpectedVersion`) and conservative fallback paths when plugin registration fails.

