# Research: sources/graphics/drm/exynos/libdrm_exynos.pc.in

Source group: `group-020517-8b89fd7e895b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/drm/exynos/exynos-symbols.txt`
- Purpose: Exported-symbol allowlist for `libdrm_exynos` ABI checks.
- Important symbols/configuration: Public surface is split into device/BO APIs (`exynos_device_*`, `exynos_bo_*`, PRIME helpers, event/VIDI) plus G2D APIs (`g2d_*`).
- Dependencies: Consumed by Meson `symbols_check` test.
- Integration role: Prevents accidental export additions/removals when symbol visibility is hidden by default.
- Risks: ABI drift if new public functions are added but this list is not updated (or vice versa).
- Study notes: Treat this as authoritative public API inventory for this sublibrary.

### FILE: `sources/graphics/drm/exynos/exynos_drm.c`
- Purpose: Userspace wrapper implementation for Exynos DRM GEM, PRIME, VIDI, and DRM event handling.
- Important symbols/configuration: `exynos_device_create/destroy`, `exynos_bo_create/destroy/from_name/get_name/map/get_info`, `exynos_prime_*`, `exynos_vidi_connection`, `exynos_handle_event`.
- Dependencies: `xf86drm` (`drmIoctl`, `drmPrime*`, `drm_mmap`), Exynos IOCTL defs from `exynos_drm.h`, public API from `exynos_drmif.h`.
- Integration role: Core convenience layer used by clients before higher-level G2D ops.
- Risks: `exynos_bo_from_name()` does not populate `bo->size`; `exynos_bo_map()` maps with `bo->size`, so callers need size knowledge from elsewhere. Event parser trusts kernel event framing and does limited structural validation. Commented default BO flags appear inconsistent with enum zero-values.
- Study notes: Buffer lifecycle is kernel-handle-centric; mapping and cross-process sharing are explicit steps, not automatic.

### FILE: `sources/graphics/drm/exynos/exynos_drm.h`
- Purpose: Exynos DRM UAPI-facing definitions (structs, flags, IOCTL numbers, event payloads).
- Important symbols/configuration: `drm_exynos_gem_create/info`, `drm_exynos_vidi_connection`, GEM memory-type flags, G2D IOCTL IDs, `DRM_EXYNOS_G2D_EVENT`.
- Dependencies: Includes core `drm.h`; consumed by both kernel-facing wrapper code and public headers.
- Integration role: Contract layer between userspace library and kernel DRM driver.
- Risks: IOCTL/layout stability is critical; bitmask semantics must remain consistent across versions.
- Study notes: Distinguish generic GEM ioctls (`GEM_OPEN/FLINK`) from Exynos-private ioctls (`EXYNOS_GEM_*`, `EXYNOS_G2D_*`).

### FILE: `sources/graphics/drm/exynos/exynos_drmif.h`
- Purpose: Public C API header for `libdrm_exynos` helper objects and functions.
- Important symbols/configuration: `struct exynos_device`, `struct exynos_bo`, `struct exynos_event_context`, `EXYNOS_EVENT_CONTEXT_VERSION`, all exported function prototypes.
- Dependencies: `xf86drm.h`, `stdint.h`, `exynos_drm.h`.
- Integration role: Main include for client applications using Exynos BO/event/PRIME/VIDI helpers.
- Risks: Event handling depends on correctly initialized `drmEventContext` version/handlers; API is pointer-heavy with minimal defensive constraints.
- Study notes: Header is C++-safe (`extern "C"`), and separates wrapper types from raw UAPI structs.

### FILE: `sources/graphics/drm/exynos/exynos_fimg2d.c`
- Purpose: Implementation of Exynos FIMG2D command construction/submission APIs (fill, copy, move, scale, blend).
- Important symbols/configuration: `g2d_context` command queues, `g2d_flush()` -> `DRM_IOCTL_EXYNOS_G2D_SET_CMDLIST`, `g2d_exec()` -> `DRM_IOCTL_EXYNOS_G2D_EXEC`, operation APIs `g2d_*`.
- Dependencies: `xf86drm`, Exynos G2D IOCTL structs (`exynos_drm.h`), register offsets (`fimg2d_reg.h`), public image/enum types (`exynos_fimg2d.h`).
- Integration role: Hardware-acceleration path layered above BO/FD setup and below application rendering logic.
- Risks: Multiple coordinate/bounds calculations look error-prone (notably in `g2d_copy`/`g2d_move` width/height clipping logic). Event userdata is cleared before ioctl success is known. Command-list limits require strict flush/exec discipline.
- Study notes: Design is “record commands then submit”; understanding register writes in each API call is key to debugging output correctness.

### FILE: `sources/graphics/drm/exynos/exynos_fimg2d.h`
- Purpose: Public FIMG2D API/type definitions for formats, blending, image descriptors, and function prototypes.
- Important symbols/configuration: `enum e_g2d_color_mode`, `e_g2d_op`, coefficient/ROP/bitblt unions, `struct g2d_image`, `g2d_*` APIs.
- Dependencies: Uses `drm_exynos_g2d_userptr` from `exynos_drm.h`.
- Integration role: Primary contract for callers constructing G2D operations.
- Risks: Bitfield-heavy unions are sensitive to compiler/ABI assumptions; `G2D_YCbCr_ORDER_MASK` uses `3 < 12` (likely typo vs shift), which can misdefine mask semantics.
- Study notes: `color_mode` combines format/order/range bits, so callers must compose flags carefully.

### FILE: `sources/graphics/drm/exynos/fimg2d_reg.h`
- Purpose: Register-offset constants for FIMG2D command programming.
- Important symbols/configuration: Source/destination base/stride/color/rect registers, scaling/blend/ROP/color key registers.
- Dependencies: Referenced by `exynos_fimg2d.c` when assembling command lists.
- Integration role: Low-level mapping from API operations to hardware register writes.
- Risks: Hard-coded offsets are version-coupled; misuse or stale offsets can silently corrupt operations.
- Study notes: Registers are grouped by functional block (source, destination, mask, blend), which matches call-path structure in `exynos_fimg2d.c`.

### FILE: `sources/graphics/drm/exynos/libdrm_exynos.pc.in`
- Purpose: `pkg-config` template for downstream build integration.
- Important symbols/configuration: `Libs: -ldrm_exynos`, include dirs (`libdrm`, `exynos`), `Requires.private: libdrm`, version `0.7`.
- Dependencies: Filled by build system at install time.
- Integration role: Enables consumers to discover headers/libs and transitive private requirement on `libdrm`.
- Risks: Version here can diverge from shared-object versioning strategy if not maintained together.
- Study notes: Private dependency means static linkers pull `libdrm`; shared consumers may not need explicit link flags.

### FILE: `sources/graphics/drm/exynos/meson.build`
- Purpose: Build/install/test definition for `libdrm_exynos`.
- Important symbols/configuration: Builds `drm_exynos` from `exynos_drm.c` + `exynos_fimg2d.c`, hidden visibility, installs headers, creates pkg-config metadata, runs `exynos-symbols-check`.
- Dependencies: Links against `libdrm`, depends on threads, uses shared project include dirs/config file.
- Integration role: Connects source, ABI policy, packaging metadata, and install layout.
- Risks: Two version tracks (`library version 1.@patch_ver@.0` vs pkg `0.7`) may confuse downstream compatibility expectations.
- Study notes: `meson.override_dependency('libdrm_exynos', ...)` allows internal Meson users to depend on this target uniformly.

