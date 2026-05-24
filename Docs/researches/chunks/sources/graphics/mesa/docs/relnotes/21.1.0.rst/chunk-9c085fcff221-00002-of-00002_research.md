## File: `sources/graphics/mesa/docs/relnotes/21.1.0.rst` (chunk `00002/00002`)

- **Purpose**: This chunk is the back half of Mesa 21.1.0 release notes, listing contributor-by-contributor commit summaries. It is documentation, not executable code, and serves as a change ledger across drivers, compiler layers, frontends, and CI.

- **Important symbols/configuration surfaced in this chunk**:
  - API/extension constants and protocol flags: `GL_SR8_EXT`, `GL_SRG8_EXT`, `EGL_WL_bind_wayland_display`, `VA_EXPORT_SURFACE_COMPOSED_LAYERS`.
  - Runtime/env/cache knobs: `mesa_glthread` app toggles (Valheim/CSGO), `MESA_DISK_CACHE_READ_ONLY_FOZ_DBS`, single-file disk cache mode.
  - GPU-family/platform qualifiers: `GFX6-7`, `GFX9`, Polaris+, Android, Wayland/DRM render nodes.
  - Subsystems repeatedly touched: `radv`, `aco`, `ac/llvm`, `nir`, `anv`, `iris`, `lima`, `virgl`, `frontends/va`, `gbm`, `egl`.

- **Dependencies and cross-component links**:
  - Strong compiler-driver coupling: NIR intrinsic/lowering changes are paired with backend updates in both `aco` and `ac/llvm`.
  - Window-system stack coupling: `egl`/`gbm`/Wayland/DRM changes indicate display-path integration concerns.
  - Media path coupling: VA frontend changes interact with pipe/DRM format mappings and codec paths.
  - Build/test infra dependency: multiple `ci` and `gitlab` entries show release quality depends on container/job/test policy tuning.

- **Integration role in the repo**:
  - Acts as a release contract for downstream packagers and driver users: what changed, where regressions were fixed, and where behavior shifted.
  - Provides traceability from high-level release notes to detailed implementation commits by subsystem and author.

- **Risks/hotspots implied by the notes**:
  - Many entries are regression/crash/compilation fixes, suggesting prior instability in RADV, Android paths, and cache infrastructure.
  - Multiple reverts in CI and EGL areas indicate churn and possible behavior oscillation around device enumeration/render-node policy.
  - Large coordinated I/O lowering rewrite (`nir` + `ac` + `radv` + `aco`) is high-impact and likely sensitive to edge cases.

- **Study notes**:
  - Treat this as an index: prioritize follow-up on high-volume/high-impact clusters (`Timur Kristóf` RADV/NIR/ACO series, `Timothy Arceri` disk cache/GLSL series, `Tony Wasserka` ACO RA/isel fixes).
  - Since this is chunk `00002/00002`, some opening context is missing (the first line starts mid-entry), so use chunk `00001` for full continuity and release framing.
