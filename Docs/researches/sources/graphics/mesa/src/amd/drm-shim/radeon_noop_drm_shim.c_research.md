# Research: sources/graphics/mesa/src/amd/drm-shim/radeon_noop_drm_shim.c

Source group: `group-020730-c181a620efe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/drm-shim/README.md`
- **Purpose:** Documents two LD_PRELOAD-based DRM shim backends (`radeon_noop`, `amdgpu_noop`) used to run Mesa tooling (notably shader-db) without real kernel execution.
- **Important symbols/configuration:** `MESA_LOADER_DRIVER_OVERRIDE` (`r300`/`r600`), `LD_PRELOAD` for selecting shim .so, `RADEON_GPU_ID` (name or hex ID), `AMDGPU_GPU_ID` (chip-name string mapping to `CHIP_*` enums).
- **Dependencies:** Runtime coupling to Mesa loader behavior and the shim shared libraries built in this directory.
- **Integration role:** Operator-facing entrypoint explaining how to activate shim behavior and how device emulation selection feeds into compiled device tables (`amdgpu_devices.c`).
- **Risks:** Easy to misconfigure environment variables; defaults may unintentionally test against the wrong virtual GPU profile.
- **Study notes:** Mentions `amdgpu_dump_states` as the data-capture path for adding new emulated devices; that links directly to `amdgpu_dump_states.c` and `../common/amdgpu_devices.c`.

### FILE: `sources/graphics/mesa/src/amd/drm-shim/amdgpu_dump_states.c`
- **Purpose:** Probe a real AMD render node via libdrm ioctls and print a C-struct-like dump of PCI, DRM version, HW IP, firmware, MMR registers, device info, and memory info.
- **Important symbols/configuration:**  
  - Query helpers: `amdgpu_info_hw_ip_info`, `amdgpu_info_fw_version`, `amdgpu_info_read_mmr_reg`, `amdgpu_info_dev_info`, `amdgpu_info_memory`.  
  - Dump stages: `amdgpu_dump_pci`, `amdgpu_dump_version`, `amdgpu_dump_hw_ips`, `amdgpu_dump_fw_versions`, `amdgpu_dump_mmr_regs`, `amdgpu_dump_dev_info`, `amdgpu_dump_memory`.  
  - Family-gated register collection in `amdgpu_dump_mmr_regs` (pre-AI path gathers raster/tile config registers).
- **Dependencies:** `xf86drm.h`/libdrm APIs (`drmGetDevices2`, `drmGetVersion`, `drmIoctl`), AMDGPU UAPI (`drm-uapi/amdgpu_drm.h`), Mesa `ARRAY_SIZE`.
- **Integration role:** Data-extraction companion for maintaining noop device definitions; output is meant to be transferred into static device tables used by the shim.
- **Risks:**  
  - Silent partial output: many failures return early or `continue`, so dumps can be incomplete without explicit error reporting.  
  - Fixed-size MMR capture buffers (`256`) can truncate future expansions.  
  - Family-name lookup failure aborts device-info printing entirely.
- **Study notes:** If adding newer GPU families/IP blocks, extend `families`, `hw_ips`, firmware list, and register selection logic to keep dumps representative.

### FILE: `sources/graphics/mesa/src/amd/drm-shim/amdgpu_noop_drm_shim.c`
- **Purpose:** Implements a minimal AMDGPU DRM shim backend where command submission and most control ioctls are no-ops, but enough queries/object plumbing exist for userspace initialization paths.
- **Important symbols/configuration:**  
  - Global selected profile: `static const struct amdgpu_device *amdgpu_dev`.  
  - Device choice API: `drm_shim_amdgpu_select_device`, env-driven by `AMDGPU_GPU_ID` in `drm_shim_driver_init`.  
  - Functional ioctls: `DRM_AMDGPU_GEM_CREATE`, `DRM_AMDGPU_GEM_MMAP`, `DRM_AMDGPU_INFO`.  
  - Query handlers map to profile data: `amdgpu_info_*` helpers, including linear MMR lookup against `mmr_regs`.  
  - Shim identity/sysfs spoofing via `drm_shim_override_file(...)`.
