## `sources/graphics/mesa/docs/relnotes/11.0.0.rst`
- **Purpose:** Initial 11.0 development release note; baseline for Mesa 11.x (OpenGL 4.1-capable depending on driver).
- **Important symbols/config:** Repeated version-report caveat (`glGetString/glGetIntegerv`), core-profile-only 4.1 exposure, SHA256 tarball checksums, very large feature list by driver (radeonsi/nvc0/freedreno/i965/etc.).
- **Dependencies:** Driver capability matrix, EGL/GLX extension availability, freedesktop bug tracker links.
- **Integration role:** Canonical changelog anchor for downstream packagers and QA to map regressions/features.
- **Risks:** Huge bug list is explicitly incomplete; feature interpretation can be wrong if driver-specific conditions are ignored.
- **Study notes:** Treat as “capability jump + regression-heavy dev release”; cross-check bug IDs for subsystems touched (NIR, i965, nouveau, radeonsi, build).

## `sources/graphics/mesa/docs/relnotes/11.0.1.rst`
- **Purpose:** First 11.0 bugfix release.
- **Important symbols/config:** “New features: None”; keeps OpenGL 4.1 caveat text; includes contributor-wise change breakdown.
- **Dependencies:** Stable-branch cherry-picks across `mesa`, `i965`, `nir`, `nv50/nvc0`, `st`, `gbm`, `configure`.
- **Integration role:** Maps early 11.0 regressions to concrete fixes for distro update decisions.
- **Risks:** Incomplete bug list; broad subsystem spread implies potential cross-component side effects.
- **Study notes:** Good file for learning stable cadence format: bug list + per-author patch digest.

## `sources/graphics/mesa/docs/relnotes/11.0.2.rst`
- **Purpose:** Rapid follow-up bugfix release for 11.0.1 regressions.
- **Important symbols/config:** No new features; fixes include texture format/type validation ordering and i965 ATTR handling.
- **Dependencies:** Core validation paths (`glTexImage*`), GLSL limits (`gl_MaxTess*AtomicCounters`), docs versioning.
- **Integration role:** Tightens API validation behavior correctness.
- **Risks:** Validation logic changes can alter app-visible errors unexpectedly.
- **Study notes:** Compare with 11.0.1/11.0.3 for repeated validation/theme fixes.

## `sources/graphics/mesa/docs/relnotes/11.0.3.rst`
- **Purpose:** 11.0 bugfix with broad robustness work.
- **Important symbols/config:** Emphasis on allocation-failure handling (many radeonsi/gallium fixes), meta/blit paths, nouveau fence/buffer lifetime handling.
- **Dependencies:** Driver memory management, shader compile/upload paths, EGL/GLX sync handling.
- **Integration role:** Hardens runtime behavior under OOM and synchronization edge cases.
- **Risks:** Heavy defensive-path edits can mask or shift failures if not tested across drivers.
- **Study notes:** Key release for robustness engineering patterns in Gallium-era Mesa.

## `sources/graphics/mesa/docs/relnotes/11.0.4.rst`
- **Purpose:** Continued 11.0 stabilization.
- **Important symbols/config:** GLSL constant-expression and initializer semantics adjustments, i965 image-unit validation cleanup, Android/OpenBSD/DragonFly build portability touches.
- **Dependencies:** GLSL parser/linker behavior, image validation internals, platform-specific build glue.
- **Integration role:** Improves spec conformance and portability simultaneously.
- **Risks:** Shader-compiler semantic tweaks can regress old shaders subtly.
- **Study notes:** Useful for tracing GLSL ES constant-expression tightening history.

## `sources/graphics/mesa/docs/relnotes/11.0.5.rst`
- **Purpose:** Bugfix release with notable Stoney enablement and NIR metadata correctness work.
- **Important symbols/config:** Stoney ASIC IDs/defs, NIR metadata invalidation fixes, OSMesa Windows export fixes.
- **Dependencies:** radeonsi hardware tables, NIR pass correctness contracts, gallivm CPU feature mapping.
- **Integration role:** Extends hardware coverage while reducing optimizer-state corruption risk.
- **Risks:** ASIC bring-up patches often need follow-on fixes (seen in subsequent releases).
- **Study notes:** Track Stoney patch chain through 11.0.6/11.0.8.

