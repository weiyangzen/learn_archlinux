# Research: sources/graphics/drm/tests/amdgpu/amdgpu_stress.c

Source group: `group-020534-72d847a8158c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/tests/amdgpu/.editorconfig`
- **Purpose**: Enforces consistent formatting for AMDGPU test sources in this directory.
- **Important configuration**:
  - Global: `utf-8`, tabs, `indent_size=8`, `tab_width=8`, final newline.
  - Override for `meson.build`: spaces with `indent_size=2`.
- **Dependencies**: EditorConfig-aware editors/IDE plugins.
- **Integration role**: Keeps C/test code style aligned with kernel/libdrm conventions while matching Meson file formatting norms.
- **Risks**: Mixed tab/space behavior if contributors lack EditorConfig support; possible formatting churn in reviews.
- **Study notes**: The `meson.build` override is intentional and should not be “fixed” to tabs.

### `sources/graphics/drm/tests/amdgpu/amdgpu_stress.c`
- **Purpose**: CLI stress utility for AMDGPU SDMA copy submission; allocates BOs in selected memory domains and repeatedly submits DMA IBs.
- **Important symbols/configuration**:
  - Limits: `MAX_CARDS_SUPPORTED=4`, `NUM_BUFFER_OBJECTS=1024`.
  - Packet builders: `SDMA_PACKET`, `SDMA_PACKET_SI`, opcodes for SI vs newer families.
  - Globals: `device_handle`, `context_handle`, `resources[]`, `virtual[]`, `num_buffers`, `pm4`.
  - CLI:
    - `-b v|g|vg size`: allocate BO in VRAM/GTT/both.
    - `-c from to size count`: submit copy IBs.
    - `parse_size()` supports `k/m/g` suffixes.
- **Dependencies**:
  - DRM + AMDGPU userspace stack: `drm.h`, `xf86drm*.h`, `amdgpu*.h`.
  - Linked APIs used: device discovery (`drmGetDevices2`), device init/context creation, BO alloc/VA map, CS submit/fence query.
- **Integration role**: Standalone test binary under libdrm AMDGPU tests; validates command submission path and provides coarse timing throughput (`clock_gettime` delta).
- **Risks / correctness concerns**:
  - No bounds check that `from`/`to` are `< num_buffers` before indexing `virtual[]`.
  - No PM4 capacity check when encoding commands into BO0-mapped `pm4` (possible overflow for large copy sizes).
  - Resource cleanup gaps on many error/success paths (BOs, VA handles, context/device, fd).
  - `drmFreeDevices()` is not called on the no-match return path in `amdgpu_open_device()`.
  - `count` parsed via `parse_size()` (supports size suffixes), which is unusual for loop count semantics.
  - BO index `0` is reserved for IB storage internally but user input can still reference it.
- **Study notes**:
  - Family-specific packet length handling (`bytes-1` for `>= AMDGPU_FAMILY_AI`) is a key hardware-generation detail.
  - `amdgpu_bo_list_create()` includes all allocated BOs for residency before submit; good place to inspect memory residency behavior.
  - Timing is total wall time for all submissions plus fence wait, not pure engine-only throughput.

### `sources/graphics/drm/tests/amdgpu/meson.build`
- **Purpose**: Build definition for the `amdgpu_stress` test executable.
- **Important symbols/configuration**:
  - Target: `executable('amdgpu_stress', 'amdgpu_stress.c', ...)`.
  - Dependencies: `dep_threads`, `dep_atomic_ops`.
  - Include dirs: root DRM includes plus `../../amdgpu`.
  - Link libs: `libdrm`, `libdrm_amdgpu`.
  - Install behavior gated by `with_install_tests`.
- **Dependencies**: Meson project-level vars (`dep_threads`, `inc_root`, `libdrm_*`, etc.) must be defined by parent build scripts.
- **Integration role**: Registers this utility into the broader libdrm test build/install pipeline.
- **Risks**:
  - Build relies on parent-scope variables; breakage if included from an unexpected Meson context.
- **Study notes**:
  - Minimal target wiring; most behavior is in shared project configuration rather than local Meson logic.

