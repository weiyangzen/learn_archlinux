# Research: sources/graphics/mesa/src/gallium/drivers/tegra/tegra_resource.h

Source group: `group-021150-c202bcc7088b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/tegra/meson.build`
- **Purpose:** Builds the Gallium Tegra wrapper driver as a static library and exposes it as `driver_tegra`.
- **Important symbols/configuration:** `files_tegra` source list; `libtegra = static_library(...)`; `driver_tegra = declare_dependency(...)`; compile define `-DGALLIUM_TEGRA`; hidden symbol visibility.
- **Dependencies:** Includes Gallium/Mesa include roots; links against `dep_libdrm`, `idep_mesautil`, and `libtegradrm` (via `driver_tegra`).
- **Integration role:** Build-system glue that makes Tegra Gallium code available to the wider Mesa build and consumers of `driver_tegra`.
- **Risks:** Missing source entry or dependency mismatch will fail build/link; hidden visibility can break assumptions if external symbols are expected.
- **Study notes:** Entry point for tracing how Tegra driver objects are compiled and where `GALLIUM_TEGRA` is injected.

## `sources/graphics/mesa/src/gallium/drivers/tegra/tegra_context.c`
- **Purpose:** Implements `pipe_context` for Tegra by wrapping/unwrapping resources and forwarding almost all operations to an underlying GPU context (`context->gpu`, Nouveau-backed).
- **Important symbols/configuration:** `tegra_screen_context_create`; `tegra_destroy`; many `tegra_*` forwarding callbacks assigned into `context->base`; wrapper helpers around draw, resource/map, sampler views, fences, queries, compute, video, and barriers.
- **Dependencies:** Gallium `pipe_context` API; util helpers (`u_draw`, `u_upload_mgr`, defaults); Tegra wrapper types from `tegra_context.h`, `tegra_resource.h`, `tegra_screen.h`.
- **Integration role:** Core runtime adapter between Gallium frontend calls and underlying GPU driver objects, with selective translation of wrapped objects (`tegra_resource_unwrap`, `tegra_sampler_view_unwrap`).
- **Risks:**  
  - Manual/private refcount hack (`+/-100000000`) for sampler/resource wrappers is fragile and easy to misuse.  
  - Several TODO/`XXX` paths are incomplete (`set_global_binding` resource unwrap, `launch_grid` indirect unwrap).  
  - `tegra_clear` ignores incoming `scissor_state` (passes `NULL`), which may alter expected clear behavior.  
  - Correctness depends on consistently unwrapping wrapped resources before forwarding.
- **Study notes:** This file is mostly a dispatch table plus thin adapters; focus review on non-trivial paths: `draw_vbo`, sampler-view lifetime, transfer map/unmap, and barrier/compute corner cases.

## `sources/graphics/mesa/src/gallium/drivers/tegra/tegra_context.h`
- **Purpose:** Declares Tegra context-side wrapper structs and cast/unwrap helpers.
- **Important symbols/configuration:** `struct tegra_context` (`base` + `gpu`); `tegra_screen_context_create`; `struct tegra_sampler_view`; `struct tegra_transfer`; inline converters (`to_tegra_*`, `tegra_sampler_view_unwrap`).
- **Dependencies:** `pipe/p_context.h`, `pipe/p_state.h`.
- **Integration role:** Shared type contract between context implementation and other Tegra driver units.
- **Risks:** Unsafe C-style casts assume object provenance is always correct; header guard end comment says `TEGRA_SCREEN_H` (comment typo).
- **Study notes:** Minimal but foundational; understanding wrappers here is required to reason about forwarding logic in `tegra_context.c`.

## `sources/graphics/mesa/src/gallium/drivers/tegra/tegra_resource.h`
- **Purpose:** Defines wrapped resource/surface objects used to bridge Tegra-facing Gallium objects to underlying GPU resources.
- **Important symbols/configuration:** `struct tegra_resource` (`base`, `gpu`, private `refcount`, scanout metadata: modifier/stride/handle/size); `struct tegra_surface`; inline unwrap helpers.
- **Dependencies:** `pipe/p_state.h`.
- **Integration role:** Carries both Gallium-facing resource identity and backing GPU object, enabling handle export/import and unwrapping in context/screen code.
- **Risks:** Lifetime correctness relies on disciplined private refcount management in implementation files; bad cast/unwrap use can corrupt object handling.
- **Study notes:** Scanout metadata fields are populated by screen-side import logic and used for KMS-handle export decisions.

## `sources/graphics/mesa/src/gallium/drivers/tegra/tegra_screen.c`
- **Purpose:** Implements `pipe_screen` wrapper for Tegra DRM/display path while delegating rendering capabilities/resources to a Nouveau render-node screen.
- **Important symbols/configuration:** `tegra_screen_create(int fd)`; `tegra_screen_resource_create*` variants; `tegra_screen_resource_get_handle`; `tegra_screen_import_resource`; capability memcpy from `screen->gpu` into `screen->base`.
- **Dependencies:** DRM UAPI (`drm_fourcc`, `tegra_drm`, `xf86drm`); loader (`loader_open_render_node_platform_device`); Nouveau public screen create; Gallium `pipe_screen`.
- **Integration role:** Top-level bridge that combines Tegra display FD with Nouveau GPU FD/screen, exposing one Gallium screen to upper layers.
- **Risks:**  
  - Assumption-heavy scanout/modifier logic (forces linear for scanout without modifiers; assumes modifier-created resources are scanout).  
  - Handle-routing policy in `resource_get_handle` can be wrong for uncommon sharing paths.  
  - Some paths marked `XXX` are passthroughs and may bypass wrapper invariants (`resource_create_front`, `resource_from_user_memory`).  
  - Dual-FD lifecycle (display vs render node) requires careful cleanup/error handling.
- **Study notes:** Key file for understanding architecture: Tegra KMS/display interoperability + Nouveau rendering delegation; review import/export handle paths first.

## `sources/graphics/mesa/src/gallium/drivers/tegra/tegra_screen.h`
- **Purpose:** Declares Tegra screen wrapper type and constructor.
- **Important symbols/configuration:** `struct tegra_screen { base, fd, gpu, gpu_fd }`; `to_tegra_screen`; `tegra_screen_create`.
- **Dependencies:** `pipe/p_screen.h`.
- **Integration role:** Shared screen structure used by `tegra_screen.c` and context creation path.
- **Risks:** Minimal on its own; correctness depends on users respecting wrapper type assumptions.
- **Study notes:** Captures the central design: one wrapper `pipe_screen` owns both Tegra display FD and underlying GPU `pipe_screen`.

