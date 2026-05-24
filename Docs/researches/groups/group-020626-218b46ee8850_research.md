## FILE: `sources/graphics/mesa/docs/relnotes/25.0.0.rst`

**Purpose**
- Baseline release note for the 25.0 branch start (`2025-02-19`), documenting a development release with major feature landing plus known regressions/fixes.

**Important symbols/configuration**
- Release identity: `Mesa 25.0.0`.
- Integrity fields: `SHA256` and `SHA512` for `mesa-25.0.0.tar.xz`.
- API claims:
  - OpenGL `4.6` (context/driver dependent).
  - Vulkan `1.4` (driver dependent).
- Feature highlights include:
  - `Vulkan 1.4` on `radv/gfx8+`.
  - Broad `panvk` extension enablement.
  - Initial `GFX12 (RDNA4)` support on RADV.
- Massive `Changes` section (large contributor/changelog index), indicating very high subsystem churn.

**Dependencies**
- Depends on Mesa driver landscape (radv/anv/nvk/panvk/radeonsi/etc.) and Vulkan/OpenGL capability tables.
- Documentation pipeline dependency: reStructuredText/Sphinx-style docs and release packaging workflow.

**Integration role**
- Canonical reference for distro packagers, QA, and users to map 25.0.0 behavior, features, and known issues.
- Serves as historical anchor for subsequent 25.0.x bugfix notes.

**Risks**
- Very large bug/change lists can hide priority/severity signal.
- “Development release” warning implies stability risk if used as production baseline.
- Feature claims are conditional by driver/hardware; easy to misread as universal support.

**Study notes**
- Treat this file as the branch “state snapshot”; use it to contextualize all later 25.0.x regressions/fixes.
- Focus review on radv/panvk/nir/radeonsi paths due to high change density.

---

## FILE: `sources/graphics/mesa/docs/relnotes/25.0.1.rst`

**Purpose**
- First stabilization release for 25.0 (`2025-03-05`), strictly bugfix-oriented.

**Important symbols/configuration**
- Release identity/checksums: `25.0.1` + tarball hashes.
- `New features: None`.
- Bugfix focus areas:
  - Zink/Kopper Wayland race.
  - GLmatrix alignment issue.
  - RADV/ACO regression hang.
  - Lavapipe mesh-position crash.

**Dependencies**
- Cross-driver fixes touching Zink, RADV, ANV/BRW, Panfrost/PanVK, Rusticl, Venus.
- Continues same OpenGL/Vulkan version disclaimer model.

**Integration role**
- Patch-level corrective step after 25.0.0 feature surge; important for downstream maintainers deciding whether to skip 25.0.0.

**Risks**
- Small patch count vs broad subsystem spread means lingering edge regressions are plausible.
- No new features, so value is reliability only; consumers may underestimate required upgrade urgency.

**Study notes**
- Compare against 25.0.0 bug list to see which early regressions were triaged quickly (especially RADV/Zink/Wayland).

---

## FILE: `sources/graphics/mesa/docs/relnotes/25.0.2.rst`

**Purpose**
- Second bugfix rollup (`2025-03-20`) addressing post-25.0.1 regressions.

**Important symbols/configuration**
- `New features: None`; new tarball hashes.
- Notable bug themes:
  - RADV VRAM reporting/usage regressions.
  - Browser flicker with `Zink+NVK`/nouveau paths.
  - Vulkan conformance version reporting issue.
  - Video/deinterlace stability items.

**Dependencies**
- Heavy AMD/RADV/RadeonSI impact; also NVK/Zink, v3dv, etnaviv, rusticl, venus.
- Includes doc/process update: Clover deprecation notice in Meson context.

**Integration role**
- Important corrective release for memory reporting and display correctness; relevant to desktop/browser workloads, not just games.

**Risks**
- VRAM/accounting bugs can cause cascading perf/stability problems beyond reported titles.
- Mixed graphics+video fixes suggest broad runtime test coverage is still needed after upgrade.

**Study notes**
- Track this as the release where VRAM/conformance metadata correctness became a central hotfix topic.

---

## FILE: `sources/graphics/mesa/docs/relnotes/25.0.3.rst`

**Purpose**
- Third bugfix release (`2025-04-02`) targeting GPU hangs, OpenGL regressions, and Intel/AMD game-specific issues.

**Important symbols/configuration**
- `New features: None`; updated checksums.
- Bugfix highlights:
  - Multiple RDNA3/780M hang/crash reports.
  - ANV visual/correctness regressions.
  - `glBindVertexBuffer`/ID-reuse regression class.
  - VA-API encode regression mention.

**Dependencies**
- Fixes distributed across RADV/RadeonSI, ANV/BRW, TU/Freedreno, llvmpipe, PanVK/Panfrost, core Mesa object lifecycle paths.

**Integration role**
- Stabilizes core runtime correctness (object reuse/races) plus high-visibility game/app issues.

**Risks**
- Core object lifecycle/race fixes imply potential hard-to-reproduce threading defects may remain nearby.
- Game-specific fixes may rely on workaround behavior that needs monitoring in future updates.

**Study notes**
- This release is useful for studying how low-level core Mesa fixes and per-title driver workarounds co-evolve.

---

## FILE: `sources/graphics/mesa/docs/relnotes/25.0.4.rst`

**Purpose**
- Fourth bugfix release (`2025-04-17`) with continued regression cleanup and additional conformance/correctness adjustments.

**Important symbols/configuration**
- `New features: None`; new hashes.
- Includes confidential issue placeholders (`#12324`, `#12946`), plus:
  - RADV varying optimization assertion failure.
  - WSI swapchain memory leak.
  - BRW Xe2 CTS regressions.
  - ANV/BMG launch/rendering issues.

**Dependencies**
- Broad: RADV/ACO, ANV/BRW, PanVK/Panfrost, TU, Zink, WSI, GLSL/NIR layers.
- Documentation side includes conformance/status updates (PanVK v10 claim).

**Integration role**
- Mid-cycle hardening release with both public and private issue intake represented.

**Risks**
- Confidential issue entries reduce external diagnosability.
- Assertion/memory-leak fixes in core render/WSI paths indicate potential high-impact failure modes pre-fix.

**Study notes**
- Watch interplay between `nir_opt_varyings` fixes and RADV-specific follow-ups; this pattern repeats in branch stabilization.

---

## FILE: `sources/graphics/mesa/docs/relnotes/25.0.5.rst`

**Purpose**
- Fifth bugfix release (`2025-04-30`) focused on late-cycle stability/perf regressions, especially AMD sleep/wake and rendering correctness.

**Important symbols/configuration**
- `New features: None`; updated SHA fields.
- Bugfix themes:
  - RADV VRS quality/artifact issues.
  - Sleep/resume Vulkan hangs/timeouts on `RX 9070 / 9070 XT`.
  - RDNA3 game hangs/resets.
  - Rusticl/clinfo and RadeonSI/UAF-adjacent fixes.

**Dependencies**
- Mostly RADV/RadeonSI/ACO heavy, with TU/Freedreno, PanVK/Panfrost, Intel BLT MOCS, Venus, V3D updates.

**Integration role**
- Late stabilization checkpoint before further branch maintenance; particularly relevant for modern AMD GPU deployments and compositor/game reliability.

**Risks**
- Power-state and post-resume bugs are system-level and often environment-sensitive; downstream verification on suspend/resume paths is critical.
- VRS and compression toggles can involve perf-vs-correctness tradeoffs.

**Study notes**
- Use 25.0.5 as the “maturity” point of early 25.0 branch stabilization; compare with 25.0.0 to evaluate churn-to-stability trajectory.
