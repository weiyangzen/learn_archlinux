# Research: sources/graphics/mesa/src/nouveau/drm-shim/nouveau_noop.c

Source group: `group-021664-0fddbc8ff8a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/nouveau/drm-shim/README.md`

- **Purpose**: Documents a `nouveau_noop` DRM shim backend used to let Mesa/Nouveau userspace paths run for tooling (notably `shader-db`) without executing real GPU work.
- **Important configuration**:
  - `MESA_LOADER_DRIVER_OVERRIDE=nouveau`
  - `LD_PRELOAD=$prefix/lib/libnouveau_noop_drm_shim.so`
  - Optional chipset override: `NOUVEAU_CHIPSET=<hex>`; default is `f0` (GK110).
- **Dependencies/assumptions**: Assumes Mesa loader override + preload-based shim interception model and shader-db-style offline/analysis workflows.
- **Integration role**: Serves as operator-facing contract for selecting GPU generation behavior in the shim so Nouveau compiler/runtime code paths can be exercised deterministically.
- **Risks**:
  - Users may mistake this for functional rendering support; submit path is explicitly stubbed.
  - Chipset table influences exposed capabilities, so wrong `NOUVEAU_CHIPSET` can invalidate test comparisons.
- **Study notes**: The chipset mapping table is key context for interpreting class selection logic in `nouveau_noop.c` (3D/compute/copy object classes vary by chip family).

---

### FILE: `sources/graphics/mesa/src/nouveau/drm-shim/meson.build`

- **Purpose**: Builds and installs the shared preload library `libnouveau_noop_drm_shim.so`.
- **Important symbols/configuration**:
  - `shared_library('nouveau_noop_drm_shim', 'nouveau_noop.c', ...)`
  - Include dirs: `inc_include`, `inc_src`
  - Dependency: `dep_drm_shim`
  - Compiler arg gate: `cc.get_supported_arguments('-Wno-gnu-variable-sized-type-not-at-end')`
  - `gnu_symbol_visibility: 'hidden'`
  - `install: true`
- **Dependencies**: Meson build graph must provide `dep_drm_shim` and include dir vars from parent Mesa build definitions.
- **Integration role**: Packaging hook that makes the shim available for `LD_PRELOAD` usage documented in README.
- **Risks**:
  - Hidden visibility may break expected symbol export if shim entrypoints are not explicitly reachable by loader conventions.
  - Warning suppression is compiler-conditional; behavior may differ across toolchains.
- **Study notes**: No multi-source split here; all behavior is concentrated in `nouveau_noop.c`, so build artifact debugging should start there.

---

### FILE: `sources/graphics/mesa/src/nouveau/drm-shim/nouveau_noop.c`

- **Purpose**: Implements a minimal Nouveau DRM shim that fakes enough kernel/driver behavior for userspace initialization, BO lifecycle, class discovery, and capability queries while no-oping execution/submission.
- **Important symbols/configuration**:
  - Global behavior:
    - `drm_shim_driver_prefers_first_render_node = true`
    - `drm_shim_driver_init()` registers ioctl table/version/sysfs overrides and sets `NOUVEAU_DISABLE_FENCES=true`.
  - Device/chip config:
    - `device_info.chip_id` populated by `NOUVEAU_CHIPSET` env (`strtol(...,16)`), default `0xf0`.
  - Core structs:
    - `nouveau_device { next_offset }` for fake GPU VA allocation.
    - `nouveau_shim_bo` extends `shim_bo` with `offset`.
  - Major ioctl handlers:
    - `nouveau_ioctl_gem_new/info`: create/lookup BOs, assign fake offsets/map handles.
    - `nouveau_ioctl_gem_pushbuf`: reports fixed VRAM/GART availability, no execution.
    - `nouveau_ioctl_channel_alloc`: reports pushbuf domains by chip generation, allocates notifier BO (not freed).
    - `nouveau_ioctl_get_param`: returns hardcoded capabilities/IDs/memory sizes.
    - `nouveau_ioctl_nvif`: handles `MTHD` (`NV_DEVICE_V0_INFO`) and `SCLASS` class enumeration based on chip family.
  - Ioctls intentionally stubbed via `nouveau_ioctl_noop`: channel free, grobj/notifier alloc/free, VM ops, exec, zcull info.
- **Dependencies**:
  - DRM/Nouveau UAPI headers: `drm-uapi/nouveau_drm.h`, `nouveau/nvif/*`.
  - Mesa shim/util infrastructure: `drm_shim.h`, `os_misc.h`, `u_math.h`.
  - Class constants from generated `nv_object.xml.h`.
- **Integration role**:
  - Acts as preload-time kernel façade for Nouveau userspace stacks.
  - Enables compiler/capability-driven paths and object class negotiation without hardware.
  - Exposes fixed sysfs PCI metadata via `drm_shim_override_file(...)` to satisfy probing logic.
- **Risks**:
  - Functional mismatch risk: many params/capabilities are hardcoded and may diverge from real hardware behavior.
  - Resource leak acknowledged in `channel_alloc` (notify BO), acceptable for short-lived/single-screen runs but poor for long sessions.
  - `NOUVEAU_GEM_CPU_FINI` mapped to `nouveau_ioctl_gem_info` looks suspicious semantically; likely harmless in this shim but worth validation.
  - `strtol` parsing has no explicit error checking; malformed `NOUVEAU_CHIPSET` could yield unintended `chip_id`.
- **Study notes**:
  - Class selection logic (`NVIF_IOCTL_V0_SCLASS`) is the highest-value area for architecture-specific behavior.
  - Fake memory/accounting values (`3 GiB VRAM`, `1 TiB GART`, BAR size, graph units) are test-shaping constants.
  - Sysfs override content intentionally pins PCI identity (GTX 780-era IDs) independent of selected `chip_id`; this split can matter when debugging userspace detection paths.

