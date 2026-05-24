## `sources/graphics/mesa/docs/relnotes/20.2.0.rst`

- **Purpose**: Primary release note for Mesa 20.2.0 (dated 2020-09-28), documenting a **development** release with major feature enablement plus a very large stabilization/backport set.
- **Important symbols/configuration**:
  - API framing repeated throughout Mesa notes: OpenGL 4.6 and Vulkan 1.2 are implemented, but actual exposed version is **driver/context dependent**.
  - Explicit runtime/config knobs called out:
    - `RADV` defaults to **ACO** backend.
    - `RADV_DEBUG=llvm` switches RADV back to LLVM backend.
  - Large extension surface: many `VK_EXT_*`, `VK_KHR_*`, and `GL_*` enables across `RADV`, `ANV`, `Iris`, `llvmpipe`, `nvc0/nir`, etc.
  - Release artifact integrity: SHA256 for `mesa-20.2.0.tar.xz`.
- **Dependencies & integration role**:
  - Depends on Mesa’s release-notes convention (RST layout, checksum block, new features, bug fixes, changes by author).
  - Integrates release communication across many subsystems: compiler stack (`nir`, `spirv`, `aco`, `llvm`), drivers (`radv`, `anv`, `iris`, `panfrost`, `freedreno`, etc.), CI/build (`meson`, GitLab CI), and tooling.
  - Serves as the baseline ledger for the full 20.2.x stable stream.
- **Risks / quality signals**:
  - Extremely large bug/regression list indicates high churn and broad hardware impact in initial 20.2.0.
  - Some duplicated entries and noisy issue text suggest manually aggregated backport history, not normalized data.
  - Feature availability can be misread if consumers ignore per-driver/per-context caveats.
- **Study notes**:
  - Treat this file as the “churn map” for 20.2: strongest hotspots are `RADV/ACO`, `NIR/SPIR-V`, Intel Vulkan, Panfrost/Freedreno, and CI/build portability.
  - Useful starting point for tracing regressions fixed in 20.2.1+.

---

## `sources/graphics/mesa/docs/relnotes/20.2.1.rst`

- **Purpose**: First stable bugfix point release (2020-10-14) after 20.2.0.
- **Important symbols/configuration**:
  - `New features: None` (pure stabilization release).
  - Same OpenGL/Vulkan per-driver caveat boilerplate and tarball SHA256.
  - Bug list emphasizes RADV corruption/device-lost issues, Intel subgroup GPU hangs, SPIR-V translation correctness, and build breakage (`omx/tizonia`).
- **Dependencies & integration role**:
  - Backport rollup from multiple subsystems; references `.pick_status.json` update cadence (release engineering workflow).
  - Keeps 20.2 branch consumable for distros while 20.3 development continues.
- **Risks**:
  - Even with small patch volume, includes high-severity faults (GPU hangs, wrong shader behavior).
  - Minor doc typo (`sh256`) shows low editorial risk but no functional impact.
- **Study notes**:
  - Compare against 20.2.0 bug list to identify which regressions were prioritized first (driver hangs/corruption over feature work).

---

## `sources/graphics/mesa/docs/relnotes/20.2.2.rst`

- **Purpose**: Second bugfix release (2020-11-06) for post-20.2.1 regressions.
- **Important symbols/configuration**:
  - `New features: None`; standard API caveat boilerplate + SHA256.
  - Bug list spans Intel ANV 3D blit failures, RADV/ACO rendering defects, Xwayland corruption, VAAPI behavior, and VC4 regression.
- **Dependencies & integration role**:
  - Continues branch stabilization across Vulkan (`anv`, `radv`), Gallium (`vc4`, `etnaviv`, `freedreno`, `virgl`), and frontend/video paths.
- **Risks**:
  - Duplicate bug entry (`anv ... 3d* failures` repeated) indicates manual curation artifacts.
  - WSI/display and descriptor-set fixes can have broad runtime effects despite small changelist.
- **Study notes**:
  - Good file for tracking cross-driver themes: descriptor binding correctness, blit semantics, and compositor/display interactions.

---

## `sources/graphics/mesa/docs/relnotes/20.2.3.rst`

- **Purpose**: Third bugfix release (2020-11-23), focused on correctness and regressions found in 20.2.2.
- **Important symbols/configuration**:
  - `New features: None`; standard OpenGL/Vulkan caveats + SHA256.
  - Bug fixes include parser/toolchain compatibility (`bison 3.6`), DMA-BUF + `iris` clear behavior, SPIR-V/NIR assertion issues, VMware/KDE corruption.
- **Dependencies & integration role**:
  - Mix of compiler/runtime fixes (`nir`, `spirv`, `intel/fs`) and driver interop fixes (`iris`, `anv`, `radv`, `freedreno`, `svga`).
- **Risks**:
  - Interop and memory-object paths are sensitive; fixes here imply prior synchronization/lifetime hazards.
- **Study notes**:
  - Useful for understanding Mesa’s “long tail” stabilization: not just GPU ISA, but parser/tooling, dmabuf import/export, and memory handling.

---

## `sources/graphics/mesa/docs/relnotes/20.2.4.rst`

- **Purpose**: Fourth bugfix release (2020-12-04), narrow regression-focused update.
- **Important symbols/configuration**:
  - `New features: None`; standard API caveats + SHA256.
  - Bug list is short: Blender viewport rendering on Navi and a `zink` regression.
- **Dependencies & integration role**:
  - Contains targeted fixes across `radeonsi`, `radv`, `zink`, `freedreno`, `etnaviv`, `llvmpipe`, and CI/release infra.
- **Risks**:
  - Small release scope but includes GPU hang-prevention (`radeonsi` WGP/NGG transition handling), so impact is potentially high on affected hardware.
- **Study notes**:
  - This release reads as a focused hotfix wave rather than broad cleanup.

---

## `sources/graphics/mesa/docs/relnotes/20.2.5.rst`

- **Purpose**: Fifth bugfix release (2020-12-16), substantial stabilization update.
- **Important symbols/configuration**:
  - `New features: None`; standard API caveats + SHA256.
  - Notable policy/config changes include:
    - `radv`: mark GFX10.3 non-conformant in this branch.
    - `radv`: disable `alphaToOne`.
    - Multiple dynamic-state/NGG/stride correctness fixes.
- **Dependencies & integration role**:
  - Broad backport set touching `radv`, `radeonsi`, `iris`, `aco`, `spirv`, `zink`, Android build, and CI templates.
- **Risks**:
  - Same-day follow-up by 20.2.6 indicates at least one urgent regression remained after release.
- **Study notes**:
  - Key file for branch risk management decisions (temporary feature disabling and conformance posture).

---

## `sources/graphics/mesa/docs/relnotes/20.2.6.rst`

- **Purpose**: Emergency bugfix release (also dated 2020-12-16) immediately after 20.2.5.
- **Important symbols/configuration**:
  - Declared as emergency release; `New features: None`, `Bug fixes: None` section text, but one concrete change is listed:
    - `aco/spill`: prevent incorrect DCE interaction with renamed rematerializable vars.
  - Includes SHA256 and standard API caveat boilerplate.
- **Dependencies & integration role**:
  - Minimal surgical patch release for compiler correctness in ACO register allocation/spilling path.
- **Risks**:
  - “Bug fixes: None” vs actual change can confuse downstream consumers doing automated release-note parsing.
- **Study notes**:
  - Treat as a micro-hotfix tag primarily for one ACO correctness regression, not a general maintenance bundle.
