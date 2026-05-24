### `sources/graphics/mesa/docs/relnotes/20.0.0.rst`
- Purpose: Initial 20.0 development release note; establishes the feature baseline and a very large change log before stabilization.
- Important symbols/configuration: `OpenGL 4.6`, `Vulkan 1.2`, SHA256 tarball checksum, major extension enables (`GL_EXT_direct_state_access`, multiple `VK_AMD_*`, `VK_KHR_*`, `VK_INTEL_*`), and driver-facing knobs mentioned in commit subjects (`AMD_DEBUG`, `PAN_MESA_DEBUG`, driconf options like prefer `iris`).
- Dependencies/affected subsystems: Broad cross-stack touch points (`radeonsi`, `radv`, `anv`, `iris`, `i965`, `panfrost`, `freedreno/turnip`, `llvmpipe`, `zink`, `lima`, `etnaviv`, build/CI/meson, NIR/GLSL/SPIR-V).
- Integration role: Canonical release artifact for downstream packagers, QA triage, and feature/support claims for Mesa 20.0.0.
- Risks: Extremely large manual list increases risk of duplicates, typos, and mismatch between “new features” bullets and actual landed behavior per driver/hardware.
- Study notes: Treat this file as the reference “feature launch point”; compare all later `20.0.x` notes against it to map regressions and emergency reverts.

### `sources/graphics/mesa/docs/relnotes/20.0.1.rst`
- Purpose: First stabilization release after 20.0.0; strictly bug-fix oriented.
- Important symbols/configuration: Same API framing (`OpenGL 4.6`, `Vulkan 1.2`), SHA256 checksum, fixes around `GL_EXT_texture_norm16`, drisw shared-memory paths (`getImageShm2`), and i965/i915 format gating.
- Dependencies/affected subsystems: `v3d`, `i965`, `radeonsi`, `gallivm/nir`, `spirv`, `iris`, `anv`, `turnip`.
- Integration role: Short-cycle patch release documenting immediate regressions from `.0`.
- Risks: Sparse “Bug fixes” headline list may underrepresent breadth of fixes listed in “Changes,” so consumers should read both sections.
- Study notes: Good example of Mesa relnote structure where “New features” is intentionally empty but behavior changes still occur through bug fixes.

### `sources/graphics/mesa/docs/relnotes/20.0.2.rst`
- Purpose: Continued bug-fix release with Vulkan/GLSL regression cleanup.
- Important symbols/configuration: SHA256 checksum; notable fixes for descriptor indexing divergence (`amd/llvm`), GLSL parser crash handling, and relnote tooling corrections (`gen_release_notes` version/Vulkan reporting fixes).
- Dependencies/affected subsystems: `radv`, `radeonsi`, `amd/llvm`, `anv`, `iris`, `vulkan/wsi`, `glsl`, Meson/build scripts.
- Integration role: Stabilizes correctness after 20.0.1 and improves release-note generation accuracy.
- Risks: Presence of explicit reverts and tooling fixes indicates release-process fragility; generated metadata may have been wrong before this point.
- Study notes: Track this as a “regression containment” release, especially for Vulkan descriptor behavior and release-note script reliability.

### `sources/graphics/mesa/docs/relnotes/20.0.3.rst`
- Purpose: Bug-fix release focusing on RADV/ACO stability, SPIR-V correctness, and sync/race issues.
- Important symbols/configuration: SHA256 checksum; fixes include `vkCmdBindTransformFeedbackBuffersEXT` optional `pSizes`, `soft-fp64` NaN saturation behavior, and multithreaded `glWaitSync` hangs.
- Dependencies/affected subsystems: `radv`, `aco`, `intel/fs/gen12`, `anv`, `nir`, `glsl`, `u_queue`, `freedreno`.
- Integration role: Bridges frequent regressions in advanced shader/compiler/synchronization paths during early 20.0.x.
- Risks: High churn in compiler and synchronization code suggests elevated risk of follow-up regressions (confirmed by next emergency release).
- Study notes: Use as prelude to 20.0.4; the SPIR-V copy-object change here is the critical event.

