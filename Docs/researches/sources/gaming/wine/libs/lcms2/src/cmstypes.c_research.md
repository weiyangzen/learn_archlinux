# Research: sources/gaming/wine/libs/lcms2/src/cmstypes.c

Source group: `group-020157-9b2901822a14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/lcms2/src/cmstypes.c`

### Purpose
Central ICC tag/type serialization engine for lcms2. It implements read/write/dup/free handlers for most ICC tag types, dispatches by signature, and supports plugin-based extension for both tag types and MPE (multi-process elements).

### Important symbols/configuration
- Handler infra:
  - `_cmsTagTypeLinkedList`, `GetHandler()`, `RegisterTypesPlugin()`
  - `TYPE_HANDLER`, `TYPE_MPE_HANDLER` macros enforce naming convention (`Type_*_Read/Write/Dup/Free`)
- Core registries:
  - `SupportedTagTypes[]` maps type signatures -> handlers
  - `SupportedTags[]` maps tag signatures -> allowed type set + version-sensitive selector (`Decide*Type`)
- Plugin chunk state:
  - `_cmsTagTypePluginChunk`, `_cmsMPETypePluginChunk`, `_cmsTagPluginChunk`
  - `_cmsRegisterTagTypePlugin`, `_cmsRegisterMultiProcessElementPlugin`, `_cmsRegisterTagPlugin`
- Complex serializers:
  - LUT families (`Type_LUT8/16_*`, `Type_LUTA2B_*`, `Type_LUTB2A_*`, `Type_MPE_*`)
  - Unicode/text families (`Type_Text_*`, `Type_Text_Description_*`, `Type_MLU_*`)
  - Dictionary (`Type_Dictionary_*`), VCGT (`Type_vcgt_*`), MHC2 (`Type_MHC2_*`)
- Robustness helpers:
  - `ReadPositionTable()/WritePositionTable()`
  - UTF16<->wchar conversion (`_cmsReadWCharArray`, `_cmsWriteWCharArray`, surrogate handling)

### Dependencies
Heavy use of `lcms2_internal.h` internals:
- IO abstraction (`cmsIOHANDLER`, `_cmsRead*`, `_cmsWrite*`, seek/tell/read/write)
- memory/context allocators (`_cmsMalloc`, `_cmsCalloc`, `_cmsFree`, context chunks)
- color pipeline and stage APIs (`cmsPipeline*`, `cmsStage*`, tone curves, CLUTs)
- MLU/named-color/dictionary/profile sequence containers

### Integration role
This file is the low-level backbone used whenever profiles are parsed, serialized, duplicated, or tag plugins are registered. Most profile APIs eventually route through these dispatch tables and handlers.

### Risks
- Very high parser complexity and large malformed-input attack surface; correctness relies on many local bounds checks.
- Platform-dependent `wchar_t` width paths are subtle and easy to regress.
- Multiple legacy compatibility branches (broken signatures, odd alignment behavior) increase maintenance risk.
- Some early-return paths in individual readers can leak small allocations if read fails before cleanup in that function.

### Study notes
- Best way to understand flow: follow `_cmsGetTagDescriptor()` -> tag allowed types -> `_cmsGetTagTypeHandler()` -> `Type_*` handler.
- LUT/MPE sections are the most important for transform fidelity and profile interoperability.
- Plugin chunk duplication (`DupTagTypeList`, `DupTagList`) is key for context isolation/thread-safe custom extensions.

---

## `sources/gaming/wine/libs/lcms2/src/cmsvirt.c`

### Purpose
Builds virtual/built-in ICC profiles and converts runtime transforms into device-link profiles.

