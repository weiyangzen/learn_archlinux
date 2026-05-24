# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkvideoutils-private.c

Source group: `group-024415-2e87d12b1e9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstvkswapper.c`
- **Purpose:** Implements `GstVulkanSwapper`, the render/present helper that owns Vulkan surface/swapchain lifecycle and blits incoming `GstVulkanImageMemory` frames to a window surface.
- **Key symbols/config:** `GstVulkanSwapperPrivate` (surface capabilities, formats, present modes, swapchain images, trash list, render lock); properties `force-aspect-ratio`, `pixel-aspect-ratio`; required extension `VK_KHR_swapchain`.
- **Dependencies:** `GstVulkanDevice/Instance/Queue/Window`, Vulkan KHR swapchain entrypoints, `GstVideoInfo/Caps`, `GstVulkanTrashList` for deferred semaphore/buffer/cmd cleanup.
- **Integration role:** Typical flow is `new()` -> `choose_queue()` -> `get_supported_caps()` -> `set_caps()` (allocates/resizes swapchain) -> `render_buffer()` on each frame; also reacts to window `draw/resize/close` signals.
- **Risks/quirks:** no support for separate graphics/present queues (hard failure); TODOs around `VK_SUBOPTIMAL_KHR`; barrier transitions are manual and error-prone; potential bug in `gst_vulkan_swapper_get_surface_rectangles()` writes `*display_rect` inside `if (surface_location)` instead of `*surface_location`.
- **Study notes:** Focus on `_render_buffer_unlocked()` and `_build_render_buffer_cmd()` for synchronization/barrier behavior and on resize/reacquire paths for out-of-date swapchains.

### `gstvkswapper.h`
- **Purpose:** Public API/type declaration for swapper helper object.
- **Key symbols/config:** `GST_VULKAN_SWAPPER_VIDEO_FORMATS` (`{ RGBA, BGRA, RGB, BGR }`), object fields (`device`, `window`, `queue`, `cmd_pool`), exported methods for queue selection, caps probing, caps set, rendering, and rectangle query.
- **Dependencies:** GStreamer core/video and Vulkan wrapper headers.
- **Integration role:** Consumed by sinks/renderers needing a reusable Vulkan present path.
- **Risks:** Public struct exposes core pointers, so lifetime correctness is critical for users embedding it.

### `gstvktrash.c`
- **Purpose:** Fence-driven deferred-destruction system (`GstVulkanTrash` + `GstVulkanTrashList`) for Vulkan/GStreamer resources.
- **Key symbols/config:** `gst_vulkan_trash_new*` constructors, notify callbacks (`*_object_unref`, `*_mini_object_unref`), pooled `GstVulkanTrashList` and concrete `GstVulkanTrashFenceList` implementation (`add/gc/wait`).
- **Dependencies:** `GstVulkanFence`, `GstVulkanHandlePool`, Vulkan fence wait APIs.
- **Integration role:** Used by render paths (like swapper) to release semaphores/command buffers/buffers only after GPU completion.
- **Risks/quirks:** `FREE_WITH_VK_PARENT` notes `FIXME: keep parent alive ?`; wait path assumes all fences belong to one device (`g_assert`); pool reuse requires strict reset discipline.
- **Study notes:** Track miniobject dispose path (`dispose` may return to pool instead of freeing) to understand ownership.

### `gstvktrash.h`
- **Purpose:** Public API/ABI definitions for deferred cleanup objects and list abstraction.
- **Key symbols/config:** `GstVulkanTrashNotify`, inline ref/unref helpers, list vfunc typedefs (`GC/Add/Wait`), final type `GstVulkanTrashFenceList`.
- **Dependencies:** Vulkan wrapper types, GStreamer miniobject/object lifetimes.
- **Integration role:** Contract layer for modules that schedule post-fence cleanup.
- **Risks:** Misusing `gst_vulkan_trash_new_*` with non-live fence/device can defer invalid destruction.

### `gstvkutils.c`
- **Purpose:** General Vulkan utility layer for context negotiation, query forwarding, image-view caching, and shader module creation.
- **Key symbols/config:** `gst_vulkan_ensure_element_data`, `gst_vulkan_ensure_element_device`, `gst_vulkan_handle_set_context/query`, `gst_vulkan_get_or_create_image_view*`, `gst_vulkan_create_shader`.
- **Dependencies:** `GstContext`/pad queries/message bus, Vulkan device/instance/display helpers, `GstVulkanImageMemory` view cache.
- **Integration role:** Shared bootstrap and helper logic for Vulkan elements/base classes.
- **Risks/quirks:** context resolution depends on cooperative peers/app; shader loader validates SPIR-V magic and handles opposite-endian blobs (rare path but correctness-sensitive).
- **Study notes:** Read alongside element `set_context/query/start` implementations to see the full negotiation lifecycle.

