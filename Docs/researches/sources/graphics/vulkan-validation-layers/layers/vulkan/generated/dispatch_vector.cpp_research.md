# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_vector.cpp

Source group: `group-022071-6761f6cac8c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_vector.cpp`

**Purpose**
- Auto-generated initializer for `DispatchDevice::InitObjectDispatchVectors()`.
- Builds per-intercept dispatch lists (`intercept_vectors`) so only validation objects that actually override a given hook (e.g., `PreCallValidate*`, `PreCallRecord*`, `PostCallRecord*`) are called.
- Explicitly targets performance by avoiding default virtual calls; header comment notes ~5% gain in multithreaded workloads.

**Important Symbols / Configuration**
- Macros:
  - `BUILD_DISPATCH_VECTOR(name)`: standard ordering.
  - `BUILD_DESTROY_DISPATCH_VECTOR(name)`: same, but marks destroy/free semantics.
- Core builder lambda: `init_object_dispatch_vector(...)`
  - Inputs include `InterceptId`, multiple `std::type_info` references, and `is_destroy`.
  - Filters by comparing `typeid(module::Class::Hook)` against base hook type (`vvl::BaseDevice::name`).
- Special ordering rule:
  - `LayerObjectTypeStateTracker` is deferred to the end for destroy/free operations (`is_destroy=true`) so other validators can still read state before teardown.
- Platform/feature gates:
  - Many `#ifdef` blocks (`VK_USE_PLATFORM_WIN32_KHR`, `VK_USE_PLATFORM_ANDROID_KHR`, `VK_ENABLE_BETA_EXTENSIONS`, etc.) control which intercepts are registered per build target.
- `intercept_vectors.resize(InterceptIdCount)` establishes slot count aligned with generated intercept enum.

**Dependencies**
- Depends on generated and layer-class headers:
  - `generated/dispatch_vector.h`, `chassis/dispatch_object.h`, and validation modules (`thread_safety_validation`, `stateless_validation`, `object_lifetime_validation`, `state_tracker`, `core_validation`, `best_practices`, `gpuav`, `sync_validation`, `gpu_dump`, `generated/legacy.h`).
- Relies on `object_dispatch` containing instantiated validation objects with `container_type` tags.

**Integration Role**
- Sits in the chassis dispatch path for device-level Vulkan calls.
- Connects generated intercept IDs to active validation modules at runtime.
- Acts as a central registration map across core Vulkan + KHR/EXT/vendor extensions.

**Risks**
- Generated-file coupling: edits must be made in generator (`dispatch_vector_generator.py`), not here.
- Drift risk if new `LayerObjectType*` is introduced without generator update; `assert(0)` indicates hard failure path in debug.
- Correctness depends on `typeid`-based override detection and consistent function signatures across modules.
- Very large generated surface; regressions are likely to come from codegen/spec sync rather than manual logic.

**Study Notes**
- For behavior changes, inspect generator and the sources for:
  - `InterceptId` enum generation,
  - `object_dispatch` population order/lifecycle,
  - `container_type` definitions.
- Key thing to verify in future updates: destroy/free ordering guarantees and conditional compilation coverage for new extensions/platforms.