## `sources/graphics/mesa/docs/relnotes/11.0.6.rst`
- **Purpose:** 11.0 bugfix focused on geometry, page-size assumptions, and video decode correctness.
- **Important symbols/config:** CPU page-size fix (`4096` hardcode removal), copyimage block-size rules, VC-1 decode patches.
- **Dependencies:** winsys/radeon memory assumptions, st/vaapi/uvd paths, r600/r200 blit correctness.
- **Integration role:** Better portability to non-4K-page systems; media pipeline reliability.
- **Risks:** Low-level memory/alignment changes can produce architecture-specific regressions.
- **Study notes:** Important if researching “large-page platform” failures.

## `sources/graphics/mesa/docs/relnotes/11.0.7.rst`
- **Purpose:** Later 11.0 bugfix release, heavy meta-DSA refactoring.
- **Important symbols/config:** Extensive transition to DSA/internal buffer APIs in meta paths; many `nvc0/nv50` IR and state fixes.
- **Dependencies:** meta framework, i965 fast-clear, buffer object namespace behavior.
- **Integration role:** Reduces API state pollution from meta operations and improves internal correctness.
- **Risks:** Large internal refactors in stable branches can destabilize unusual app paths.
- **Study notes:** Valuable for understanding Mesa’s gradual DSA-internalization strategy.

## `sources/graphics/mesa/docs/relnotes/11.0.8.rst`
- **Purpose:** Fast-turn bugfix release with reversions plus broad driver fixes.
- **Important symbols/config:** Multiple i965 UBO-related reverts; assembler feature-test fixes; extensive nouveau/freedreno/radeonsi updates.
- **Dependencies:** build system feature detection (`SSE4.1`), shader IR backends, texture/state logic.
- **Integration role:** Corrects regressions introduced by prior optimization/cleanup changes.
- **Risks:** Revert-heavy release can re-open older bugs while fixing newer ones.
- **Study notes:** Good case study of stable-branch triage under pressure.

## `sources/graphics/mesa/docs/relnotes/11.0.9.rst`
- **Purpose:** Final 11.0.x bugfix snapshot here.
- **Important symbols/config:** EGL colorspace config exposure fix, buffer-object deletion API externalization and reuse, i915 context flags.
- **Dependencies:** EGL/DRI2 config advertisement, buffer object lifecycle across multiple drivers.
- **Integration role:** Consolidates late-cycle correctness and leak/crash fixes.
- **Risks:** Shared lifecycle helper adoption can cause multi-driver regressions if assumptions differ.
- **Study notes:** Track `_mesa_delete_buffer_object` propagation across branches.

## `sources/graphics/mesa/docs/relnotes/11.1.0.rst`
- **Purpose:** New 11.1 development release with major capability expansion.
- **Important symbols/config:** New features across freedreno, i965, virgl introduction, OpenGL 3.3 VMware guest, GLES KHR debug, 16x MSAA on gen9+.
- **Dependencies:** Driver-specific extension enablement, virtualization stack (`virgl` + virtio-gpu), EGL software-driver capabilities.
- **Integration role:** Feature growth milestone between 11.0 and 11.1 stable series.
- **Risks:** Large feature delta + long bug list means higher regression exposure.
- **Study notes:** Key for “when did feature X first appear on driver Y” mapping.

## `sources/graphics/mesa/docs/relnotes/11.1.1.rst`
- **Purpose:** First 11.1 bugfix release.
- **Important symbols/config:** No new features; many backports from 11.0.8-era fixes (NIR/GLSL/nouveau/i965).
- **Dependencies:** Same core stack as late 11.0 stable: shader compilers, driver state tracking, configure checks.
- **Integration role:** Stabilizes 11.1.0 feature additions.
- **Risks:** Mixed backports from parallel branches may diverge subtly.
- **Study notes:** Compare against 11.0.8 for near-duplicate fixes.

