## `sources/graphics/mesa/docs/relnotes/21.2.3.rst`
- Purpose: Patch release notes for Mesa 21.2.3 (2021-09-29), documenting bugfix-only changes since 21.2.2.
- Important symbols/configuration: OpenGL 4.6 and Vulkan 1.2 capability disclaimers; SHA256 tarball checksum; `New features: None`.
- Dependencies: Content depends on branch backport tracking (`.pick_status.json`) and per-driver subsystems (`radv`, `radeonsi`, `iris`, `panfrost`, `freedreno`, `svga`, `aco`, `nir`).
- Integration role: Release communication artifact tying issue reports to landed commits and maintainers for stable branch consumers.
- Risks: Duplicate bug entry appears (“Resident Evil Village shaders” listed twice), indicating possible release-note generation noise; users may misread duplicated severity.
- Study notes: Focus on early NGG/radv and panfrost format-fix trend; this file shows stable-branch triage cadence and cross-driver regression handling.

## `sources/graphics/mesa/docs/relnotes/21.2.4.rst`
- Purpose: Patch release notes for Mesa 21.2.4 (2021-10-14), bugfix-only follow-up to 21.2.3.
- Important symbols/configuration: Same OpenGL/Vulkan version-report caveats; SHA256 checksum; bug list highlights `radv`, `crocus`, `anv`.
- Dependencies: Strong dependency on Intel and AMD Vulkan/Gallium components plus CI/backport bookkeeping.
- Integration role: Documents fixes needed for distro stable updates and confirms no feature expansion in this point release.
- Risks: Minor formatting oddity (`docs" Add SHA256...`) suggests tooling/manual edit inconsistency.
- Study notes: Good reference for `crocus` maturation and Vulkan feature-advertisement correctness (`descriptorBindingUniformBufferUpdateAfterBind`).

## `sources/graphics/mesa/docs/relnotes/21.2.5.rst`
- Purpose: Patch release notes for Mesa 21.2.5 (2021-10-28), regression and game-fix oriented.
- Important symbols/configuration: NGG culling/invariant-geometry workarounds, OpenGL/Vulkan caveats, SHA256 checksum.
- Dependencies: Heavy interaction between `radv`/`radeonsi` and compiler stack (`aco`, `nir`, `spirv`), plus build-system (`meson`) and platform fixes.
- Integration role: Stabilizes 21.2.x around high-impact game regressions and Android/MSVC/build breakages.
- Risks: Workaround-heavy entries (`driconf`, driver-specific toggles) can accumulate tech debt and divergent behavior.
- Study notes: Track `radv_invariant_geom` path and NGG-related fixes across subsequent releases for root-cause progression.

## `sources/graphics/mesa/docs/relnotes/21.2.6.rst`
- Purpose: Patch release notes for Mesa 21.2.6 (2021-11-24), last 21.2.x fixes before/around 21.3 line.
- Important symbols/configuration: Same API disclaimers and checksum; bug list emphasizes NIR validation, Intel regressions, and game artifacts.
- Dependencies: Broad coverage across `ir3`, `llvmpipe`, `iris`, `radv`, `zink`, `anv`, `meson`, `util`.
- Integration role: Consolidates late-cycle stability fixes including compiler correctness and resource/cache handling.
- Risks: Numerous low-level compiler/memory fixes imply high regression sensitivity in shader pipelines and BO/cache logic.
- Study notes: Useful for studying transition pressure between stable branch maintenance and upcoming 21.3 feature work.

## `sources/graphics/mesa/docs/relnotes/21.3.0.rst`
- Purpose: Major development release notes for Mesa 21.3.0 (2021-11-17), explicitly not the most stability-focused build.
- Important symbols/configuration: Large “New features” block (lavapipe/zink/radv/anv/etc.), huge bug list, and very large contributor change log; OpenGL/Vulkan caveats and checksum included.
- Dependencies: Deep cross-subsystem dependencies spanning Gallium, Vulkan common code, NIR/ACO/LLVM, CI infrastructure, platform backends (Wayland/X11/Android/Windows).
- Integration role: Baseline definition for 21.3 series; records both feature enablement and known regression-repair wave leading into 21.3.x patch releases.
- Risks: Size and breadth of change set increase integration risk; substantial architectural refactors (`vk_queue`, `vk_command_buffer`, WSI wrappers, panfrost/zink/radv rewrites).
- Study notes: Treat as a map of subsystem evolution in late 2021; especially valuable for tracing when features moved into shared Vulkan/common layers.

## `sources/graphics/mesa/docs/relnotes/21.3.1.rst`
- Purpose: First patch release notes for 21.3.x (2021-12-01), correcting immediate regressions after 21.3.0.
- Important symbols/configuration: `New features: None`; checksum plus same API caveats.
- Dependencies: Targets `radv`, `zink`, `iris`, `lima`, `ir3`, `broadcom`, Android build knobs.
- Integration role: Rapid stabilization pass for critical crashes/validation failures and cross-driver regressions.
- Risks: Early patch indicates 21.3.0 integration churn; fixes may be narrow and can miss adjacent edge cases.
- Study notes: Good checkpoint for seeing which 21.3.0 regressions were prioritized first (GPU crashes, NIR/ACO correctness, Lima issues).

