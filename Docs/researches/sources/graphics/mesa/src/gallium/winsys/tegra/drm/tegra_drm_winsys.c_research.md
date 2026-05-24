# Research: sources/graphics/mesa/src/gallium/winsys/tegra/drm/tegra_drm_winsys.c

Source group: `group-021374-2f80b7068255`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/tegra/drm/meson.build`

**Purpose**
- Defines the Tegra DRM Gallium winsys build unit and exposes it as a dependency for Tegra driver consumers.

**Important symbols / configuration**
- `libtegradrm = static_library(...)`
  - Builds static lib `tegradrm` from `tegra_drm_winsys.c`.
  - Pulls Gallium/Mesa include roots (`inc_gallium*`, `inc_src`, etc.).
  - Links Mesa utility internal dep: `idep_mesautil`.
- `driver_tegra = declare_dependency(...)`
  - Adds compile flag `-DGALLIUM_TEGRA`.
  - Exposes `libtegradrm` to downstream targets.

**Dependencies**
- Meson build infrastructure.
- Internal include dir variables and `idep_mesautil` defined elsewhere in Mesa build graph.

**Integration role**
- Build-time bridge: packages the DRM-facing winsys entrypoint and injects Tegra feature define to dependent components (likely Gallium Tegra driver code).

**Risks**
- Tight coupling to globally defined Meson vars (`inc_*`, `idep_mesautil`); breakage if parent build layout changes.
- `static_library` means symbol visibility/link order issues can surface only at final link stage.

**Study notes**
- Trace where `driver_tegra` is consumed to understand full Tegra driver composition.
- Confirm what `-DGALLIUM_TEGRA` gates in higher layers.

---

### `sources/graphics/mesa/src/gallium/winsys/tegra/drm/tegra_drm_public.h`

**Purpose**
- Public winsys header exposing Tegra DRM screen creation API to external/internal callers.

**Important symbols / configuration**
- Forward declaration: `struct pipe_screen;`
- API: `struct pipe_screen *tegra_drm_screen_create(int fd);`
- Include guard: `__TEGRA_DRM_PUBLIC_H__`.

**Dependencies**
- Depends on Gallium type contract for `pipe_screen` (forward-declared only here).
- Callers must provide a valid DRM file descriptor.

**Integration role**
- Stable minimal interface boundary between platform/loader code and Tegra Gallium screen initialization.

**Risks**
- Very thin contract: no explicit ownership/error semantics documented in header.
- ABI/API drift risk if implementation behavior changes without header-level documentation updates.

**Study notes**
- Check call sites for expected fd ownership and lifecycle assumptions.
- Compare with other Gallium winsys public headers for consistency (error handling/documentation style).

---

### `sources/graphics/mesa/src/gallium/winsys/tegra/drm/tegra_drm_winsys.c`

**Purpose**
- Implements Tegra DRM screen factory by preparing a safe fd and delegating real screen creation to Tegra core.

**Important symbols / configuration**
- `tegra_drm_screen_create(int fd)`:
  1. Duplicates input fd via `os_dupfd_cloexec(fd)`.
  2. Calls `tegra_screen_create(fd)`.
  3. Closes duplicated fd on failure.
  4. Returns `pipe_screen*` on success, `NULL` on failure.
- Includes:
  - `util/os_file.h` for `os_dupfd_cloexec`.
  - `tegra/tegra_screen.h` for `tegra_screen_create`.
  - `util/u_debug.h` included but not used in shown snippet.

**Dependencies**
- POSIX fd semantics (`close`, `fcntl` context).
- Mesa util fd helper for CLOEXEC-safe dup.
- Tegra Gallium screen backend (`tegra_screen_create`).

**Integration role**
- Runtime adapter between generic DRM fd providers and Tegra Gallium screen backend.
- Encapsulates fd duplication workaround (comment references Xinerama-related issues).

**Risks**
- Implicit ownership transfer: assumes `tegra_screen_create` owns and later manages the duplicated fd on success.
- If `tegra_screen_create` contract changes (e.g., non-owning fd), this wrapper could leak or mismanage fd lifetime.
- Unused include (`u_debug.h`) may indicate stale debug path or cleanup opportunity.

**Study notes**
- Validate `tegra_screen_create` fd ownership contract in `tegra_screen` implementation.
- Investigate historical/Xinerama bug context; workaround may encode legacy constraints worth revalidating.
- Check whether fd duplication is mirrored in other winsys backends for consistent behavior.