## `sources/graphics/mesa/docs/relnotes/11.1.2.rst`
- **Purpose:** 11.1 bugfix with subroutine and mipmap-state correctness focus.
- **Important symbols/config:** Subroutine segfault fixes, meta mipmap state restoration, SCons DRM conditionality for Windows builds.
- **Dependencies:** GLSL subroutine lowering/linking, meta texture parameter paths, platform build tooling.
- **Integration role:** Improves API stability for advanced GLSL features and cross-platform builds.
- **Risks:** Subroutine/linker fixes affect shader program link behavior materially.
- **Study notes:** Good source for historical GLSL subroutine bug context.

## `sources/graphics/mesa/docs/relnotes/11.1.3.rst`
- **Purpose:** Larger 11.1 bugfix release with broad cross-driver maintenance.
- **Important symbols/config:** Many nouveau IR/state fixes, i965 analysis invalidation, endian handling on r600/radeonsi, Android build stream.
- **Dependencies:** shader IR backends, texture/view/readpixels correctness, platform-specific build and ABI details.
- **Integration role:** Mid-cycle consolidation of correctness/perf/crash fixes.
- **Risks:** Very wide patch footprint; likely latent interactions.
- **Study notes:** Use for subsystem heatmap: nouveau and i965 dominate.

## `sources/graphics/mesa/docs/relnotes/11.1.4.rst`
- **Purpose:** Late 11.1 stabilization release.
- **Important symbols/config:** Robust context creation fixes, OSMesa proc lookup for mangled names, vc4 rendering and sample-mask recompilation fixes.
- **Dependencies:** EGL/DRI robustness attributes, glapi symbol lookup behavior, vc4 state recompilation.
- **Integration role:** Closes remaining crash paths before transition to later branches.
- **Risks:** Proc-address/mangling fixes can affect dynamic symbol consumers.
- **Study notes:** Contains practical ABI/loader edge-case fixes.

## `sources/graphics/mesa/docs/relnotes/11.2.0.rst`
- **Purpose:** New 11.2 development release with substantial feature growth.
- **Important symbols/config:** Adds ARB_compute_shader on i965, multiple ARB features on nvc0/freedreno/radeonsi, new `OSMesaCreateContextAttribs`.
- **Dependencies:** compiler stack (GLSL/NIR/TGSI), per-driver extension gating, OSMesa API surface.
- **Integration role:** Major capability bump within OpenGL 4.1-era core baseline.
- **Risks:** Massive bug list indicates high churn and broad regression vectors.
- **Study notes:** Useful transition point before Mesa 12’s OpenGL 4.3 jump.

## `sources/graphics/mesa/docs/relnotes/11.2.1.rst`
- **Purpose:** First 11.2 bugfix release.
- **Important symbols/config:** Small targeted fixes (st/mesa assertions/memleak, i965 textureSize, GLSL keyword handling before 430/310).
- **Dependencies:** st state handling, GLSL parser/version gates, i965 texture query semantics.
- **Integration role:** Quick corrective release for high-priority regressions.
- **Risks:** Limited scope but touches core query behavior.
- **Study notes:** Compare with 11.2.2 for shared backport set.

## `sources/graphics/mesa/docs/relnotes/11.2.2.rst`
- **Purpose:** Follow-up 11.2 bugfix with broader patch set.
- **Important symbols/config:** Repeats many 11.1.4-style fixes plus new i965 clear/codegen corrections, nouveau query buffer results, radeonsi stencil clear workaround.
- **Dependencies:** i965/gallium/nouveau/radeon subsystems, EGL/GLX context validity checks.
- **Integration role:** Stabilizes tail of 11.2 line before 12.0 cycle.
- **Risks:** Duplicate/backported changes across branches can drift.
- **Study notes:** Good for tracking cherry-pick propagation patterns.

## `sources/graphics/mesa/docs/relnotes/12.0.0.rst`
- **Purpose:** New major development release; OpenGL 4.3 baseline.
- **Important symbols/config:** Big feature jump (GL 4.3 on nvc0/radeonsi/i965 gen8+, GLES 3.1 on nvc0/radeonsi, many ARB/OES extensions).
- **Dependencies:** Significant compiler/runtime infrastructure maturity (image load/store, SSBO, robustness, compute paths).
- **Integration role:** Core milestone release for modern GL/Vulkan-era prep.
- **Risks:** Extremely large bug list; heavy chance of branch-specific regressions.
- **Study notes:** Start here for “Mesa 12 architectural inflection” analysis.