### `gstvkutils.h`
- **Purpose:** Public declarations for utility functions in `gstvkutils.c`.
- **Key symbols/config:** Context/data/device helpers, query runners, image-view helpers, shader creation API.
- **Dependencies:** Core GStreamer + Vulkan wrapper API.
- **Integration role:** Common include for Vulkan-capable elements/libraries.
- **Risks:** Callers must respect ownership/transfer semantics and provide valid context/query objects.

### `gstvkvideo-private.c`
- **Purpose:** Private Vulkan Video support: codec extension table, function pointer loading, video session creation/memory binding, codec buffers/views, capability probing.
- **Key symbols/config:** `_vk_codec_extensions`, `gst_vulkan_video_get_vk_functions`, `gst_vulkan_video_session_create/destroy`, `gst_vulkan_video_codec_buffer_new`, `gst_vulkan_video_image_create_view`, `gst_vulkan_video_try_configuration`.
- **Dependencies:** Vulkan Video KHR APIs, physical-device capability/format queries, private profile/capabilities structs.
- **Integration role:** Backend plumbing for Vulkan video decode/encode private components.
- **Risks/quirks:** complex pNext chain construction and memory binding are failure-prone; decode/encode branching must match codec op flags exactly; feature-dependent flags (maintenance1 inline queries) alter behavior.
- **Study notes:** Start with `gst_vulkan_video_try_configuration()` for capability discovery, then session create/bind path.

### `gstvkvideo-private.h`
- **Purpose:** Private declarations/macros for Vulkan Video internals.
- **Key symbols/config:** codec extension enum, function-list macros, `GstVulkanVideoFunctions`, `GstVulkanVideoSession`, operation-classification macros (`IS_DECODE/IS_ENCODE`), exported private helpers.
- **Dependencies:** `gstvkapi.h`, `gstvkvideoutils-private.h`.
- **Integration role:** Shared internal interface across private decoder/encoder/video modules.
- **Risks:** Macros hardcode bit-pattern assumptions for operation type split.

### `gstvkvideofilter.c`
- **Purpose:** Base class `GstVulkanVideoFilter` for Vulkan `GstBaseTransform` elements.
- **Key symbols/config:** start/stop lifecycle, context query/set handling, caps tracking, allocation decision (ensures Vulkan image buffer pool), getters for instance/device/queue.
- **Dependencies:** `gstvkutils` context/device helpers, queue context APIs, Vulkan image pool.
- **Integration role:** Reusable superclass for Vulkan video transforms.
- **Risks/quirks:** selects graphics queue fallback if peer context absent; allocation path assumes Vulkan memory feature pipeline.
- **Study notes:** Subclasses should rely on this class for infra and override transform operations only.

### `gstvkvideofilter.h`
- **Purpose:** Public type declaration for `GstVulkanVideoFilter`.
- **Key symbols/config:** struct fields for instance/device/queue and in/out caps/info, getter APIs.
- **Dependencies:** GStreamer video + Vulkan queue headers.
- **Integration role:** ABI surface for subclass authors.
- **Risks:** Direct struct field access in subclasses means ABI discipline matters.

### `gstvkvideoutils-private.c`
- **Purpose:** Private conversion/validation utilities between `GstCaps` and Vulkan video profile structs.
- **Key symbols/config:** codec/profile/chroma/bitdepth mapping tables; `gst_vulkan_video_profile_to_caps`, `..._from_caps`, `..._is_valid`, `..._is_equal`.
- **Dependencies:** Vulkan video std profile enums and GStreamer caps APIs.
- **Integration role:** Central mapping logic used by Vulkan video capability negotiation.
- **Risks/quirks:** mapping coverage is explicit and partial (unknown profiles fail); `gst_vulkan_video_profile_is_equal()` currently only handles decode ops (encode paths return `FALSE`).
- **Study notes:** Keep table updates synchronized with new Vulkan video profile enums and GStreamer caps conventions.

### `gstvkvideoutils-private.h`
- **Purpose:** Private data model/API for Vulkan video profile/capability structures and conversion helpers.
- **Key symbols/config:** `GstVulkanVideoProfile`, `GstVulkanVideoCapabilities`, `GstVulkanVideoOperation` enum, conversion/validation prototypes.
- **Dependencies:** Vulkan API types through `gstvkapi.h`.
- **Integration role:** Shared internal schema for decoder/encoder/config probing code.
- **Risks:** incorrect `pNext`/union field selection can silently corrupt capability negotiation.

