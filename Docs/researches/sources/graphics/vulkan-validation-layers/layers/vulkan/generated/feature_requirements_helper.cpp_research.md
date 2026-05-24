# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.cpp/chunk-61d3a5a35268-00001-of-00002_research.md` |
| 2 | 262144-469297 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.cpp/chunk-61d3a5a35268-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-61d3a5a35268-00001-of-00002`

## `feature_requirements_helper.cpp` (chunk `00001/00002`)

**Purpose**
- Generated dispatch/helper layer that maps each `vkt::Feature` enum value to the correct Vulkan feature struct member (`VkBool32`) in a `pNext` chain.
- Core entry point in this chunk: `vkt::FeatureAndName AddFeature(APIVersion api_version, vkt::Feature feature, void** inout_pnext_chain)`.

**Important symbols and configuration**
- `AddFeature(...)` returns `{pointer_to_feature_flag, "StructName::fieldName"}` for downstream enable/check/report logic.
- Repeated pattern per `case Feature::...`:
  1. Find matching struct in chain via `vku::FindStructInPNextChain<T>()`.
  2. If absent, allocate `new T`, initialize with `vku::InitStructHelper()`, append via `vvl::PnextChainAdd(...)` (or set as head).
  3. Return pointer to the specific feature bit.
- API-version folding logic appears throughout:
  - Uses core aggregate structs (`VkPhysicalDeviceVulkan11Features/12/13/14Features`) when `api_version` is high enough.
  - Falls back to extension-era structs otherwise.
- Compile-time gates in this chunk:
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`
  - `#ifdef VK_USE_PLATFORM_ANDROID_KHR`
  - `#ifdef VK_USE_PLATFORM_SCREEN_QNX`

**Dependencies**
- Internal generated headers:
  - `generated/feature_requirements_helper.h`
  - `generated/pnext_chain_extraction.h`
- Vulkan utility helpers:
  - `<vulkan/utility/vk_struct_helper.hpp>`
- Relies on Vulkan feature struct definitions and `vkt::Feature` enum consistency with generator output.

**Integration role**
- Acts as glue between abstract feature requirements (enum-driven) and concrete Vulkan `pNext` feature wiring.
- Central to validation-layer feature requirement handling, especially where checks/enables need both writable bit pointers and readable symbolic names.

**Risks / maintenance concerns**
- File is generated (`// DO NOT EDIT`): manual fixes here will be overwritten; source of truth is `feature_requirements.py`.
- Extensive `new` allocations imply ownership/lifetime must be managed by higher-level chain cleanup; leaks are possible if lifecycle is mishandled upstream.
- Heavy `const_cast` use assumes safe mutation of located structs; misuse upstream could violate const-correctness expectations.
- Macro-gated cases can create build-dependent behavior gaps.
- Large switch duplication increases generator correctness importance; enum/struct drift would break mapping silently or at compile time.

**Study notes**
- When debugging “missing/incorrect feature enable,” verify:
  1. `Feature` enum entry exists.
  2. Generator emits the correct struct/member mapping.
  3. API-version branch selects expected core vs extension struct.
  4. Build macros include the feature path.
- This chunk is partial and ends mid-switch (truncated at `Feature::pipelineOpacityMicromap`), so default/final-case behavior is not visible here.

### Chunk 2: `chunk-61d3a5a35268-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/feature_requirements_helper.cpp` (chunk `61d3a5a35268-00002-of-00002`)

- **Purpose (from this chunk):** Implements a large generated `switch (Feature::...)` resolver that maps each feature enum to:
  1. the concrete Vulkan feature struct/field in a `pNext` chain, and  
  2. a stable string name like `"VkPhysicalDeviceVulkan12Features::timelineSemaphore"`.
- **Core behavior pattern:** For each case, it calls `vku::FindStructInPNextChain<T>(*inout_pnext_chain)`, allocates `new T` + `vku::InitStructHelper()` if missing, appends via `vvl::PnextChainAdd`, then returns pointer to the target `VkBool32` member.
- **Important symbols/configuration:**
  - `Feature::...` enum cases (hundreds in this segment: present/ray tracing/shader/video/tile/tensor/etc.).
  - API-version forks (`api_version >= VK_API_VERSION_1_2/1_3/1_4`) selecting core structs (`VkPhysicalDeviceVulkan11/12/13/14Features`) vs extension structs.
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS` guards around beta-only features (notably portability subset and AMDX shader enqueue paths).
  - `default: assert(false); return {nullptr, ""};` as hard failure for unmapped enums.
- **Dependencies and coupling:**
  - Depends on Vulkan generated type universe (`VkPhysicalDevice*Features*`), feature enum definitions, and helper utilities in `vku`/`vvl` namespaces.
  - Heavily coupled to Vulkan header/version evolution and generator correctness (case list must match enum + struct fields exactly).
- **Integration role:** This is a central bridge for validation/feature-requirement logic: higher-level code can request a `Feature` and receive a writable bit location in the correct pNext struct without manually building chains.
- **Risks/maintenance concerns:**
  - Ownership/lifetime risk: repeated `new` allocations imply external cleanup expectations not visible in chunk.
  - `const_cast` use is pervasive; correctness relies on upstream const/lifetime discipline.
  - Silent divergence risk if enum entries, API promotion logic, or struct field names drift from Vulkan spec/generator inputs.
  - Beta-guarded compilation can hide mapping gaps until specific build configs are used.
- **Study notes:**
  - Treat this as generated mapping data, not hand-authored logic.
  - Best reviewed by checking generator templates + promotion rules (core vs extension fallback) rather than case-by-case manual edits.
  - Useful mental model: “feature enum -> ensure struct in chain -> return bool field pointer + debug name.”