## `sources/graphics/mesa/docs/relnotes/21.3.2.rst`
- Purpose: Second 21.3.x patch release notes (2021-12-17), continuing bugfix-only stabilization.
- Important symbols/configuration: No new features; bug list includes Wayland WSI, Turnip, RADV/ACO, GBM ABI issue.
- Dependencies: Involves `vulkan/wsi`, `gbm`, Intel compiler paths, `radeonsi`, `anv`, `zink`, `panfrost`.
- Integration role: Addresses interop and platform-level correctness (especially WSI/GBM behaviors across environments).
- Risks: ABI/interop fixes can have downstream compatibility implications for compositors and proprietary stacks.
- Study notes: Useful for understanding Mesa’s reaction to mixed open/proprietary deployment breakage.

## `sources/graphics/mesa/docs/relnotes/21.3.3.rst`
- Purpose: Third 21.3.x patch release notes (2021-12-29), bugfix-only.
- Important symbols/configuration: Focus on ACO crash/regression, MSVC SWR build failure, and ANV GraphicsFuzz issue.
- Dependencies: Touches `radv`, `aco`, `r300`, `freedreno`, `vulkan/log`, `glsl`.
- Integration role: Narrow corrective release addressing specific high-impact correctness/build problems.
- Risks: Multiple compiler/backend corner-case fixes (`DPP`, flow control, modifiers) suggest latent optimizer fragility.
- Study notes: Good compact set for reviewing backend-specific failure modes without the noise of large feature additions.

## `sources/graphics/mesa/docs/relnotes/21.3.4.rst`
- Purpose: Fourth 21.3.x patch release notes (2022-01-12), with broad game/regression fixes.
- Important symbols/configuration: No new features; significant bug list across i965/radeonsi/panfrost/r300/llvmpipe.
- Dependencies: Includes compiler (`glcpp`, `aco`, `nir_to_tgsi`), Gallium drivers, Vulkan drivers, memory/resource cleanup paths.
- Integration role: Mid-cycle quality hardening with emphasis on rendering correctness and crash avoidance.
- Risks: Mix of reverts, hotfixes, and target-specific workarounds can increase behavioral divergence between drivers.
- Study notes: Track recurring panfrost/r300/radeonsi regressions to identify fragile optimization areas.

## `sources/graphics/mesa/docs/relnotes/21.3.5.rst`
- Purpose: Fifth 21.3.x patch release notes (2022-01-26), bugfix-only.
- Important symbols/configuration: Addresses GL API query correctness, Intel FrontFacing handling, llvmpipe UUID implementation.
- Dependencies: `mesa/main`, `intel/fs`, `zink`, `freedreno`, `nir`, `driconf`, `venus`.
- Integration role: Improves API conformance and robustness for both real hardware and software rasterizers.
- Risks: Query/UUID fixes affect app compatibility layers (e.g., Wine) and can surface hidden assumptions.
- Study notes: Useful for studying how conformance failures translate into targeted backend and API-layer fixes.

## `sources/graphics/mesa/docs/relnotes/21.3.6.rst`
- Purpose: Sixth 21.3.x patch release notes (2022-02-09), bugfix-only.
- Important symbols/configuration: Bug list emphasizes Wayland format negotiation, Intel flicker regressions, Terraria/Forza issues.
- Dependencies: `vulkan/wsi/wayland`, `anv`, `iris`, `radv`, `zink`, `llvmpipe`, `ir3`.
- Integration role: Corrects compositor/display-path and synchronization/cache behavior regressions.
- Risks: WSI format/modifier fixes are sensitive to compositor protocol expectations and driver capability exposure.
- Study notes: Track this with 21.3.2/21.3.7 for the full arc of WSI and Intel cache invalidation stabilization.

## `sources/graphics/mesa/docs/relnotes/21.3.7.rst`
- Purpose: Seventh 21.3.x patch release notes (2022-02-23), final file in this set, bugfix-only.
- Important symbols/configuration: Focused bugs: lavapipe float16 dEQP failure and ANV transform feedback regression.
- Dependencies: `pan/bi`, `radv`, `ir3`, `lavapipe`, `i915g`, `nir`, `spirv`, `zink`, `iris`, `radeonsi`.
- Integration role: Late-cycle cleanup of shader math edge cases, memory/resource leaks, and XFB correctness.
- Risks: Small release but touches numerics/NaN/Inf behavior and pipeline state details, which are historically regression-prone.
- Study notes: Strong reference for exceptional-value handling (`NaN`/`Inf`) and final-stage stabilizing patches before branch sunset.
