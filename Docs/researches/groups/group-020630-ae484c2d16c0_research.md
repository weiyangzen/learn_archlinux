## `sources/graphics/mesa/docs/relnotes/26.0.5.rst`
- **Purpose:** Stable-point release note for Mesa 26.0.5 (2026-04-15), documenting bug-fix-only delta from 26.0.4.
- **Important symbols/configuration:** Declares `OpenGL 4.6` and `Vulkan 1.4` baseline with driver-dependent reported versions; includes SHA256/SHA512 for `mesa-26.0.5.tar.xz`; no new features.
- **Dependencies:** Content spans many Mesa components (`nir`, `aco`, `radv`, `anv`, `panfrost/panvk`, `radeonsi`, `zink`, `pvr`, `llvmpipe`, etc.), implying cross-driver backports.
- **Integration role:** Serves as release-audit artifact for distro packagers and downstream maintainers validating fixed issues and commit provenance.
- **Risks:** Broad surface area in “fix-only” release can hide regressions; notable sensitivity in compiler/control-flow patches (`aco/lower_branches`, `nir` opts) and descriptor-limit changes (`maxFragmentCombinedOutputResources`).
- **Study notes:** Track recurring themes: descriptor-limit corrections, IR correctness, memory leaks/refcount leaks, and platform/CI housekeeping.

## `sources/graphics/mesa/docs/relnotes/26.0.6.rst`
- **Purpose:** Stable bug-fix release note for 26.0.6 (2026-04-29), superseding 26.0.5.
- **Important symbols/configuration:** Same API baseline statements (`GL 4.6`, `VK 1.4`), updated checksums, no features; explicit bug-fix callouts for `glcpp` token pasting and `nir` reassociation exactness.
- **Dependencies:** Heavy interaction among Vulkan drivers (`anv`, `radv`, `nvk`, `panvk`, `tu`), shader IR (`nir`, `spirv`), and legacy Gallium drivers (`r600`, `r300`, `crocus`).
- **Integration role:** Documents stable-branch cherry-picks and marks denominated picks (`.pick_status.json`) for release traceability.
- **Risks:** Fixes touch synchronization, barriers, and command submission paths (high regression potential); duplicate “do not enable extension without required feature” entries hint at subtle gating logic.
- **Study notes:** Compare with 26.0.5 for repeated hotspots: descriptor/resource limits, NIR interpolation handling, and queue/WSI correctness.

## `sources/graphics/mesa/docs/relnotes/26.0.7.rst`
- **Purpose:** Stable bug-fix note for 26.0.7 (2026-05-14), increment over 26.0.6.
- **Important symbols/configuration:** API baseline unchanged; checksums provided; “Bug fixes: None” despite nontrivial change list.
- **Dependencies:** Contains LLVM 22 adaptation (`gallivm`), Turnip/Freedreno (`tu`, `ir3`), PVR query/render-pass logic, RADV/NVK fixes, and Xlib/WSI patches.
- **Integration role:** Captures late stabilization and toolchain-compatibility maintenance before/alongside 26.1 line activity.
- **Risks:** “No bug fixes” header may understate behavioral impact; low-level fixes in command invalidation/cache control and deferred clears can be correctness-critical.
- **Study notes:** Flag contradiction between empty bug-fix section and substantive patchset as documentation-quality risk for downstream triage.

## `sources/graphics/mesa/docs/relnotes/26.1.0.rst`
- **Purpose:** Development release note for 26.1.0 (2026-05-06), not positioned as stability-targeted.
- **Important symbols/configuration:** Large new-feature set across GL/VK/CL; notable knobs include `RADV_EXPERIMENTAL=heap`, many new `VK_EXT/*` enables, and static C++ runtime note for `rusticl`.
- **Dependencies:** Massive cross-subsystem integration: compiler stack (`nir`, `spirv`, `aco`, `brw`, `nak`), drivers (`radv`, `anv`, `nvk`, `panvk`, `pvr`, `tu`, `v3dv`, `zink`, `llvmpipe/lavapipe`), WSI/runtime, CI infra.
- **Integration role:** Primary changelog for the 26.1 branchpoint and capability expansion; also records extensive bug tracker closure list and architectural refactors.
- **Risks:** Extremely high churn and subsystem breadth; feature gating/envvar dependencies and backend-specific paths increase regression/debug complexity.
- **Study notes:** Best read by themes (descriptor heaps, WSI/present timing, IR math-control correctness, driver-specific feature bring-up) rather than commit-by-commit.

