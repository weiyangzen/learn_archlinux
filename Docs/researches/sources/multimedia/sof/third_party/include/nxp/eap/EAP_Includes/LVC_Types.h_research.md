# Research: sources/multimedia/sof/third_party/include/nxp/eap/EAP_Includes/LVC_Types.h

Source group: `group-026133-feed63a643b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/third_party/include/nxp/eap/EAP_Includes/EAP16.h`

**Purpose**
- Public C API for NXP EAP/LifeVibes processing bundle using **16-bit PCM path** (`LVM_INT16` in `LVM_Process`).
- Defines feature control surface (virtualizer, EQ, bass, volume, limiter, PSA, tone gen, crossover, etc.) via compile-time flags.

**Important symbols/configuration**
- Compile-time feature gates: `ALGORITHM_CS`, `ALGORITHM_EQNB`, `ALGORITHM_DBE`/`ALGORITHM_PB`, `ALGORITHM_TE`, `ALGORITHM_LM`, `ALGORITHM_AVL`, `ALGORITHM_TG`, `ALGORITHM_PSA`, `ALGORITHM_LIMP`, `ALGORITHM_LIMR`, `ALGORITHM_XO`.
- Core limits: `MAX_INTERNAL_BLOCKSIZE`, `LVM_EQNB_MAX_BANDS_NBR`, `LVM_PSA_MAX_NUMBANDS`, `LVM_NR_MEMORY_REGIONS`.
- Lifecycle/API entry points:
  - Setup/memory: `LVM_GetMemoryTable`, `LVM_GetInstanceHandle`
  - Runtime control: `LVM_GetControlParameters`, `LVM_SetControlParameters`, `LVM_SetVolumeNoSmoothing`
  - Processing: `LVM_Process`
  - Optional feature queries: `LVM_GetAVLGain`, `LVM_GetSpectrum`, headroom APIs.
- Key structs: `LVM_ControlParams_t` (large, feature-conditional), `LVM_InstParams_t`, `LVM_HeadroomParams_t`, `LVM_MemTab_t`.
- Return status granularity includes broad `LVM_OUTOFRANGE` plus detailed out-of-range enum values (9..40).

**Dependencies**
- Hard dependency on `LVC_Types.h` for all scalar/enums/callback/memory region definitions.
- ABI depends on matching macro set between header consumer and linked binary.

**Integration role**
- Acts as the stable boundary between host application/framework and proprietary DSP implementation.
- Encodes required call order and memory ownership model (query memory -> allocate -> instantiate -> control/process).

**Risks**
- `#ifndef __LVM_H__` include guard is generic and shared with `EAP32.h`; including both in one TU will silently mask one variant.
- Heavy conditional struct layout means macro mismatches can break ABI/runtime behavior.
- Alignment and buffer contract requirements are strict (32-bit alignment, `pOutData[0/1]` semantics with crossover).
- Duplicate macro definition (`LVM_NR_MEMORY_REGIONS`) also exists in `LVC_Types.h`; divergence risk if one changes.

**Study notes**
- Memorize initialization flow and unmanaged buffer constraints; these are typical integration failure points.
- Treat `LVM_ControlParams_t` as versioned ABI surface; verify feature flags at build system level before tuning.

---

## FILE: `sources/multimedia/sof/third_party/include/nxp/eap/EAP_Includes/EAP32.h`

**Purpose**
- Same API family as `EAP16.h`, but **32-bit PCM processing interface** (`LVM_INT32` input/output in `LVM_Process`).

**Important symbols/configuration**
- Nearly identical type and control model to `EAP16.h`.
- Notable deltas vs `EAP16.h`:
  - `LVM_Process` uses `const LVM_INT32 *pInData`, `LVM_INT32 **pOutData`.
  - Adds `LVM_OUTOFRANGE_FBSP_OPERATINGMODE = 41` in status enum.
  - Uses safer preprocessor style for EQ mode condition: `#if defined (ALGORITHM_EQNB) || defined (ALGORITHM_PR_EQNB)`.

**Dependencies**
- Same dependency on `LVC_Types.h`; all enum/value compatibility assumptions apply.
- Must be paired with a binary built for the same word-length and feature macro profile.

**Integration role**
- Parallel API surface for 32-bit audio pipelines, likely selected by platform/audio format path while reusing same control-plane concepts.

**Risks**
- Same include-guard collision (`__LVM_H__`) with `EAP16.h`; accidental cross-include can select wrong interface.
- Subtle drift from `EAP16.h` (extra enum value, preprocessor differences) can cause behavior mismatches in shared wrappers.
- Documentation text still references 16-bit style byte offsets in places; easy to misread when implementing 32-bit buffers.

**Study notes**
- If building an abstraction over both headers, isolate by translation unit or wrapper headers to avoid guard/type conflicts.
- Keep a diff-based checklist of 16/32 deltas (process signature, status enum additions, any future feature fields).

---

## FILE: `sources/multimedia/sof/third_party/include/nxp/eap/EAP_Includes/LVC_Types.h`

**Purpose**
- Canonical base type system for LifeVibes APIs: integer/float aliases, common enums, memory region model, callback signature, wire-format constants.

**Important symbols/configuration**
- Fundamental constants: `LVM_MAXENUM`, integer bounds, memory region indices (`LVM_MEMREGION_*`), wire-format byte lengths.
- Architecture-sensitive typedefs for 32-bit types:
  - `__LP64__` or `TOOLCHAIN_ADK`: `LVM_INT32=int`, `LVM_UINT32=unsigned int`
  - Else: `LVM_INT32=long`, `LVM_UINT32=unsigned long`
  - Paired `LVM_PRINTF_FORMAT_SPECIFIER_*` macros.
- Core shared enums:
  - `LVM_Mode_en`, `LVM_Format_en`, `LVM_Fs_en`, `LVM_PcmFormat_en`, `LVM_ResetType_en`, `LVM_MemoryTypes_en`, etc.
- Shared structs:
  - `LVM_MemoryRegion_st`, `LVM_MemoryTable_st`, `LVM_ContextTable_st`, `LVM_BPMModuleStats_st`.
- Callback ABI: `typedef LVM_INT32 (*LVM_Callback)(...)`.

**Dependencies**
- Standalone foundational header; consumed by EAP16/EAP32 and likely other NXP modules.

**Integration role**
- Defines ABI-critical primitive sizes/enums across module boundaries; any mismatch here propagates to all higher-level APIs.

**Risks**
- Conditional `long`-based fallback can be portability-sensitive if toolchain macros are inconsistent with actual type sizes.
- `LVM_NR_MEMORY_REGIONS` duplicated in higher headers increases maintenance drift risk.
- Uses C primitive aliases (`short`, `long`) instead of `<stdint.h>` fixed-width types, making compiler/ABI assumptions more fragile.

**Study notes**
- Verify effective `LVM_INT32`/`LVM_UINT32` size in target build logs or static asserts.
- Treat this file as the single source for enum domains and callback ABI when reviewing wrapper code or serialization logic.