### `sources/graphics/mesa/docs/relnotes/20.0.4.rst`
- Purpose: Emergency release dedicated to reverting a severe SPIR-V regression from 20.0.3.
- Important symbols/configuration: Single functional revert of `spirv: Implement OpCopyObject and OpCopyLogical as blind copies`; SHA256 checksum.
- Dependencies/affected subsystems: `spirv` frontend and all downstream drivers consuming translated NIR/SPIR-V flows.
- Integration role: Fast corrective release to restore functional baseline without additional churn.
- Risks: Emergency hotfix releases reduce blast radius but can leave adjacent issues unresolved until later point releases.
- Study notes: Critical marker in 20.0.x timeline; any SPIR-V behavior bisect around early April 2020 should include this revert boundary.

### `sources/graphics/mesa/docs/relnotes/20.0.5.rst`
- Purpose: Broader bug-fix release after emergency rollback, covering graphics correctness, build fixes, and driver stability.
- Important symbols/configuration: SHA256 checksum; recurring issues include i965 batch failures, RADV descriptor/timestamp bugs, V3D transform feedback, and RADV 8/16-bit storage enablement work for older GFX generations.
- Dependencies/affected subsystems: `radv`, `aco`, `ac/nir`, `anv`, `i965`, `iris`, `v3d`, `llvmpipe`, `draw`, GLVND/EGL/GLX loader paths, Meson/SCons.
- Integration role: Re-expands stabilization scope after 20.0.4 minimal revert.
- Risks: Many fixes are correctness-critical and touch memory/resource lifetime; regression potential remains high in state-tracker and Vulkan paths.
- Study notes: Good snapshot of cross-driver stabilization pressure; compare against 20.0.6/20.0.7 for repeated themes (viewport index, specialization constants, loader behavior).

### `sources/graphics/mesa/docs/relnotes/20.0.6.rst`
- Purpose: Bug-fix release with emphasis on subgroup/spec-constant correctness and Intel/RADV pipeline/state handling.
- Important symbols/configuration: SHA256 checksum; key fixes include `SpvOpConvertUToPtr` constant/null handling, specialization constant size handling across `anv/radv/turnip`, and Gen12 workgroup/thread limits in `anv`.
- Dependencies/affected subsystems: `anv`, `radv`, `turnip`, `spirv`, `nir`, `intel/devinfo`, `freedreno`, `radeonsi`, Meson/toolchain logic.
- Integration role: Tightens compiler-interface correctness where SPIR-V/NIR lowering inconsistencies could manifest as runtime crashes/misrenders.
- Risks: Multi-driver fixes to shared compiler paths can introduce subtle backend-specific regressions.
- Study notes: Treat as a key “type/size correctness” release for SPIR-V specialization and subgroup operations.

### `sources/graphics/mesa/docs/relnotes/20.0.7.rst`
- Purpose: Bug-fix release addressing Android/RADV regressions, dmabuf import issues, and compiler correctness.
- Important symbols/configuration: SHA256 checksum; notable changes include RADV Android Vulkan version cap to `1.1`, winsys tiling/WC import adjustments, and Intel FS coalescing bug fix with conditional modifiers.
- Dependencies/affected subsystems: `radv`, `winsys/amdgpu`, `radeonsi`, `iris`, `anv`, `i965`, `v3d`, `aco`, `nir`, Wayland dmabuf EGL path.
- Integration role: Stabilizes platform-specific behavior (Android + Wayland + imported buffers) while keeping 20.0 branch viable.
- Risks: Mixed functional and formatting (`retab`) commits in release stream can obscure review focus; platform-conditional behavior changes may be hard to validate broadly.
- Study notes: Useful for tracing Android policy differences and dmabuf interoperability fixes in mid-2020 Mesa.

### `sources/graphics/mesa/docs/relnotes/20.0.8.rst`
- Purpose: Bug-fix release with one new Vulkan extension exposure and multiple regression/perf fixes.
- Important symbols/configuration: New feature `VK_GOOGLE_user_type` (implemented as no-op in `spirv/radv/anv`), SHA256 checksum, and RADV mitigation defaults (`zerovram` path enabled for Doom Eternal/VKD3D games).
- Dependencies/affected subsystems: `radv`, `anv`, `nir`, `glsl`, `iris/i965`, `freedreno`, `zink`, `etnaviv`, build/test tooling.
- Integration role: Late 20.0 branch hardening with targeted extension parity and practical game-specific stability workarounds.
- Risks: “No-op extension support” can satisfy capability checks without delivering semantic utility; game-specific mitigations may mask underlying memory-init problems.
- Study notes: End-of-sequence release showing transition from pure defect repair to compatibility signaling and pragmatic runtime workarounds.
