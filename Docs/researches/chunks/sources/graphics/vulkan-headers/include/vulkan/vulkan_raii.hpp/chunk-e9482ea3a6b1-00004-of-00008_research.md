## Chunk `chunk-e9482ea3a6b1-00004-of-00008` (`vulkan_raii.hpp`)

### Purpose
This chunk transitions from RAII handle class declarations into inline command wrapper definitions. It provides:
- Ownership/lifetime wrappers for Vulkan handles (destroy-on-scope-exit).
- Typed C++ wrappers around Vulkan C functions for core 1.0/1.1/1.2 + extensions.
- Error/result normalization (`resultCheck`, `ResultValueType`, `createResultValueType`).

### Important symbols and configuration
- RAII handle classes in this span:
  - `SamplerYcbcrConversion`, `Semaphore`, `ShaderEXT`, `ShaderInstrumentationARM`, `ShaderModule`, `SurfaceKHR`, `SwapchainKHR`, `TensorARM`, `TensorViewARM`, `ValidationCacheEXT`, `VideoSessionKHR`, `VideoSessionParametersKHR`.
  - Collection helpers: `ShaderEXTs`, `SwapchainKHRs`.
- Common RAII pattern per class:
  - Deleted copy, movable.
  - `clear()` destroys underlying Vulkan handle via dispatcher.
  - `release()` relinquishes ownership without destroy.
  - `getDispatcher()` asserts header version compatibility.
- Traits/operators:
  - `isVulkanRAIIHandleType<T>` specializations.
  - Generic comparisons (`==`, `!=`, `<=>`/`<`) and `nullptr` comparisons for RAII handles.
- Macro/config gates:
  - `VULKAN_HPP_NO_EXCEPTIONS` alters constructor/validation behavior.
  - Platform macros (`VK_USE_PLATFORM_*`) gate `SurfaceKHR` constructors.
  - Feature/version assertions in wrappers (e.g., `VK_VERSION_1_1`, `VK_KHR_*`).
- Notable special field:
  - `ShaderEXT` stores `m_constructorSuccessCode` (can preserve non-`eSuccess` success-like outcomes).

### Dependencies
- Dispatch infrastructure: `detail::DeviceDispatcher`, `detail::InstanceDispatcher`.
- Utility/template layer: `Optional`, `ArrayProxy`, `StructureChain`, `ResultValueType`, `ResultValue`, `detail::resultCheck`.
- Vulkan-Hpp macro framework: `VULKAN_HPP_ASSERT`, `VULKAN_HPP_NODISCARD`, `VULKAN_HPP_NOEXCEPT...`.

### Integration role
- This is a central glue layer between Vulkan C handles/functions and ergonomic C++ RAII usage.
- Device/instance/physical-device wrappers expose almost 1:1 Vulkan commands while preserving typed return values and ownership.
- The chunk includes early foundational commands (`createInstance`, device creation, memory/buffer/image ops, command buffer recording calls) plus many query/enumeration helpers and 1.1/1.2 promoted APIs.

### Risks and pitfalls
- `release()` transfers raw handle responsibility; forgetting manual destroy causes leaks.
- `clear()` nulls dispatcher and owner handle; subsequent use of moved/released objects is invalid.
- Stored allocator is a raw pointer; caller must ensure allocator object lifetime validity.
- Function-pointer availability is guarded via `VULKAN_HPP_ASSERT`; behavior depends on assert configuration.
- `SurfaceKHR` constructor availability depends on compile-time platform macros; portability needs conditional paths.
- Enumeration helpers loop on `eIncomplete`; callers should still expect dynamic runtime variability between two-call sequences.
- In no-exception mode, some argument validation becomes assert-only (e.g., size checks), reducing runtime safety in release builds.

### Study notes
- Read these wrappers as generated templates with a strict pattern: assert capability -> call C API -> `resultCheck` -> wrap return.
- For understanding behavior, focus on:
  - ownership transitions (`clear`/`release`/move),
  - accepted non-fatal results (`eNotReady`, `eTimeout`, `ePipelineCompileRequiredEXT`),
  - extension/version requirements embedded in assert strings.
- The command section beginning here is a key reference for how Vulkan-Hpp RAII maps each Vulkan command signature and return contract.