### Important symbols/configuration
- Built-in profile constructors:
  - RGB/Gray: `cmsCreateRGBProfileTHR`, `cmsCreateGrayProfileTHR`
  - Device links: `cmsCreateLinearizationDeviceLinkTHR`, `cmsCreateInkLimitingDeviceLinkTHR`
  - Identity/utility: `cmsCreateLab2ProfileTHR`, `cmsCreateLab4ProfileTHR`, `cmsCreateXYZProfileTHR`, `cmsCreateNULLProfileTHR`
  - sRGB: `cmsCreate_sRGBProfileTHR` with `Build_sRGBGamma()`
  - Experimental: `cmsCreate_OkLabProfile` (comment notes it cannot be saved as ICC)
- Metadata helpers:
  - `SetTextTags()`, `SetSeqDescTag()`
- Transform-to-profile path:
  - `cmsTransform2DeviceLink()`
  - Pipeline compatibility checks via `AllowedLUTTypes[]`, `FindCombination()`, `CheckOne()`
  - Fallback to optimizer/forced CLUT when direct serialization shape is unsupported
- Color-space/class inference:
  - `FixColorSpaces()` with `cmsFLAGS_GUESSDEVICECLASS`

### Dependencies
- Internal transform object `_cmsTRANSFORM`
- Pipeline/stage constructors and optimizers (`_cmsOptimizePipeline`, identity curves/CLUT builders)
- Tag writing APIs, profile header setters, named-color APIs

### Integration role
This is the high-level profile synthesis layer used by client-facing APIs to generate standard profiles on demand and to export transform graphs as portable device-links.

### Risks
- `cmsTransform2DeviceLink()` depends on pipeline stage-pattern constraints; unusual transforms may require forced CLUT reduction, potentially losing structure/precision.
- Named-color devicelink path mutates transform buffer format (`cmsChangeBuffersFormat`) during export.
- Oklab profile is explicitly experimental/non-serializable as ICC; easy misuse if caller expects file output.
- Ink limiting is CMYK-only and clamps limit range; callers may assume wider applicability.

### Study notes
- For export behavior, focus on `AllowedLUTTypes[]` and the optimization fallback sequence in `cmsTransform2DeviceLink()`.
- Virtual profile constructors intentionally write minimal tag sets required by ICC class/type semantics.

---

## `sources/gaming/wine/libs/lcms2/src/cmswtpnt.c`

### Purpose
White-point and chromatic adaptation math utilities: D50 constants, temperature↔white-point conversion, Bradford-based adaptation matrices, and RGB-primary-to-XYZ transfer matrix construction.

### Important symbols/configuration
- Constants/APIs:
  - `cmsD50_XYZ()`, `cmsD50_xyY()`
- CCT conversion:
  - `cmsWhitePointFromTemp()` (valid for ~4000K–25000K)
  - `cmsTempFromWhitePoint()` using Robertson method and `isotempdata[]`
- Adaptation:
  - `ComputeChromaticAdaptation()`
  - `_cmsAdaptationMatrix()` (defaults to Bradford matrix)
  - `cmsAdaptToIlluminant()`
- RGB matrix building:
  - `_cmsBuildRGB2XYZtransferMatrix()` + `_cmsAdaptMatrixToD50()`

### Dependencies
- Internal vector/matrix algebra (`_cmsMAT3*`, `_cmsVEC3*`)
- XYZ/xyY conversion routines
- math functions (`fabs`, `sqrt`)

### Integration role
Foundational numeric layer for profile construction and color conversion prep; used by virtual profile creation and other code needing chromatic adaptation or RGB colorant matrix derivation.

### Risks
- Temperature conversion is empirical and range-limited; out-of-range values hard-fail.
- Robertson lookup can fail for white points outside covered iso-temperature region.
- Matrix inversion and near-zero cone responses can fail; callers must handle `FALSE`.
- Numeric tolerance choices affect stability and identity/adaptation edge cases.

### Study notes
- `_cmsAdaptationMatrix()` is the key entrypoint most callers rely on.
- `_cmsBuildRGB2XYZtransferMatrix()` includes adaptation to D50, aligning generated RGB matrices with ICC PCS expectations.

