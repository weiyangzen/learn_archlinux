# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker_instance_methods.h

Source group: `group-022075-978cfbf6bd3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker_device_methods.h`

**Purpose**  
Generated declaration surface for device-scope object tracking hooks in Vulkan Validation Layers. It defines the full intercept lifecycle for Vulkan device/queue/command APIs: `PreCallValidate*`, `PreCallRecord*`, and `PostCallRecord*`.

**Important symbols / configuration**  
- Core hook families:
  - `PreCallValidate*` returns `bool` to signal validation failures before dispatch.
  - `PreCallRecord*` updates tracker state before destructive/stateful calls.
  - `PostCallRecord*` updates tracker state after successful creations/queries.
- Strong dependency on validation framework types: `ErrorObject`, `RecordObject`, plus a few richer signatures (`PipelineStates`, `std::shared_ptr<chassis::...>`).
- Very wide API coverage: core + KHR/EXT/NV/AMD/ARM/HUAWEI/QCOM/etc, including modern RT, video, descriptor buffer, micromap, data graph, shader objects.
- Build gates via preprocessor macros: `VK_USE_PLATFORM_*`, `VK_ENABLE_BETA_EXTENSIONS`.
- Header is generator-owned: `// *** THIS FILE IS GENERATED - DO NOT EDIT ***`, source of truth is `object_tracker_generator.py`.

**Dependencies**  
- Vulkan C API type universe (`Vk*` handles/structs/enums/flags).
- A base class/interface providing these virtual methods (`override` usage).
- Generated/handwritten `.cpp` implementations that must match this declaration set exactly.

**Integration role**  
Acts as the contract between Vulkan call interception (chassis/layer dispatch) and object lifetime/state tracking logic for device-level objects and commands.

**Risks**  
- Generator/spec drift can silently desync declarations vs implementations.
- Core vs extension alias pairs (`Foo`, `FooKHR`, `FooEXT`) increase risk of inconsistent behavior if implementations diverge.
- Platform-guarded methods can create coverage blind spots on non-target builds.
- Extremely large virtual surface increases maintenance and review complexity.

**Study notes**  
- Read as API contract, not business logic.
- Trace one lifecycle end-to-end (`Create*` -> `Destroy*`) in corresponding object tracker implementation files.
- Validate generator inputs/rules when adding new Vulkan extensions; manual edits here are non-persistent.

---

## FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker_instance_methods.h`

**Purpose**  
Generated declaration surface for instance/physical-device scope object tracking hooks. Covers instance creation/destruction, physical-device enumeration/property queries, surface/display/debug object lifetimes, and platform-specific surface entry points.

**Important symbols / configuration**  
- Same lifecycle triplet pattern:
  - `PreCallValidate*` for argument/object validity.
  - `PreCallRecord*` and `PostCallRecord*` for tracker state transitions.
- Key tracked domains:
  - `VkInstance` / `VkPhysicalDevice` discovery.
  - `VkSurfaceKHR`, `VkDisplayKHR`, `VkDisplayModeKHR`.
  - Debug callbacks/messengers (`EXT`).
  - Platform-specific surfaces (`XLIB`, `XCB`, `WAYLAND`, `ANDROID`, `WIN32`, `METAL`, `FUCHSIA`, `QNX`, `OHOS`, etc).
- Platform gates use `#ifdef VK_USE_PLATFORM_*`.
- Also generator-owned (`object_tracker_generator.py`), not for manual edits.

**Dependencies**  
- Vulkan instance-level types and WSI extension types.
- Validation base interface (`override` methods).
- Matching generated/implemented instance tracker method definitions.

**Integration role**  
Defines the instance-side interception contract so object tracker can maintain global object maps and validate use of instance/WSI/display/debug handles across API calls.

**Risks**  
- Conditional compilation can hide missing implementations until specific platform builds.
- Many WSI/display variants increase chance of partial parity across platforms.
- Enumeration/query post-record hooks must stay aligned with handle discovery semantics to avoid stale/missing tracked objects.

**Study notes**  
- Focus on how creation/destruction and enumeration are paired.
- Compare platform-surface `PostCallRecordCreate*Surface*` methods to confirm uniform registration behavior.
- For changes, update generator rules first; regenerate and then verify implementation coverage.