## `sources/graphics/mesa/docs/relnotes/26.1.1.rst`
- **Purpose:** First bug-fix release for 26.1.x (2026-05-19), stabilizing 26.1.0.
- **Important symbols/configuration:** No new features; checksum update; keeps `GL 4.6`/`VK 1.4` framing.
- **Dependencies:** Focused follow-up fixes in `anv`, `radv`, `nvk`, `pvr`, `tu`, `llvmpipe`, `pan`, `spirv/nir`, and build/toolchain compatibility.
- **Integration role:** Acts as immediate hardening pass after major dev release; good signal for “known sharp edges” in 26.1.0.
- **Risks:** Short-cycle fixes suggest unresolved edge cases in shader math controls, explicit layouts, and synchronization/timeline behavior.
- **Study notes:** Diff this file directly against 26.1.0 bug list to identify which regressions were addressed quickly vs. deferred.

## `sources/graphics/mesa/docs/relnotes/6.4`
- **Purpose:** Legacy plain-text release note for Mesa 6.4 (2005-10-24), emphasizing release model and packaging transition.
- **Important symbols/configuration:** States even/odd versioning policy; notes GLUT split into separate tarball; driver status table centered on `OpenGL 1.5`.
- **Dependencies:** Mentions old driver families and migration need to new `gl_renderbuffer / gl_framebuffer` infra from 6.3.
- **Integration role:** Historical context document describing ecosystem transition (packaging and framebuffer architecture).
- **Risks:** Plain-text format and sparse detail can diverge from richer `.rst` counterparts.
- **Study notes:** Useful for historical migration analysis, not authoritative for modern feature/support expectations.

## `sources/graphics/mesa/docs/relnotes/6.4.1.rst`
- **Purpose:** Stable bug-fix note for Mesa 6.4.1 (dated 2006-11-29).
- **Important symbols/configuration:** Uses MD5 checksums for `MesaLib`, `MesaDemos`, `MesaGLUT` artifacts; includes driver status matrix.
- **Dependencies:** Fixes touch TNL, program parsing, GL state stack behavior, OSMesa packaging, portability/build headers.
- **Integration role:** Snapshot of post-6.4 maintenance with explicit bug IDs and legacy API behavior fixes.
- **Risks:** Date sequencing vs 6.4.2 file is inconsistent (6.4.1 appears later than 6.4.2 chronologically), which can confuse timeline reconstruction.
- **Study notes:** Good source for historically recurring classes: parser robustness, state restore correctness, and platform portability.

## `sources/graphics/mesa/docs/relnotes/6.4.2.rst`
- **Purpose:** Stable bug-fix release note for 6.4.2 (dated 2006-02-02).
- **Important symbols/configuration:** MD5 checksums plus two “new features” (`OSMesaColorClamp`, `wglGetExtensionStringARB`) and GLUT tarball packaging reminder.
- **Dependencies:** Includes Windows build fixes, install script/header packaging fixes, and TNL crash fix.
- **Integration role:** Minor maintenance + small API additions in late 6.4 era.
- **Risks:** Date appears earlier than 6.4.1 despite higher patch version, indicating possible documentation/date inconsistency.
- **Study notes:** When building release chronology, verify tags/branch history rather than relying only on note dates.

## `sources/graphics/mesa/docs/relnotes/6.4.rst`
- **Purpose:** Structured `.rst` release note for Mesa 6.4, overlapping the legacy plain-text `6.4` file with more detail.
- **Important symbols/configuration:** MD5 checksums for three tarballs (`Library`, `Demos`, `GLUT`), “New/Changes/Bug fixes” sections, and legacy driver status table.
- **Dependencies:** Bug list spans GLX, FBO/renderbuffer paths, sampling, fragment programs, and packaging.
- **Integration role:** Likely canonicalized historical note for doc tooling that expects reStructuredText.
- **Risks:** Coexistence with plain-text `6.4` can cause duplicate/competing references; verify which file is consumed by docs build.
- **Study notes:** Prefer this `.rst` for machine processing and citation; use plain-text `6.4` only for historical comparison.
