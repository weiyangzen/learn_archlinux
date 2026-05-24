# Research: sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/pipe_loader_priv.h

Source group: `group-020990-6d2c29d0074c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/driinfo_gallium.h`

- **Purpose:** Shared DRI config option declarations for all Gallium DRI drivers (performance/debug/misc sections).
- **Important symbols/config:** `DRI_CONF_SECTION_*` and `DRI_CONF_*` macros define default option metadata consumed by Mesa’s driconf/xmlconfig path.
- **Notable defaults:** Most toggles default `false`; notable `true` defaults include `ALLOW_DRAW_OUT_OF_ORDER`, `ALLOW_COMPRESSED_FALLBACK`, `ALLOW_RGB10_CONFIGS`, `ALLOW_RGB16_CONFIGS`.
- **Dependencies:** Macro definitions come from Mesa driconf headers; this file is included into an array initializer (`gallium_driconf`).
- **Integration role:** Baseline option set later merged with driver-specific driconf options before parsing config files or emitting XML.
- **Risks:** Behavior is macro-driven and compile-time opaque; changing defaults here affects every Gallium DRI driver.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/meson.build`

- **Purpose:** Build definition for `pipe-loader` auxiliary library.
- **Important symbols/config:**
  - `files_pipe_loader` includes core sources and conditionally `pipe_loader_drm.c` when `dep_libdrm.found()`.
  - `renderonly_drivers_c_args` adds `-DGALLIUM_*` defines based on enabled Gallium drivers.
  - Builds `pipe_loader_static` with hidden symbols and `build_by_default : false`.
- **Dependencies:** `dep_libdrm`, `idep_xmlconfig`, `idep_mesautil`, include dirs from Gallium/loader/util trees.
- **Integration role:** Compile-time feature gating feeds runtime logic (notably platform render-only compatibility list in DRM code).
- **Risks:** Mis-set Meson options can silently remove backends or driver compatibility paths.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/pipe_loader.c`

- **Purpose:** Backend-agnostic orchestration for device probing, driconf merge/parsing, and `pipe_screen` creation.
- **Important symbols/config:**
  - `backends[]` dispatch table (`pipe_loader_drm_probe` when libdrm exists, plus `pipe_loader_sw_probe`).
  - `gallium_driconf[]` populated via `#include "driinfo_gallium.h"`.
  - `pipe_loader_create_screen_vk()` initializes CPU trace and passes `pipe_screen_config`.
- **Dependencies:** `pipe_loader_priv.h`, driconf/xmlconfig utilities, backend ops implementations.
- **Integration role:** Central API entrypoint used by callers to enumerate devices and instantiate Gallium screens with resolved options.
- **Risks:**
  - `merge_driconf()` allocation failure path is not checked before `driParseOptionInfo`.
  - Ownership assumptions are strict: callers/free paths depend on whether driconf arrays are heap vs static.
- **Study notes:** Call flow is `probe -> load/parse options -> create_screen`; option loading is intentionally idempotent.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/pipe_loader.h`

- **Purpose:** Public API and data model for pipe-loader.
- **Important symbols/config:**
  - `enum pipe_loader_device_type` and `struct pipe_loader_device` (type-discriminated metadata, `driver_name`, ops, option caches).
  - Probe/create/release APIs for DRM/software paths, plus zink/accel/platform helpers.
  - `pipe_loader_get_driinfo_xml()` and driconf discovery API.
- **Dependencies:** `frontend/drm_driver.h`, `util/xmlconfig.h`, forward declarations for `pipe_screen` and DRI SW loader funcs.
- **Integration role:** Stable contract between frontends/winsys code and backend-specific implementations.
- **Risks:** Many APIs are platform/feature-conditional (`HAVE_*`); consumers must handle absent functionality at compile/runtime.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/pipe_loader_drm.c`

- **Purpose:** DRM backend implementation: enumerate nodes, map kernel/PCI devices to Gallium drivers, create screens, provide driver driconf.
- **Important symbols/config:**
  - `driver_descriptors[]` registry (i915/iris/radeonsi/panfrost/zink/kmsro/etc.).
  - Render-node scan constants (`renderD128..renderD191`) and accel scan (`/dev/accel0..255`).
  - Fallback policy: unknown primary node -> `kmsro`, unknown render node -> `zink`; `amdgpu` remapped to `radeonsi`.
  - Virtio path uses `DRM_IOCTL_VIRTGPU_GET_CAPS` and `probe_nctx`.
- **Dependencies:** libdrm (`xf86drm.h`, ioctls), loader helpers, target helper descriptors, virtio DRM UAPI headers.
- **Integration role:** Supplies DRM devices and per-driver driconf to core `pipe_loader.c`; also platform render-capable compatibility discovery.
- **Risks:**
  - `pipe_loader_drm_get_driconf_by_name()` does `memcpy(..., size)` where `size` includes extra string storage, which implies potential source over-read (should copy base struct bytes only).
  - In probe overflow path, code closes `fd` then calls release which closes stored fd again (double-close/EBADF risk).
  - `sw_vk` parameter is ignored in DRM create path.
- **Study notes:** This is the key policy layer for driver selection quirks and fallback behavior.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/pipe_loader_priv.h`

- **Purpose:** Internal interface between core loader and backend implementations.
- **Important symbols/config:** `struct pipe_loader_ops` (`create_screen`, `get_driconf`, `release`) and `pipe_loader_base_release()`.
- **Dependencies:** Public `pipe_loader.h`.
- **Integration role:** Enables polymorphic backends while keeping common lifecycle in core.
- **Risks:** Contract-sensitive: backend `release` must free backend-owned fields and then call `pipe_loader_base_release()`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/pipe-loader/pipe_loader_sw.c`

- **Purpose:** Software backend implementation (`swrast` plus optional kopper/zink software-vulkan path).
- **Important symbols/config:**
  - `pipe_loader_sw_device` carries winsys + optional duplicated fd.
  - `driver_descriptors` winsys table (`dri`, `kms_dri`, `null`, `wrapped`) gated by `HAVE_*` and Android checks.
  - Optional `kopper_driver_descriptors` and `pipe_loader_vk_ops` when `HAVE_DRI && HAVE_ZINK`.
  - `pipe_loader_sw_create_screen()` wraps result with `debug_screen_wrap`.
- **Dependencies:** SW winsys implementations, sw frontend helpers, driconf headers, debug helper.
- **Integration role:** Provides fallback/non-DRM enumeration and screen creation; contributes zink driconf in vk path.
- **Risks:**
  - Feature matrix is highly conditional; missing build flags can remove expected software paths.
  - `pipe_loader_sw_probe()` returns availability count semantics (can report available device even when `devs` array has no capacity), which callers must interpret correctly.
- **Study notes:** SW path intentionally returns no driver-specific driconf (`pipe_loader_sw_get_driconf`), except kopper path which injects zink driconf.