## `sources/graphics/mesa/docs/relnotes/12.0.1.rst`
- **Purpose:** Immediate bugfix for 12.0.0.
- **Important symbols/config:** Single listed bug fix (radeon build break), docs/version update.
- **Dependencies:** radeon build pipeline correctness.
- **Integration role:** Emergency stabilization patch level.
- **Risks:** Minimal release detail; possible undocumented minor fixes.
- **Study notes:** Includes wording typo (“fixes bugs found since 12.0.1”) worth noting as doc-quality risk.

## `sources/graphics/mesa/docs/relnotes/12.0.2.rst`
- **Purpose:** Substantial 12.0 bugfix wave.
- **Important symbols/config:** Extensive fixes across GLX/EGL, Vulkan ANV, radeonsi, i965, GLSL/GLCPP, freedreno, vc4.
- **Dependencies:** loader/GLVND, Vulkan symbol visibility and ABI handling, platform/build logic.
- **Integration role:** Converts 12.0 from initial release to practical stable base.
- **Risks:** Large heterogeneous patch set; API/ABI handling changes are high-impact.
- **Study notes:** Good release for examining early Vulkan driver hardening in Mesa.

## `sources/graphics/mesa/docs/relnotes/12.0.3.rst`
- **Purpose:** Small 12.0 corrective release.
- **Important symbols/config:** One listed bug; notable revert in i965 miptree HiZ calculation.
- **Dependencies:** i965 miptree depth logic.
- **Integration role:** Regression rollback release.
- **Risks:** Revert implies unresolved underlying fix path.
- **Study notes:** Track this revert through later i965 miptree commits.

## `sources/graphics/mesa/docs/relnotes/12.0.4.rst`
- **Purpose:** Larger 12.0 bugfix release with performance and Vulkan/EGL fixes.
- **Important symbols/config:** fixes for depth clamp, primitive restart, DRI3 back-buffer handling perf regression, Vulkan specialization and EGL pbuffer behavior.
- **Dependencies:** loader/dri3, radeonsi/radeon winsys, vulkan/wsi/anv/radv, EGL config handling.
- **Integration role:** Stabilizes mixed GL + Vulkan workloads on 12.0 line.
- **Risks:** Performance-oriented changes can regress corner cases.
- **Study notes:** DRI3 overhaul bug references are key for compositor/X11 perf investigations.

## `sources/graphics/mesa/docs/relnotes/12.0.5.rst`
- **Purpose:** 12.0 bugfix with GPU hang and Vulkan ICD metadata corrections.
- **Important symbols/config:** GLVND dispatch fixes, dual-source blending/radeonsi blend-state hardening, ANV JSON field correction.
- **Dependencies:** GLX GLVND dispatch tables, Vulkan ICD schema correctness, blend pipeline programming.
- **Integration role:** Addresses correctness/compatibility for loaders and render output.
- **Risks:** Dispatch table changes are high-risk for symbol-routing regressions.
- **Study notes:** Useful if debugging mixed GLVND + legacy libGL issues.

## `sources/graphics/mesa/docs/relnotes/12.0.6.rst`
- **Purpose:** Final 12.0-series bugfix snapshot in this set.
- **Important symbols/config:** i965 shareable depth/aux surface restrictions, ANV/NIR/SPIR-V texture handling expansions, CE disable paths on SI/Carrizo/Stoney.
- **Dependencies:** intel miptree sharing rules, SPIR-V to NIR lowering, radeonsi sampler/CE behavior.
- **Integration role:** Bridges 12.x toward newer architectural assumptions in 13/17.
- **Risks:** Disabling engines/features for safety can trade correctness for perf.
- **Study notes:** Important for tracing SPIR-V capability maturation pre-17.0.

