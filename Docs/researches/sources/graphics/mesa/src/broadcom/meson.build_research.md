# Research: sources/graphics/mesa/src/broadcom/meson.build

Source group: `group-020810-b80fdc959ebf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/broadcom/.editorconfig`

**Purpose**
- Defines local C/C header formatting for Broadcom Mesa sources.

**Important symbols/configuration**
- Section: `[*.{c,h}]`
- `indent_style = space`
- `indent_size = 8`

**Dependencies**
- No code/build dependency; consumed by editors honoring `.editorconfig`.

**Integration role**
- Enforces consistent indentation style for Broadcom C code, reducing formatting drift in reviews.

**Risks**
- 8-space indent is atypical in many projects/editors; contributors with conflicting defaults may introduce noisy whitespace diffs.

**Study notes**
- Check whether top-level Mesa formatting guidance differs, and whether auto-format tooling in CI enforces/overrides this local rule.

---

### FILE: `sources/graphics/mesa/src/broadcom/meson.build`

**Purpose**
- Build orchestration for Mesa’s Broadcom backend components (V3D common libs, optional simulator, tools, perf/vulkan subtrees).

**Important symbols/configuration**
- `inc_broadcom = include_directories('.', 'cle')`
- `v3d_versions = ['42', '71']`: per-hardware-version static libs generated in loop.
- Optional dep gate:
  - `dep_v3d_hw = dependency('v3d_hw', required: false)`
  - `with_v3d_hw = dep_v3d_hw.found()`
  - `v3d_simulator_arg = '-DUSE_V3D_SIMULATOR=...'`
- Feature gates:
  - `with_gallium_v3d` / `with_broadcom_vk` -> include `compiler`, `qpu`.
  - `with_v3d_hw` -> include `simulator`.
  - `with_tools.contains('drm-shim')` -> include `drm-shim`.
  - `with_perfetto` and datasource checks -> include `ds`.
  - `with_broadcom_vk` -> include `vulkan`.
- Library construction:
  - `per_version_libs`: `broadcom-v42`, `broadcom-v71` static libs with `-DV3D_VERSION=<ver>`.
  - `libv3d_neon`: from `common/v3d_tiling.c`, always `-DV3D_BUILD_NEON`, plus `-mfpu=neon` only on ARM host.
  - `libbroadcom_v3d`: core static lib linking whole versioned libs and linking `libv3d_neon`; `build_by_default : false`.

**Dependencies**
- Internal dirs/subdirs: `cle`, `compiler`, `qpu`, `simulator`, `drm-shim`, `perfcntrs`, `ds`, `vulkan`.
- External deps/ideps used directly: `dep_valgrind`, `dep_thread`, `dep_libdrm`, `idep_nir_headers`, `idep_mesautil`, optional `v3d_hw`.

**Integration role**
- Central composition point for Broadcom-side static artifacts consumed by higher-level Mesa drivers (Gallium V3D and/or Broadcom Vulkan paths), with optional tooling/profiling/simulator branches.

**Risks**
- Feature-flag combinatorics can hide build breakage in rarely enabled paths (simulator, drm-shim, perfetto datasource).
- CPU-conditional NEON flags may be fragile across cross-compilation or nonstandard ARM toolchains.
- `build_by_default : false` on `libbroadcom_v3d` implies downstream targets must explicitly pull it; missing linkage can fail late.
- Version list (`42`, `71`) is hardcoded; adding new HW requires synchronized updates.

**Study notes**
- Trace where `v3d_libs` is populated (it starts empty here) to understand final `link_whole` contents.
- Identify consumers of `v3d_simulator_arg` to confirm simulator macro propagation.
- Review subdir `vulkan`/`compiler` meson files to map final driver binaries and link graph.

