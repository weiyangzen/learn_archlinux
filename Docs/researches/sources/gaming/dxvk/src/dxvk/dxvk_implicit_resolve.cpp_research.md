# Research: sources/gaming/dxvk/src/dxvk/dxvk_implicit_resolve.cpp

Source group: `group-017814-bc1f28a7327f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_graphics_state.h`
- **Purpose:** Defines compact, hash-friendly representations of graphics/compute pipeline state and a lock-free-ish variant table for pipeline lookup/insertion.
- **Important symbols/config:** `DxvkGraphicsPipelineStateInfo`, `DxvkComputePipelineStateInfo`, packed sub-structs (`DxvkIaInfo`, `DxvkRsInfo`, `DxvkRtInfo`, etc.), `DxvkPipelineVariantTable<K,V>`, `DxvkLimits::*` sizing constants.
- **Dependencies:** Vulkan enums/structs, `lookupFormatInfo`, `util::*` blend/swizzle helpers, `bit::*` (`fnv1a_hash`, `bcmpeq`, `BitMask`, `popcnt`), atomics.
- **Integration role:** Central keying material for pipeline caches and dynamic-state decisions (`useDynamic*`, `writesRenderTarget`, dual-source blend checks). Variant table stores compiled pipeline variants by hashed state.
- **Risks:** Heavy reliance on bitfield layout, enum ranges, and `memcmp`/`memcpy` on packed objects; future Vulkan enum growth can overflow bit allocations (e.g., format/op ranges). `DxvkRtInfo` encoding depends on curated format ranges and 7-bit budget.
- **Study notes:** Read `DxvkRtInfo` encode/decode path and `DxvkPipelineVariantTable::find/add` together; the table uses adaptive “simple scan vs hash traversal” behavior and per-entry sub-tables for collisions.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_hash.h`
- **Purpose:** Lightweight hashing/equality adapters plus incremental FNV-1a hash state.
- **Important symbols/config:** `DxvkEq`, `DxvkHash`, `DxvkHashState` (`Offset`/`Prime` chosen by 32/64-bit host).
- **Dependencies:** `env::is32BitHostPlatform()` from util env.
- **Integration role:** Supplies hash/equality for containers keyed by DXVK objects exposing `.hash()` / `.eq()`.
- **Risks:** `DxvkEq::operator()` returns `size_t` instead of `bool`; works via implicit conversion but is semantically odd and easy to misuse.
- **Study notes:** Track call sites (e.g., unordered maps) to confirm expectation around `.eq()` return type and container comparator requirements.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_image.cpp`
- **Purpose:** Implements image resource lifecycle, sharing/import/export, layout tracking, view creation, and keyed mutex synchronization.
- **Important symbols/config:** `DxvkKeyedMutex::{AcquireSync,ReleaseSync}`, `DxvkImage::{allocateStorageWithUsage,assignStorageWithUsage,trackLayout,queryLayout,canUseUnifiedLayout}`, `DxvkImageView::createView`.
- **Dependencies:** `DxvkDevice`, allocator/resource classes, Vulkan external-memory and debug-utils APIs, D3DKMT keyed mutex APIs on Windows, format/util helpers.
- **Integration role:** Core backend for texture/render-target objects; bridges API-visible image semantics to Vulkan allocations/views and synchronization state used by contexts/presenter.
- **Risks:** Platform-specific keyed mutex path can fail at multiple fence/mutex boundaries; layout tracking correctness depends on accurate subresource indexing and aspect handling; unified-layout heuristics are vendor/feature sensitive.
- **Study notes:** Focus on `assignStorageWithUsage` (view invalidation/versioning), `trackLayout` global-vs-local transition logic, and `createView` legality rules for 1D/2D/3D/cube compatibility.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_image.h`
- **Purpose:** Public/internal interface for image objects, image views, keyed mutexes, and creation/usage metadata.
- **Important symbols/config:** `DxvkImageCreateInfo`, `DxvkImageUsageInfo`, `DxvkImage`, `DxvkImageView`, `DxvkKeyedMutex`, `DxvkRelocateImageInfo`.
- **Dependencies:** Descriptor pool, fence, format/memory/sparse helpers, hashing (`DxvkHash`,`DxvkEq`) for view cache map.
- **Integration role:** Contract consumed by contexts/devices for creating and manipulating image resources, including dynamic usage expansion and per-view descriptor retrieval.
- **Risks:** Mutable state (`m_info`, `m_version`, layouts, view cache) must stay coherent under concurrent use; API comments indicate subtle behavior (3D view slicing, unified layout overrides).
- **Study notes:** Inline helpers (`getDescriptor`, `imageSubresources`, `pickLayout`) are hot-path behavior and worth mapping to call sites in context/barrier code.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_implicit_resolve.cpp`
- **Purpose:** Implements automatic MSAA resolve-image caching and resolve-op queue generation.
- **Important symbols/config:** `DxvkImplicitResolveTracker::{getResolveView,addResolveOp,invalidate,cleanup}`, memory/lifetime thresholds (`MaxMemory=64MiB`, `MaxLifetime=256`, `MinLifetime=16`).
- **Dependencies:** `DxvkDevice`, `DxvkImage/View`, Vulkan resolve structs and subresource helpers.
- **Integration role:** Allows shader-readable access to multisampled content by materializing transient single-sample resolve images and scheduling resolve operations.
- **Risks:** Cache invalidation depends on precise subresource overlap checks; heuristic cleanup may evict useful resolves or retain too many under atypical workloads.
- **Study notes:** Understand how `resolveDone` suppresses duplicate ops and how `trackingId` ties into LRU-like cleanup.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_implicit_resolve.h`
- **Purpose:** Declares resolve-tracker data model and API.
- **Important symbols/config:** `DxvkImplicitResolveView`, `DxvkImplicitResolveOp`, `DxvkImplicitResolveTracker`.
- **Dependencies:** `dxvk_image.h`, vectors/small-vector support indirectly through image types.
- **Integration role:** Context-side component to query replacement resolve views and drain pending resolve ops before draw/dispatch.
- **Risks:** API contract requires callers to call `invalidate` on writes; missed invalidations can produce stale sampled data.
- **Study notes:** Pair header docs with `.cpp` behavior to verify write/read synchronization expectations.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_include.h`
- **Purpose:** Aggregates commonly used DXVK utility, RC, sync, and Vulkan headers.
- **Important symbols/config:** No new symbols; acts as central include surface.
- **Dependencies:** Logging, env/error/math/string, RC system, SHA1 util, sync primitives, Vulkan loader/util layers.
- **Integration role:** Reduces per-file include boilerplate and standardizes baseline dependencies.
- **Risks:** Broad include fan-in can increase compile coupling and hide true direct dependencies.
- **Study notes:** Useful for quickly identifying shared utility modules available across DXVK core.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_instance.cpp`
- **Purpose:** Creates/imports Vulkan instance, configures layers/extensions/debug, initializes and filters adapters.
- **Important symbols/config:** `DxvkInstance::{initVulkanLoader,initVulkanInstance,initAdapters}`, debug env handling (`DXVK_DEBUG`, capture env vars), provider-based extension enablement, adapter ranking/filtering.
- **Dependencies:** Config/options, WSI init/quit, extension providers (platform/VR/XR), Vulkan loader/instance funcs, `DxvkAdapter`, `DxvkDeviceFilter`.
- **Integration role:** Entry point for runtime initialization; determines available adapters and enabled instance/device extension sets.
- **Risks:** Imported-instance extension filtering must match passed extension list; debug-layer behavior differs on environments without layer support; adapter hiding/filter policies can surprise users.
- **Study notes:** Follow extension flow: supported -> known extension struct updates -> enabled set + provider additions -> actual instance creation/import path.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_instance.h`
- **Purpose:** Declares DXVK instance API, extension metadata, debug/instance flags, and import parameters.
- **Important symbols/config:** `DxvkVulkanApiVersion=1.3`, `DxvkInstanceImportInfo`, `DxvkInstanceExtensionInfo`, `DxvkDebugFlag`, `DxvkInstanceFlag`, `DxvkInstance`.
- **Dependencies:** Adapter/filter/options/extension-provider abstractions, config system.
- **Integration role:** Public construction/query interface used by higher-level frontends to enumerate adapters and retrieve runtime capabilities.
- **Risks:** `DxvkInstanceFlag` encoded via Vulkan app version field is a subtle driver-behavior channel; misuse could affect compatibility.
- **Study notes:** Compare declared extension list to `.cpp` `getExtensionList` for what DXVK considers core instance extensions.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_latency.h`
- **Purpose:** Defines latency tracking interface and shared frame timestamp payload.
- **Important symbols/config:** `DxvkLatencyStats`, `DxvkLatencyFrameData`, abstract `DxvkLatencyTracker` with marker/timeline notification API and manual refcounting.
- **Dependencies:** chrono/time utilities, Vulkan types, atomics, RC pointer infra.
- **Integration role:** Common contract for built-in and Reflex/NV trackers used by presenter/context timing hooks.
- **Risks:** Manual `incRef/decRef` lifetime handling can be error-prone if mixed with other ownership models.
- **Study notes:** Method ordering comments are important; callers must emit notifications at specific points for valid latency estimates.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_latency_builtin.cpp`
- **Purpose:** Implements built-in latency control plus optional NV low-latency2 forwarding path.
- **Important symbols/config:** `sleepAndBeginFrame`, `sleepBuiltin`, `sleepNv`, `estimateTime`, `computeFrameInterval`, `m_tolerance`, `FrameCount=8`.
- **Dependencies:** Presenter NV marker/sleep APIs, condition-variable synchronization, FPS limiter/env parsing helpers, high-resolution clock.
- **Integration role:** Active frame pacing/latency reduction backend when Reflex marker-based path is not used.
- **Risks:** Timing algorithm assumes predictable pipeline behavior (limited in-flight frames, stable submit/present ordering); waits on condition variables can stall on abnormal present behavior.
- **Study notes:** `sleepBuiltin` is the core heuristic: computes CPU/GPU estimates from prior frames, derives deadline, then sleeps until CPU start target.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_latency_builtin.h`
- **Purpose:** Declares built-in latency tracker implementation details and helper methods.
- **Important symbols/config:** `DxvkBuiltInLatencyTracker`, `FrameCount=8`, private helpers for NV vs built-in sleep and frame bookkeeping.
- **Dependencies:** Base latency interface, presenter, threading/sync utilities, sleep/time/config helpers.
- **Integration role:** Concrete implementation selected by runtime configuration.
- **Risks:** Small history window can react quickly but may amplify jitter in noisy frame-time patterns.
- **Study notes:** Header method list mirrors lifecycle hooks; good map for where caller instrumentation must exist.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_latency_reflex.cpp`
- **Purpose:** Implements NV Reflex-style latency tracking with app-frame-ID mapping, marker forwarding, sleep, and report translation.
- **Important symbols/config:** `setLatencySleepMode`, `setLatencyMarker`, `latencySleep`, `getFrameReports`, mapping helpers (`allocateFrameId`, `mapFrameId`, `lookupFrameId`), `FrameCount=256`.
- **Dependencies:** Presenter NV latency APIs, mutex/condvar, map container, timing utilities, logger.
- **Integration role:** Advanced latency path for apps using NV markers (or markerless fallback), including exporting corrected timing reports back to app.
- **Risks:** Complex state machine around app-frame ↔ internal-frame mapping; resets/remaps on non-monotonic or desynced frame IDs can drop/ignore markers temporarily.
- **Study notes:** Key to correctness is marker ordering and frame-ID correlation; inspect warning paths (“Expected internal frame ID…”, non-monotonic IDs) to understand recovery logic.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_latency_reflex.h`
- **Purpose:** Declares Reflex tracker API extensions beyond base latency tracker.
- **Important symbols/config:** `DxvkReflexLatencyTrackerNv`, `DxvkReflexFrameReport`, public control/report methods (`setLatencySleepMode`, `setLatencyMarker`, `latencySleep`, `getFrameReports`).
- **Dependencies:** Base latency interface, presenter, threading/sync, config utilities, STL `map/array`.
- **Integration role:** Interface consumed by DXGI/NVAPI-facing layers to drive low-latency mode and marker operations.
- **Risks:** External callers must provide coherent app frame IDs/markers; bad input directly affects frame mapping and report validity.
- **Study notes:** `frameIdFromAppFrameId` exposes mapping for cross-layer synchronization/debugging.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_limits.h`
- **Purpose:** Central constant limits for pipeline/resource dimensions and push-data sizing.
- **Important symbols/config:** `DxvkLimits` enum values (render targets, vertex attrs/bindings, resource slots, spec constants, stride/push sizes, etc.).
- **Dependencies:** `dxvk_include.h` for base types.
- **Integration role:** Compile-time sizing across state structs, descriptor/resource handling, and fixed-array capacities.
- **Risks:** These limits are structural assumptions; mismatches with feature growth can cause truncation, packing pressure, or inability to represent edge cases.
- **Study notes:** Cross-check with packed bitfield widths in `dxvk_graphics_state.h` and descriptor/resource allocators for consistency.