## `sources/graphics/mesa/docs/relnotes/13.0.0.rst`
- **Purpose:** New 13.0 development release; OpenGL 4.4 baseline.
- **Important symbols/config:** Adds GL ES 3.1/3.2 on i965 generations, many ARB/OES extensions for i965/radeonsi/nvc0.
- **Dependencies:** broader compiler and driver enablement across desktop+ES.
- **Integration role:** Major feature milestone before 17.0 jump.
- **Risks:** Very large bug list suggests high branch churn and backport pressure.
- **Study notes:** Note policy/config change: “Mesa no longer depends on libudev.”

## `sources/graphics/mesa/docs/relnotes/13.0.1.rst`
- **Purpose:** Early 13.0 bugfix.
- **Important symbols/config:** Mix of GLX, RADV, ANV, and radeonsi fixes; specVersion corrections for Vulkan extensions.
- **Dependencies:** Vulkan loader expectations, GLX dispatch behavior, shader lowering correctness.
- **Integration role:** Immediate hardening of 13.0.0 functionality.
- **Risks:** Vulkan extension/version mismatches can break app negotiation paths.
- **Study notes:** Useful for Vulkan ICD metadata/version debugging history.

## `sources/graphics/mesa/docs/relnotes/13.0.2.rst`
- **Purpose:** 13.0 bugfix with strong Vulkan WSI and GLSL parser focus.
- **Important symbols/config:** `#version 0` handling fix, empty info log length fix, FIFO/IMMEDIATE present mode and swapchain behavior fixes.
- **Dependencies:** Vulkan WSI X11/Wayland logic, GLSL preprocessor/parser, i965 compute/GS fixes.
- **Integration role:** Improves Vulkan conformance behavior and GLSL robustness.
- **Risks:** WSI synchronization/timeouts are sensitive and platform-dependent.
- **Study notes:** Reference file for early WSI correctness evolution.

## `sources/graphics/mesa/docs/relnotes/13.0.3.rst`
- **Purpose:** Bugfix release with EGL crash fixes and dual-src attachment caps.
- **Important symbols/config:** sets `maxFragmentDualSrcAttachments = 1` for ANV/RADV; EGL surface creation crash fixes.
- **Dependencies:** Vulkan limits reporting, EGL surface constructors, radeonsi workaround series.
- **Integration role:** Prevents capability over-reporting and associated crashes/hangs.
- **Risks:** Capability cap changes may affect app feature paths/perf assumptions.
- **Study notes:** Check this when investigating dual-source blending behavior in Vulkan apps.

## `sources/graphics/mesa/docs/relnotes/13.0.4.rst`
- **Purpose:** Broader 13.0 bugfix with EGL robustness and Vulkan loader interface updates.
- **Important symbols/config:** Vulkan loader interface v3 support, robust context error handling, shaderobj refcount race fixes.
- **Dependencies:** EGL config/surface validation, Vulkan ICD interface contract, i965 transform-feedback and pipeline state.
- **Integration role:** Strengthens threading/race behavior and loader compatibility.
- **Risks:** Interface-version changes can break old loaders or custom distributions.
- **Study notes:** Key for EGL robustness and Vulkan ICD transition tracking.

## `sources/graphics/mesa/docs/relnotes/13.0.5.rst`
- **Purpose:** Bugfix with heavy build-system and GLSL UBO/SSBO usage tracking updates.
- **Important symbols/config:** Numerous automake include-order fixes; GLSL linker improvements for block instance-array usage.
- **Dependencies:** build tooling reliability, linker stageref/accounting correctness.
- **Integration role:** Reduces build fragility and shader-link semantic errors.
- **Risks:** Build-system churn can impact downstream packaging scripts.
- **Study notes:** Good reference for historical include-order/builddir-vs-srcdir breakage.

## `sources/graphics/mesa/docs/relnotes/13.0.6.rst`
- **Purpose:** Late 13.0 bugfix, strong RADV/RADV-AC and memory-alignment safety focus.
- **Important symbols/config:** fixes around descriptor limits, HTILE handling, DMA/cache flush behavior, `ralloc` alignment fix.
- **Dependencies:** Vulkan command submission/cache management, allocator alignment guarantees, clover/powerpc build paths.
- **Integration role:** Final hardening before 17.0 stable trajectory.
- **Risks:** Cache/flush sequencing changes can introduce device-specific hangs.
- **Study notes:** Track reverted/adjusted flush patches in 17.0.2.

