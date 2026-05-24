# Research: sources/graphics/mesa/src/gfxstream/guest/platform/meson.build

Source group: `group-021402-ac34f1a790bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gfxstream/guest/platform/VirtGpu.cpp`

**Purpose**
- Provides platform-selection glue for guest-side virtgpu device and sync helper creation.
- Maintains a process-global singleton `VirtGpuDevice` instance (`sDevice`) with capset compatibility checks.

**Important symbols / configuration**
- `static VirtGpuDevice* sDevice`: global singleton storage.
- `createPlatformVirtGpuDevice(capset, descriptor)`: chooses backend by env option.
- `VirtGpuDevice::getInstance(capset, descriptor)`: lazy creation + capset guard.
- `VirtGpuDevice::resetInstance()`: explicit singleton teardown.
- `gfxstream::createPlatformSyncHelper()`: backend-selected sync helper factory.
- Runtime switch: `os_get_option("VIRTGPU_KUMQUAT")`.
  - true → `kumquatCreateVirtGpuDevice` / `kumquatCreateSyncHelper`
  - false → `osCreateVirtGpuDevice` / `osCreateSyncHelper`

**Dependencies**
- Internal headers: `VirtGpu.h`, `Sync.h`.
- Utility infra: `util/log.h` (`mesa_loge`), `util/os_misc.h` (`os_get_option`).
- Backend factory symbols are expected from platform subdirs (kumquat / OS-specific implementation units).

**Integration role**
- Central dispatch point between generic guest code and concrete platform virtgpu backend.
- Enforces “single device per process” policy and prevents mixed-capset reuse unless caller requests `kCapsetNone`.

**Risks / caveats**
- Global singleton is not synchronized; concurrent calls could race in multithreaded init/reset paths.
- `resetInstance()` performs raw `delete`; correctness depends on virtual destructor and no external dangling users.
- Capset mismatch returns `nullptr` after logging; callers must handle null safely.
- Env-var-driven backend choice is runtime mutable only at process startup assumptions; behavior depends on deployment environment.

**Study notes**
- Track all call sites of `getInstance`/`resetInstance` to confirm lifecycle discipline.
- Confirm thread model around initialization.
- Inspect backend implementations (`kumquat` and OS-specific factories) for capability parity and error behavior.


### FILE: `sources/graphics/mesa/src/gfxstream/guest/platform/meson.build`

**Purpose**
- Defines build composition for `platform_virtgpu` static library and selects platform backend libraries conditionally.

**Important symbols / configuration**
- `inc_platform_virtgpu = include_directories('include')`
- Always includes `subdir('kumquat')` and starts with `libplatform_virtgpu = [libplatform_virtgpu_kumquat]`.
- Conditional backend inclusion:
  - `if system_has_kms_drm` → add `drm` subdir/lib.
  - `elif host_machine.system() == 'windows'` → add `windows` subdir/lib.
- Builds static lib:
  - Target: `platform_virtgpu`
  - Sources: `VirtGpu.cpp`
  - `cpp_args: gfxstream_guest_args`
  - Includes: `[inc_platform_virtgpu, inc_src]`
  - Links with collected backend libs via `link_with: libplatform_virtgpu`.

**Dependencies**
- Meson variables from parent scope: `system_has_kms_drm`, `gfxstream_guest_args`, `inc_src`.
- Backend static libs exported by `kumquat`, `drm`, `windows` subdirs.

**Integration role**
- Encodes compile-time availability of backend factory implementations that `VirtGpu.cpp` dispatches to at runtime.
- Ensures runtime env switch (`VIRTGPU_KUMQUAT`) has linked symbols available for selected build target(s).

**Risks / caveats**
- If build conditions omit a backend that runtime dispatch can still reference, link/runtime symbol issues may occur (depends on how `osCreate*` is provided).
- `elif` means Windows backend is excluded whenever `system_has_kms_drm` is true; cross-environment assumptions should be validated.
- Static link composition may hide missing-feature issues until platform-specific build/test.

**Study notes**
- Verify each subdir defines the expected factory symbols used in `VirtGpu.cpp`.
- Confirm intended matrix: Linux DRM-only, Windows-only, and kumquat coexistence.
- Check whether `kumquat` is always valid to compile on all hosts or needs guards.

