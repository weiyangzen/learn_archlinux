## [sources/graphics/mesa/docs/relnotes/19.2.1.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.1.rst)
- **Purpose:** First 19.2.x stable bugfix release note; records post-19.2.0 fixes and release artifact checksum.
- **Important symbols/config:** OpenGL 4.5 + Vulkan 1.1 statements; `SHA256` tarball line; “New features: None”; large “Changes” contributor/cherry-pick list.
- **Dependencies:** Build stack visibility is strong (`meson`, `scons`, `libdrm`, `libXvMCW`, `glvnd`) plus driver subsystems (`radv`, `iris`, `anv`, `radeonsi`, `nouveau`, `v3d`).
- **Integration role:** Acts as stable-branch audit log tying user-facing bug IDs to exact backports and build-system behavior.
- **Risks:** Many fixes are build/packaging conditionals; distro maintainers can regress if local meson/scons/GLVND assumptions diverge.
- **Study notes:** Good snapshot of early 19.2 stabilization priorities: build correctness + AMD/Intel Vulkan correctness + NIR/GLSL safety fixes.

## [sources/graphics/mesa/docs/relnotes/19.2.2.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.2.rst)
- **Purpose:** Incremental bugfix notes for 19.2.1 → 19.2.2.
- **Important symbols/config:** Same API/version boilerplate; checksum line; bug list focused on game regressions and GLVND header conflicts.
- **Dependencies:** Heavy interactions across `radv`, `radeonsi`, `anv`, `iris`, `nir`, plus Solaris portability and meson header-install logic.
- **Integration role:** Tracks compatibility fixes (games/CTS/platform builds) and install-surface fixes (header/pkg-config ownership with GLVND).
- **Risks:** Header ownership and packaging fixes are easy to re-break during downstream merges.
- **Study notes:** This release is a portability + Vulkan stability pass, not feature work.

## [sources/graphics/mesa/docs/relnotes/19.2.3.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.3.rst)
- **Purpose:** Bugfix continuation with emphasis on regressions/crashes from 19.2.2.
- **Important symbols/config:** Bug list includes x86 `timespec` test failure, Firefox rendering trails, LTO-related `glLinkProgram` crash.
- **Dependencies:** Includes fixes in release tooling scripts (`bin/gen_release_notes.py`, `post_release.py`) and drivers (`radv`, `anv`, `iris`).
- **Integration role:** Couples runtime fixes with release-process script hardening.
- **Risks:** Script-level release-note automation bugs can misstate release metadata; runtime fixes include memory/resource leak paths.
- **Study notes:** Useful for understanding Mesa’s dual maintenance track: code + release infrastructure.

## [sources/graphics/mesa/docs/relnotes/19.2.4.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.4.rst)
- **Purpose:** Emergency micro-release for a critical 19.2.3 regression.
- **Important symbols/config:** Single bug focus (Dirt Rally menu rendering), single listed code change.
- **Dependencies:** Core Mesa framebuffer/state validation path.
- **Integration role:** Demonstrates rapid stable hotfix pattern with minimal churn.
- **Risks:** Narrow patch scope reduces risk, but emergency releases indicate fragile state ordering edge cases.
- **Study notes:** High-signal file for “critical regression response” workflow.

## [sources/graphics/mesa/docs/relnotes/19.2.5.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.5.rst)
- **Purpose:** Regular bugfix release after emergency patch.
- **Important symbols/config:** Bug list spans Intel shadow flicker, POWER/Xvnc segfault, Civ6 AMD startup issue.
- **Dependencies:** `llvmpipe`, `i965`, `anv`, `radeonsi`, `tgsi_to_nir`, `egl`, and shared-memory permission behavior (`shmget` mode change).
- **Integration role:** Stabilizes multi-arch runtime behavior and shader/driver cache correctness.
- **Risks:** Cross-arch/JIT fixes can have architecture-specific fallout (ppc64 code model, endianness-like assumptions).
- **Study notes:** Good checkpoint for platform breadth (x86/POWER/Windows/Linux).

## [sources/graphics/mesa/docs/relnotes/19.2.6.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.6.rst)
- **Purpose:** Very small follow-up bugfix release.
- **Important symbols/config:** Fixes `glesv2.pc` generation regression, samplerExternalOES `textureSize`, ppc64 endianness ifdef issue.
- **Dependencies:** Meson pkg-config generation logic, GLSL capability exposure, llvmpipe PPC conditionals.
- **Integration role:** Corrects packaging/API-surface regressions introduced late in 19.2.x.
- **Risks:** `.pc` generation regressions directly break downstream builds; API exposure mismatches break app expectations.
- **Study notes:** Highlights how small build-script regressions can force immediate stable cuts.

## [sources/graphics/mesa/docs/relnotes/19.2.7.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.7.rst)
- **Purpose:** Bugfix release with linker/regression and interpolation correctness fixes.
- **Important symbols/config:** Notable bug: `ld.lld` duplicate symbol; clipping/interpolation correctness; Intel kil regressions.
- **Dependencies:** `radv`, Gallium damage-region API, Intel FS optimization gating, meson linking for nine/vl.
- **Integration role:** Consolidates low-level correctness across shader pipelines and build/link integration.
- **Risks:** Compiler/linker regressions are toolchain-sensitive and may reappear under different distro toolchains.
- **Study notes:** Useful for investigating flat interpolation and primitive decomposition regressions.