## `sources/graphics/mesa/docs/relnotes/17.0.0.rst`
- **Purpose:** New 17.0 development release; OpenGL 4.5 baseline.
- **Important symbols/config:** Haswell feature uplift (FP64, attrib64, shader precision, ES geometry/viewport/cubemap array), ANV Float64 support.
- **Dependencies:** i965 backend maturity, Vulkan ANV capability exposure, continued Gallium driver extension mapping.
- **Integration role:** Major API milestone and config-policy changes (`--with-sha1`, `--disable-shader-cache` removed; RADV build constraints listed).
- **Risks:** Huge bug list + removed options may disrupt legacy build environments.
- **Study notes:** Critical doc for tracking modern Mesa policy shifts and feature baselines.

## `sources/graphics/mesa/docs/relnotes/17.0.1.rst`
- **Purpose:** First 17.0 bugfix release.
- **Important symbols/config:** Backports many 13.0.6-style fixes (radv, gallivm, radeonsi tessellation, glsl UAF).
- **Dependencies:** Vulkan/radv command behavior, i965 sampler/blorp fixes, gallium threading/queue stability.
- **Integration role:** Stabilizes first 17.0 roll-out.
- **Risks:** Small listed bug set understates broad backported patch surface.
- **Study notes:** Compare with 13.0.6 to see cross-branch fix migration.

## `sources/graphics/mesa/docs/relnotes/17.0.2.rst`
- **Purpose:** Follow-up 17.0 bugfix.
- **Important symbols/config:** RADV flush/descriptor-set handling, ANV query/fast-clear behavior, `ralloc` alignment backport.
- **Dependencies:** Vulkan sync/cache behavior, NIR intrinsics updates, st/mesa compute-dispatch state.
- **Integration role:** Corrects regressions introduced by prior stability patches.
- **Risks:** Includes explicit revert of a RADV flush patch, signaling unsettled fix area.
- **Study notes:** Important for understanding evolving CP DMA/barrier strategy on RADV.

## `sources/graphics/mesa/docs/relnotes/17.0.3.rst`
- **Purpose:** 17.0 bugfix with targeted Vulkan and radeonsi corrections.
- **Important symbols/config:** RADV primitive restart fix, ANV query correctness and secondaries flush ordering, GL validation fix for multidraw primcount.
- **Dependencies:** Vulkan command buffer semantics, radeonsi PCI IDs and shader compile failure handling.
- **Integration role:** Tightens correctness in real-world game/benchmark scenarios.
- **Risks:** Small patch count but touches command execution ordering.
- **Study notes:** Good for debugging query/timestamp anomalies in ANV.

## `sources/graphics/mesa/docs/relnotes/17.0.4.rst`
- **Purpose:** 17.0 bugfix with memory leak, barrier, and state-corruption fixes.
- **Important symbols/config:** Next-release notice included; fixes include RADV transfer-write L2 invalidation, ANV cmd-buffer leak fix, i965 BLORP alignment/batch sizing updates.
- **Dependencies:** Vulkan cache coherency, BLORP vertex-buffer alignment, loader logging behavior.
- **Integration role:** Production stabilization before expected 17.0.5.
- **Risks:** Reverts noted (including memory-leak-related change), indicating ongoing patch churn.
- **Study notes:** Track this file alongside 17.0.3 for short-cycle regression management patterns.

### Cross-file study takeaway
- These `.rst` files act as **release governance artifacts**: capability gating, stable triage log, and packaging verification (SHA256).
- Repeated themes to track across versions: **NIR/GLSL correctness**, **driver-specific state/cache synchronization**, **EGL/GLX loader robustness**, and **Vulkan WSI/ABI maturation**.
- Known doc-quality risks include occasional typos/inconsistent wording (e.g., “fixes since same version”, spelling mistakes), so pair with git history when precision matters.