### `gstvkwindow.c`
- **Purpose:** Abstract `GstVulkanWindow` implementation and platform backend selection/dispatch.
- **Key symbols/config:** signals (`close`, `draw`, `resize`, `mouse-event`, `key-event`), `gst_vulkan_window_new()` backend selection via `GST_VULKAN_WINDOW`, virtual methods (`get_surface`, `get_presentation_support`, etc.), dummy fallback window.
- **Dependencies:** Platform-specific window/display implementations (XCB/Wayland/Cocoa/iOS/Win32/Android), Vulkan display/device objects, GLib signals.
- **Integration role:** Unified window/surface abstraction used by sinks/swappers.
- **Risks/quirks:** if no backend available, dummy window is created (rendering expectations must handle this); close behavior uses boolean accumulator across handlers.
- **Study notes:** Pair with `meson.build` feature flags to see which backends can exist on a target build.

### `gstvkwindow.h`
- **Purpose:** Public window abstraction API and vfunc contract.
- **Key symbols/config:** window error domain/types, class vfuncs for open/close/surface/presentation support/events, signal-triggering helper APIs.
- **Dependencies:** core GStreamer + Vulkan wrapper types.
- **Integration role:** Base ABI for backend-specific window classes and consumers like swapper.
- **Risks/quirks:** lock macros exist but underlying `lock` field is commented out in struct, so these macros are effectively unsafe if used directly.

### `meson.build` (vulkan subdir)
- **Purpose:** Build orchestration for `gstvulkan` library, platform windowing backends, optional Vulkan Video internals, GIR generation, and pkg-config exports.
- **Key symbols/config:** options `vulkan`, `vulkan-windowing`, `vulkan-video`; config defines `GST_VULKAN_HAVE_WINDOW_*`, `GST_VULKAN_HAVE_VIDEO_EXTENSIONS`; platform-specific dependency checks; generated `vulkan-enumtypes.*`.
- **Dependencies:** Vulkan loader/MoltenVK, platform libs (`xcb`, `wayland-client`, Apple frameworks, `gdi32`), GStreamer base/video.
- **Integration role:** Decides compiled source set and exposed dependencies for downstream use.
- **Risks/quirks:** no windowing backend is fatal when Vulkan enabled; Vulkan Video requires header/version probe (`>=1.4 + header 317` equivalent check path); minor typo `gstvulkanwyland_dep` variable naming.
- **Study notes:** This file is the authoritative feature matrix for runtime/backend behavior.

### `vulkan-prelude.h`
- **Purpose:** Export/import macro prelude for Vulkan library symbols.
- **Key symbols/config:** `GST_VULKAN_API` toggles on `BUILDING_GST_VULKAN`.
- **Dependencies:** GStreamer API visibility macros.
- **Integration role:** Ensures correct symbol visibility across shared-library boundaries.
- **Risks:** incorrect build define causes wrong linkage visibility.

### `vulkan.h`
- **Purpose:** Umbrella public include for the whole GStreamer Vulkan API.
- **Key symbols/config:** aggregates core wrappers, helper objects (`gstvkvideofilter`, `gstvkswapper`, `gstvktrash`), and utils.
- **Dependencies:** all public Vulkan headers in this sublibrary.
- **Integration role:** single-entry include for consumers.
- **Risks:** broad include surface increases compile-time and ABI coupling.

### `vulkan_fwd.h`
- **Purpose:** Forward declarations of Vulkan object types to reduce include coupling.
- **Key symbols/config:** forward-declared structs/classes for instance/device/queue/memory/window/trash/etc.
- **Dependencies:** `vulkan-prelude.h`, GStreamer base types.
- **Integration role:** used by headers needing opaque pointers without full definitions.
- **Risks:** must stay synchronized with actual type names across library.

### `vulkan_mkenum.py`
- **Purpose:** Helper script invoked by Meson to generate `vulkan-enumtypes.h/.c` using `glib-mkenums`.
- **Key symbols/config:** custom `h_array`/`c_array` templates, command-line parsing to support interpreter-wrapped `glib-mkenums` (notably Windows).
- **Dependencies:** Python3, `glib-mkenums`, subprocess execution.
- **Integration role:** codegen step enabling GType registration for enums/flags.
- **Risks:** simplistic argument parsing assumes first arg ending with `glib-mkenums`; failures propagate via subprocess return code.

