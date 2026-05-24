# Research: sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/licence.txt

Source group: `group-017878-76139808296c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/README.md`

**Purpose**
- Vendor integration guide for NVIDIA Image Scaling SDK v1.0.3, covering two compute-shader paths:
  - `NVScaler` (upscaling + sharpening)
  - `NVSharpen` (sharpen-only)

**Important symbols / configuration**
- Core compile-time defines:
  - `NIS_SCALER`, `NIS_HDR_MODE`, `NIS_BLOCK_WIDTH`, `NIS_BLOCK_HEIGHT`, `NIS_THREAD_GROUP_SIZE`
  - Optional toggles: `NIS_USE_HALF_PRECISION`, `NIS_VIEWPORT_SUPPORT`, `NIS_NV12_SUPPORT`, `NIS_CLAMP_OUTPUT`, `NIS_DXC`, `NIS_HLSL`/`NIS_GLSL`
- Runtime config/update APIs:
  - `NVScalerUpdateConfig(...)`
  - `NVSharpenUpdateConfig(...)`
- Optimization helpers:
  - `NISOptimizer` + `NISGPUArchitecture` enum for block/group sizing
- HDR mode enum:
  - `NISHDRMode::{None, Linear, PQ}`
- Coefficient assets in `NIS_Config.h`:
  - `coef_scaler`, `coef_USM`, fp16 variants

**Dependencies**
- Shader-side: `NIS_Scaler.h`, `NIS_Main.hlsl` / `NIS_Main.glsl`
- Host-side config: `NIS_Config.h`
- API/resource assumptions: SRV/UAV/CBV and linear-clamp sampler semantics (DX terms used explicitly)
- Sample build deps: VS2019, Windows 10 SDK, CMake 3.16, optional Vulkan SDK, optional NVIDIA Streamline SDK

**Integration role in repo**
- Serves as authoritative vendor reference for how the bundled NIS shaders in `gamescope/src/shaders/NVIDIAImageScaling` should be compiled, parameterized, and dispatched.
- Clarifies pipeline placement (post-tonemap), color-space/range expectations, and resource-state requirements that integrators must satisfy externally.

**Risks / caveats**
- Mis-ordered post-processing can produce over/under-sharpening (README explicitly warns).
- Wrong color-space/range (`LDR [0,1]`, HDR linear/PQ expectations) can produce invalid output.
- Compile-time define mismatch risk:
  - NVSharpen snippet uses `NIS_DIRSCALER` while earlier docs center on `NIS_SCALER`; this may be a doc inconsistency to verify against actual shader source.
- Resource-state/sampler misconfiguration can cause correctness/perf issues.
- Duplication risk: using `NVSharpen` when `NVScaler` is already selected for upscaling is discouraged.

**Study notes**
- Treat this file as integration contract, not implementation logic.
- Highest-value follow-up is cross-checking these defines/APIs against actual shader entry points and host wrapper code in the repo.
- If documenting internals, focus next on `NIS_Config.h` and `NIS_Main.*` to map this README’s API claims to concrete constants/bindings.

---

## `sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/licence.txt`

**Purpose**
- Provides MIT license terms for the NVIDIA Image Scaling code/assets bundled in this directory.

**Important symbols / configuration**
- No technical symbols; legal text only.

**Dependencies**
- None at runtime/build; this is compliance metadata.

**Integration role in repo**
- Establishes redistribution and modification permissions/obligations for this third-party component.
- Requires copyright + license notice retention.

**Risks / caveats**
- Compliance risk if notice is removed from redistributed copies/substantial portions.
- Standard MIT “as-is” disclaimer shifts warranty/liability away from authors.

**Study notes**
- Keep this license associated with any copied/modified NIS files.
- If generating third-party notices for packaging, include this entry verbatim.