- **Dependencies:** Mesa drm-shim core (`drm_shim_fd_lookup`, `drm_shim_bo_*`, `shim_device`), `common/amdgpu_devices.h` table data, AMDGPU UAPI constants, Mesa logging/options utilities.
- **Integration role:** Runtime backend loaded via LD_PRELOAD; emulates kernel-facing behavior for Mesa AMDGPU userspace without hardware execution.
- **Risks:**  
  - Broad no-op success responses can hide real synchronization/submission issues.  
  - `AMDGPU_INFO_HW_IP_COUNT` hardcoded to `1` may diverge from detailed per-IP exposure.  
  - `return_pointer` is trusted as-is (expected in this shim model, but no robustness checks).  
  - Unknown MMR registers only warn and return `0`, potentially skewing capability inference.
- **Study notes:** Profile fidelity lives in `../common/amdgpu_devices.c`; this file mainly routes ioctls and projects that static data to userspace.

### FILE: `sources/graphics/mesa/src/amd/drm-shim/amdgpu_noop_drm_shim.h`
- **Purpose:** Small public header exposing device-selection API for the noop AMDGPU shim.
- **Important symbols/configuration:** `void drm_shim_amdgpu_select_device(const char *gpu_id);` with C++ guards.
- **Dependencies:** None beyond standard C/C++ linkage compatibility.
- **Integration role:** Allows explicit profile selection from other compilation units/tests before full shim init, if needed.
- **Risks:** Minimal; single-function interface means behavior details remain implicit and tied to `.c` implementation.
- **Study notes:** Copyright year (2025) differs from the `.c` file (2023), indicating later header formalization.

### FILE: `sources/graphics/mesa/src/amd/drm-shim/meson.build`
- **Purpose:** Build definitions for AMD DRM shim artifacts.
- **Important symbols/configuration:**  
  - Shared libs: `libradeon_noop_drm_shim`, `libamdgpu_noop_drm_shim`.  
  - `libamdgpu_noop_drm_shim` explicitly compiles `../common/amdgpu_devices.c` into the shim.  
  - Tool executable: `amdgpu_dump_states` (`install: false`).  
  - Include dirs: `inc_include`, `inc_src`, `inc_amd`; deps: `dep_drm_shim`, `dep_libdrm`.
- **Dependencies:** Meson targets rely on drm-shim infrastructure and libdrm development headers/libs.
- **Integration role:** Connects source files into preloadable backends plus the one-off device-state dump helper used during profile generation.
- **Risks:** If `amdgpu_devices.c` format/schema changes, shim compile or runtime assumptions can break directly.
- **Study notes:** Visibility is hidden for some targets, suggesting intentional narrow exported symbol surface.

### FILE: `sources/graphics/mesa/src/amd/drm-shim/radeon_noop_drm_shim.c`
- **Purpose:** Minimal legacy Radeon DRM shim backend; emulates enough ioctls for userspace probing/allocation while stubbing execution.
- **Important symbols/configuration:**  
  - Defaults: `radeon_family = CHIP_RV515`, `device_id = 0x7140`.  
  - Env selection: `RADEON_GPU_ID` supports hex (`0x...`), PCI name, or family name via `radeon_pci_ids` table (from included PCI ID headers).  
  - Implemented behaviors: `DRM_RADEON_INFO`, `DRM_RADEON_GEM_INFO`, `DRM_RADEON_GEM_CREATE`, `DRM_RADEON_GEM_MMAP`; `GEM_USERPTR` intentionally `-EINVAL`.  
  - Sysfs/uevent overrides establish fake PCI/driver identity.
- **Dependencies:** Radeon DRM UAPI (`radeon_drm.h`), Mesa drm-shim BO/fd helpers, AMD family and PCI ID headers, Mesa logging/options.
- **Integration role:** Parallel to AMDGPU shim for older Radeon driver stacks (e.g., r300/r600 shader-db paths) activated by loader/env settings.
- **Risks:**  
  - Many info values are dummy constants (`1`, `0`), so behavior-dependent feature probing may get unrealistic signals.  
  - Unknown `RADEON_INFO` requests print to stderr and return generic failure, which may cause version-sensitive regressions.  
  - `radeon_family` is mostly static and only partially reflected in responses.
- **Study notes:** The table-driven `RADEON_GPU_ID` mapping is the key extension point; compare against loader expectations when adding/changing IDs.

