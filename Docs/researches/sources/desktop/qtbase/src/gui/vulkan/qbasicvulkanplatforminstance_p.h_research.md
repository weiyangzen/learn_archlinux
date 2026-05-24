# Research: sources/desktop/qtbase/src/gui/vulkan/qbasicvulkanplatforminstance_p.h

Source group: `group-014413-d34d8caa74da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/vulkan/LICENSE.txt`
- Purpose: Third-party license bundle for Vulkan registry-derived assets used in this directory.
- Important symbols/configuration: Contains MIT-style grant and Apache-2.0 full terms; requires preserving notices in redistribution.
- Dependencies: Legal dependency for Khronos-sourced files (not code/runtime dependency).
- Integration role: Referenced by attribution metadata (`qt_attribution.json`) to satisfy Qt third-party compliance.
- Risks: Packaging/distribution risk if notice text is omitted or modified.
- Study notes: Treat as authoritative license text for generated Vulkan API metadata inputs.

## `sources/desktop/qtbase/src/gui/vulkan/licenseheader.h.in`
- Purpose: Template header carrying Qt licensing/SPDX banner for generated files in this module.
- Important symbols/configuration: SPDX expression allows Qt Commercial or LGPL-3.0-only or GPL-2.0-only or GPL-3.0-only.
- Dependencies: Build/generation tooling that injects this header into generated outputs.
- Integration role: Keeps generated artifacts license-consistent with QtGui policy.
- Risks: Wrong header propagation can create licensing ambiguity.
- Study notes: This file is metadata-only; no runtime behavior.

## `sources/desktop/qtbase/src/gui/vulkan/qbasicvulkanplatforminstance.cpp`
- Purpose: Base implementation of platform Vulkan instance setup (library loading, entrypoint resolution, instance creation/adoption, debug routing).
- Important symbols/configuration: `QBasicPlatformVulkanInstance`, `loadVulkanLibrary()`, `init()`, `initInstance()`, `setupDebugOutput()`, env vars `QT_VULKAN_LIB`, `QT_VULKAN_INSTANCE_EXTENSIONS`, `QT_VULKAN_INSTANCE_LAYERS`; adds `VK_KHR_surface`, optional `VK_KHR_portability_enumeration`, `VK_EXT_debug_utils`.
- Dependencies: QtCore (`QLibrary`, env APIs, logging), Vulkan C ABI (`vkGetInstanceProcAddr` and instance functions), `QVulkanInstance` flags and filter callbacks.
- Integration role: Shared QPA-level engine that platform plugins subclass; bridges Qt’s public `QVulkanInstance` to concrete Vulkan loader/runtime behavior.
- Risks: Partial init failures can leave null function pointers; extension/layer filtering is permissive (unsupported requests silently dropped); portability bit uses raw literal `0x00000001`; debug callback assumes `VK_EXT_debug_utils`.
- Study notes: Core design is two-phase: loader+capability discovery first, then create/adopt instance with filtered requested features.

## `sources/desktop/qtbase/src/gui/vulkan/qbasicvulkanplatforminstance_p.h`
- Purpose: Private declaration for the generic platform Vulkan instance implementation.
- Important symbols/configuration: Class members for Vulkan handles/function pointers, supported/enabled layer/extension caches, debug filter storage.
- Dependencies: `QPlatformVulkanInstance` base API, `QLibrary`, Vulkan typedefs from `qvulkaninstance.h`.
- Integration role: Contract used by platform plugin implementations; centralizes shared Vulkan lifecycle state.
- Risks: Private ABI only; member initialization assumptions matter for safe cleanup.
- Study notes: Destructor ownership (`m_ownsVkInst`) and conditional debug-messenger teardown are key to lifecycle correctness.

## `sources/desktop/qtbase/src/gui/vulkan/qplatformvulkaninstance.cpp`
- Purpose: Minimal base-class implementation for QPA Vulkan instance abstraction.
- Important symbols/configuration: `QPlatformVulkanInstance` ctor/dtor; default no-op hooks `presentAboutToBeQueued`, `presentQueued`, `beginFrame`, `endFrame`, debug filter setters.
- Dependencies: Internal private d-pointer only.
- Integration role: Provides virtual surface for platform backends; concrete behavior expected from subclasses (typically `QBasicPlatformVulkanInstance` descendants).
- Risks: None significant in this file; behavior risk is in subclasses failing to override required pure virtuals.
- Study notes: This file is intentionally lightweight scaffolding.