## [sources/graphics/mesa/docs/relnotes/19.2.8.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.2.8.rst)
- **Purpose:** Final listed 19.2.x bugfix update in this set.
- **Important symbols/config:** Bug focus on `i965/iris` assert during context destroy with active query.
- **Dependencies:** Intel perf/query paths, ANV compute state, AMD HTILE tc-compat paths, Broadcom meson deps (`expat`, `zlib`).
- **Integration role:** Bridges stable branch into upcoming 19.3 by cleaning cross-driver lifecycle/assert issues.
- **Risks:** Query lifecycle bugs are often teardown-order sensitive and hard to test exhaustively.
- **Study notes:** Contains mixed runtime + build dependency corrections, signaling branch hardening completion.

## [sources/graphics/mesa/docs/relnotes/19.3.0.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.3.0.rst)
- **Purpose:** Major development release notes for 19.3.0; feature launch + giant change ledger.
- **Important symbols/config:** OpenGL **4.6** statement; extensive new features (SPIR-V for Intel GL, Vulkan extensions, ACO, Gen12/Tigerlake, Meson Windows support, scons deprecation scope); very large bug-fix backlog.
- **Dependencies:** Practically all Mesa subsystems: NIR/GLSL/SPIR-V, Gallium, Vulkan (`radv`,`anv`,`turnip`), Intel/AMD/Broadcom/Panfrost/Freedreno/Lima/Zink, build/CI (`meson`,`scons`,`gitlab-ci`,`appveyor`), LLVM/coroutines.
- **Integration role:** Canonical transition point from 19.2 stable into new architecture/features; aggregates many prior stable fixes and platform policy changes.
- **Risks:** Scale risk is high: broad feature surface + toolchain/build-system transitions + many reverts indicate churn.
- **Study notes:** Treat as a roadmap artifact, not just release summary; best used by subsystem (driver/compiler/build) rather than linearly.

## [sources/graphics/mesa/docs/relnotes/19.3.1.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.3.1.rst)
- **Purpose:** First 19.3.x bugfix release to stabilize 19.3.0.
- **Important symbols/config:** “New features: None”; fixes include active-query assert, sRGB visual exposure correctness, RADV secure compile portability.
- **Dependencies:** Intel visuals/DRI format (`__DRI_IMAGE_FORMAT_SXRGB8`), RADV secure compile on armhf/aarch64, ANV and AMD common fixes.
- **Integration role:** Immediate post-feature-release correction set for portability and advertised-capability accuracy.
- **Risks:** Secure compile path portability is sensitive to ABI/arch details.
- **Study notes:** Good minimal diff release for identifying first-wave regressions after 19.3.0.

## [sources/graphics/mesa/docs/relnotes/19.3.2.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.3.2.rst)
- **Purpose:** Broad bugfix release focused on game/VR correctness and driver robustness.
- **Important symbols/config:** Bug list includes SteamVR direct mode, Rocket League artifacts, Halo LOD issues, VAAPI/rate-control issues, sampled integer sample count behavior.
- **Dependencies:** `radv`, `radeonsi`, `anv`, Intel FS/vec4, ACO, GLSL/NIR/spirv translator, winsys/radeon.
- **Integration role:** Stabilizes user-visible Vulkan/OpenGL behavior across AMD/Intel-heavy workloads.
- **Risks:** Performance/correctness tradeoffs (e.g., disabling SDMA on gfx8) may impact throughput while fixing corruption.
- **Study notes:** Helpful for mapping game-title regressions to specific compiler/driver knobs.

## [sources/graphics/mesa/docs/relnotes/19.3.3.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.3.3.rst)
- **Purpose:** Follow-up bugfix release targeting compiler crashes, memory errors, and build issues (GCC 10).
- **Important symbols/config:** Includes double-free fix in `radv_alloc_memory`, ACO lower/CSSA fixes, softpin leak fix, sampler compareEnable correctness.
- **Dependencies:** ACO backend, RADV memory management, Freedreno DRM softpin path, ANV descriptor/query handling, meson wrap sourcing.
- **Integration role:** Moves branch from functional stability to memory-safety/build-future compatibility.
- **Risks:** Memory corruption and double-free classes imply high severity; requires careful backport hygiene.
- **Study notes:** High-value file for triaging “crash vs corruption vs build” classes in late stable lifecycle.

## [sources/graphics/mesa/docs/relnotes/19.3.4.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.3.4.rst)
- **Purpose:** Continued bugfix release with focus on hangs, query correctness, and format/surfaceless edge cases.
- **Important symbols/config:** Includes EXT_disjoint_timer_query API bits (`GetInteger64vEXT`, bit-query handling), OSMesa format correctness, big-endian regression revert.
- **Dependencies:** RADV/ACO/NIR, ANV query paths, OSMesa/st/mesa format plumbing, amdgpu winsys handle reuse, Vulkan overlay fixes.
- **Integration role:** Hardens low-level interop and synchronization behavior (fences, semaphores, KMS handle reuse).
- **Risks:** Cross-FD handle lifecycle bugs can leak or alias resources incorrectly; synchronization bugs can appear as intermittent hangs.
- **Study notes:** Strong file for studying resource ownership semantics in winsys + Vulkan integration layers.

## [sources/graphics/mesa/docs/relnotes/19.3.5.rst](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/docs/relnotes/19.3.5.rst)
- **Purpose:** Bugfix release with smaller scope, including V3D/i965/drisw issues.
- **Important symbols/config:** Contains EXT_texture_norm16 gating/toggle work, pbuffer swrast `getImage/putImage` support, several targeted reverts/fixes.
- **Dependencies:** `mesa/st` extension exposure toggles, i965 config generation, EGL swrast pbuffer paths, AC LLVM math fixes, Zink build macro cleanup.
- **Integration role:** Polishes extension advertisement correctness and software-rendering fallback behavior near end of 19.3.x line.
- **Risks:** Extension toggles can desync advertised vs actually supported formats if not kept coupled to format capability checks.
- **Study notes:** Good reference for “feature advertised but unusable” class of bugs and mitigation pattern (explicit capability toggles).