## `sources/desktop/qtbase/src/gui/vulkan/qplatformvulkaninstance.h`
- Purpose: Internal QPA interface for platform Vulkan support.
- Important symbols/configuration: Pure virtuals for supported layers/extensions/API version, instance creation/adoption, present support, proc address resolution; optional per-frame/present hooks.
- Dependencies: `qvulkaninstance.h`; Vulkan types gated by `QT_CONFIG(vulkan)`.
- Integration role: Boundary between public `QVulkanInstance` and platform plugin implementations.
- Risks: Marked unstable QPA API; downstream plugins can break across Qt versions.
- Study notes: Includes QDoc-only fallback declarations for `QVulkanFunctions` classes when generated headers are unavailable.

## `sources/desktop/qtbase/src/gui/vulkan/qt_attribution.json`
- Purpose: Third-party attribution manifest for Vulkan XML registry input.
- Important symbols/configuration: ID `vulkan-xml-spec`, version `1.4.308`, license expression `Apache-2.0 OR MIT`, `LicenseFile` points to `LICENSE.txt`, PURL/CPE metadata.
- Dependencies: Qt’s attribution/compliance tooling and release metadata pipeline.
- Integration role: Tracks provenance for generated `QVulkan(Device)Functions` sources.
- Risks: Version drift between `vk.xml` used in generation and declared attribution can create compliance/documentation mismatch.
- Study notes: Confirms codegen source is Khronos Vulkan-Docs tag `v1.4.308`.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkandefaultinstance.cpp`
- Purpose: Lazy singleton-style helper that creates a default `QVulkanInstance` for internal consumers.
- Important symbols/configuration: `QVulkanDefaultInstance::instance()`, global `s_vulkanInstance`, flags (`EnableValidation`), API version clamp logic (requests up to 1.4), uses `QRhiVulkanInitParams::preferredInstanceExtensions()`.
- Dependencies: `QVulkanInstance`, QRhi Vulkan init params, Qt logging.
- Integration role: Supplies a ready-to-use instance for Qt subsystems that do not require app-managed instance ownership.
- Risks: Global mutable state; not obviously synchronized for concurrent access; `setFlag()` after creation is ignored with warning.
- Study notes: Version selection is conservative by design to avoid future-version surprises.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkandefaultinstance_p.h`
- Purpose: Private header for default Vulkan instance helper.
- Important symbols/configuration: `QVulkanDefaultInstance` struct API and `EnableValidation` flag enum.
- Dependencies: QtGui private global header, `QVulkanInstance`, logging category declaration.
- Integration role: Internal convenience API across QtGui sources.
- Risks: Private header, unstable across releases.
- Study notes: Cleanup is explicit via `cleanup()`; lifecycle is not RAII-automatic at process end.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkanfunctions.cpp`
- Purpose: Thin implementation and documentation host for `QVulkanFunctions` and `QVulkanDeviceFunctions` wrappers.
- Important symbols/configuration: Constructors create private dispatch objects; destructors trivial.
- Dependencies: `qvulkanfunctions_p.h` (generated/private dispatch details).
- Integration role: Public API façade for dynamic resolution of core Vulkan commands without direct link-time dependency.
- Risks: Runtime call safety depends on underlying resolved function availability and negotiated API version.
- Study notes: Most complexity is generated/private; this file is primarily API narrative plus object wiring.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkaninstance.cpp`
- Purpose: Public Qt Vulkan instance lifecycle and capability management.
- Important symbols/configuration: `create()/destroy()`, `setLayers/setExtensions/setApiVersion/setFlags`, `supportedLayers/supportedExtensions/supportedApiVersion`, `deviceFunctions()` cache, debug filter APIs, `surfaceForWindow()`, present hooks.
- Dependencies: QPA integration (`createPlatformVulkanInstance`, native interface), `QPlatformVulkanInstance`, generated function wrappers.
- Integration role: Central API apps use before binding Vulkan-capable `QWindow`/`QVulkanWindow`.
- Risks: Many setters become no-ops after instance creation; extension/layer requests silently pruned by backend; unsupported platform returns `VK_NOT_READY`; external instance adoption requires caller to guarantee required extensions.
- Study notes: Object is reusable after `destroy()`; debug filter model supports legacy and modern callback signatures.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkaninstance.h`
- Purpose: Public declarations for `QVulkanInstance`, Vulkan info structs, and filtering/types.
- Important symbols/configuration: `QVulkanLayer`, `QVulkanExtension`, `QVulkanInfoVector::contains()`, flags (`NoDebugOutputRedirect`, `NoPortabilityDrivers`), debug severity/type enums, fallback typedef block when `vulkan.h` missing.
- Dependencies: Vulkan headers when present; QtCore containers/types; `VK_NO_PROTOTYPES` policy.
- Integration role: Stable app-facing contract for Vulkan integration in QtGui.
- Risks: Header-level conditional behavior can differ depending on build environment (`vulkan.h` availability), impacting compile-time API surface.
- Study notes: Designed to compile on systems lacking Vulkan SDK while still exposing basic handle typedefs.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkaninstance_p.h`
- Purpose: Private state holder for `QVulkanInstance`.
- Important symbols/configuration: `platformInst`, requested/enabled layer/extension state, `funcs`, `deviceFuncs` cache, stored debug filters.
- Dependencies: `qvulkaninstance.h`, private Vulkan function wrappers, Qt hash/container types.
- Integration role: Internal coordination of instance state and cached dispatch objects.
- Risks: Cache invalidation responsibility on caller for destroyed devices (`resetDeviceFunctions` path in public API).
- Study notes: `reset()` is authoritative teardown path for platform instance and cached function objects.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkanwindow.cpp`
- Purpose: High-level Vulkan rendering window implementation managing device, queues, swapchain, frame loop, and optional readback.
- Important symbols/configuration: `QVulkanWindowPrivate::init/reset/recreateSwapChain/beginFrame/endFrame`, resource status machine (`Status*`), queue selection, extension filtering + `QT_VULKAN_DEVICE_EXTENSIONS`, sample-count handling, feature modifiers, device-lost recovery, `grab()` path.
- Dependencies: `QVulkanInstance`, `QVulkanFunctions/QVulkanDeviceFunctions`, platform surface integration, Qt event loop/window lifecycle.
- Integration role: Turnkey Vulkan windowing path for applications; encapsulates difficult WSI and synchronization behavior while exposing renderer callbacks.
- Risks: Large stateful lifecycle with many failure points; strict `frameReady()` contract (missing callback stalls loop); async renderer misuse can race teardown; readback path is blocking/expensive; swapchain recreation timing sensitive to surface events and DPI rounding differences.
- Study notes: Key architectural pattern is renderer callbacks (`preInitResources`, `initResources`, `initSwapChainResources`, `startNextFrame`) wrapped by Qt-managed synchronization and recovery logic.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkanwindow.h`
- Purpose: Public API for `QVulkanWindow` and renderer callback interface.
- Important symbols/configuration: `QVulkanWindowRenderer` virtual lifecycle methods; window config APIs (physical device index, device extensions, feature modifiers, sample count, queue modifier); runtime accessors for Vulkan handles/resources; `frameReady()` and `frameGrabbed`.
- Dependencies: `QVulkanInstance`, `QWindow`, Vulkan types.
- Integration role: App-facing convenience layer to build Vulkan render loops without implementing full platform/W SI plumbing.
- Risks: Many accessors are only valid during specific lifecycle phases; misuse leads to warnings or invalid handles.
- Study notes: `frameReady()` on GUI thread is mandatory per frame; API explicitly supports advanced customization via modifiers.

## `sources/desktop/qtbase/src/gui/vulkan/qvulkanwindow_p.h`
- Purpose: Private data model and helper methods backing `QVulkanWindow`.
- Important symbols/configuration: Full per-window Vulkan state (device/queues/pools/swapchain images/frame resources/renderpass/memory indices), function pointers for swapchain/surface queries, status enum.
- Dependencies: `qvulkanwindow.h`, `qwindow_p.h`, Qt containers.
- Integration role: Encapsulates engine internals behind public `QVulkanWindow` API.
- Risks: Complex mutable state and manual resource ownership; correctness depends on strict cleanup ordering (swapchain before surface, fences/semaphores before device destruction).
- Study notes: Useful map for understanding lifecycle invariants and where renderer callbacks can safely touch resources.

