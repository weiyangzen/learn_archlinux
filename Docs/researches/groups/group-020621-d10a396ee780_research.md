## `sources/graphics/mesa/docs/relnotes/22.3.7.rst`
- **Purpose:** Stable-branch release note for Mesa 22.3.7 (2023-03-08), documenting post-22.3.6 bug fixes.
- **Important symbols/config:** OpenGL 4.6 and Vulkan 1.3 capability caveat text, SHA256 tarball checksum, explicit “New features: None”.
- **Dependencies touched (by changelog):** Heavy activity in `radv`, `radeonsi`, `anv/hasvk`, `zink`, `aco`, `nir`, `wsi`, `rusticl`, `va`/video decode paths.
- **Integration role:** User/distributor-facing source of truth for what to cherry-pick/expect in 22.3 maintenance updates.
- **Risks:** Release-note-only file, but it signals high churn in RDNA3+DCC and query/barrier logic; these are common regression surfaces.
- **Study notes:** Good anchor for tracking recurring fixes later reappearing in 23.0.x (DCC, query pools, GL_SPIRV reporting, Intel DG2 issues).

## `sources/graphics/mesa/docs/relnotes/23.0.0.rst`
- **Purpose:** Major branch cut release note (23.0.0), framed as bug-fix since `23.0.0-rc5`.
- **Important symbols/config:** Large “New features” block (notably RADV/Turnip/Venus/panfrost/asahi extensions), SHA256 checksum, OpenGL/Vulkan version caveats.
- **Dependencies touched:** Cross-driver enablement: `radv`, `turnip/tu`, `anv`, `venus`, `v3dv`, `panfrost`, `asahi`, plus `zink` and `nir/aco`.
- **Integration role:** Baseline compatibility declaration for downstream packagers and QA matrix reset at 23.0.0.
- **Risks:** Contains typo-level documentation noise in feature names; consumers should trust code/features, not exact prose spelling.
- **Study notes:** Compare against 23.0.1+ to see which “newly enabled” features quickly required stabilization patches.

## `sources/graphics/mesa/docs/relnotes/23.0.1.rst`
- **Purpose:** First 23.0 point release, bug-fix since 23.0.0.
- **Important symbols/config:** “New features: None”; SHA256; recurring bug IDs from 22.3.7 plus 23.0-specific regressions.
- **Dependencies touched:** Adds `glx` indirect init fixes, `r600` regressions, `anv` generated-draw/range handling, `zink/wsi` stability.
- **Integration role:** Early stabilization layer for 23.0 adopters; bridges branch-cut regressions.
- **Risks:** Duplicate bug-list entries indicate manual curation imperfections; do not parse this file as deduplicated machine data.
- **Study notes:** Useful for identifying backport clusters (many commits mirror 22.3.7 fix themes).

## `sources/graphics/mesa/docs/relnotes/23.0.2.rst`
- **Purpose:** Incremental maintenance release for 23.0.1→23.0.2.
- **Important symbols/config:** No new features; checksum; bug list emphasizes memory leaks/refcounting, Wayland blocking, compiler correctness.
- **Dependencies touched:** `radv/rt`, `aco`, `nir/algebraic`, `zink`, `llvmpipe`, `vbo`, `frontends/va`, `wsi/display`.
- **Integration role:** Hardening pass focused on runtime safety (alloc/leak/null/error-path) and shader/codegen correctness.
- **Risks:** Multiple fixes are error-path specific, implying latent untested branches.
- **Study notes:** Track this file when studying Mesa’s repeated pattern: refcount and allocator bugs fixed in bursts across drivers.

## `sources/graphics/mesa/docs/relnotes/23.0.3.rst`
- **Purpose:** Bug-fix release for 23.0 branch after 23.0.2.
- **Important symbols/config:** Minimal bug list but broad subsystem spread; no features; checksum.
- **Dependencies touched:** `overlay`, `radv` state/VRS, `anv`, `zink`, `lavapipe`, `dzn`, `mesa/st`, `vulkan common feature conversion`.
- **Integration role:** Corrective release targeting specific high-impact regressions (Steam launch failures, VRS, model-loading crashes).
- **Risks:** Small bug list can underrepresent scope because changelog includes many foundational state-handling fixes.
- **Study notes:** Review alongside 23.0.4 for evolving `anv/radv/zink` dynamic-state consistency fixes.

## `sources/graphics/mesa/docs/relnotes/23.0.4.rst`
- **Purpose:** Late 23.0 maintenance release with substantial backport volume.
- **Important symbols/config:** No features; large contributor/changes list; checksum.
- **Dependencies touched:** Strong `zink` concentration, plus `radv`, `anv/isl`, `compiler/clc`, `wsi/x11`, `frontend/nine`, `u_queue` deadlock fixes.
- **Integration role:** Branch reliability release before focus shifts to newer minor lines.
- **Risks:** High patch count in state-heavy components (`zink`, `anv`, `radv`) increases interaction complexity.
- **Study notes:** Good case study for operational tooling changes (`bin/pick`, `.pick_status.json`) coexisting with driver fixes.

## `sources/graphics/mesa/docs/relnotes/23.1.1.rst`
- **Purpose:** First bug-fix release on 23.1 line.
- **Important symbols/config:** “None” features; checksum; bug list mixes Radeon/Intel regressions and build failures.
- **Dependencies touched:** `radv` VRS/raytracing, `anv`, `loader/dri3`, `zink` swapchain/barrier ordering, `winsys/radeon`, `va/vcn`.
- **Integration role:** Rapid stabilization immediately after 23.1.0 adoption.
- **Risks:** Many fixes are synchronization/order dependent; fragile under multithreaded workloads.
- **Study notes:** Includes several backports mirrored from 23.0.x, showing shared defect streams across branches.

## `sources/graphics/mesa/docs/relnotes/23.1.2.rst`
- **Purpose:** 23.1.x maintenance update focusing on regressions and hangs.
- **Important symbols/config:** No new features; checksum; bug list highlights Rusticl hangs, ANV clears, SPIR-V specialization issues.
- **Dependencies touched:** `radv/video/meta`, `lavapipe`, `llvmpipe`, `zink`, `nir` rematerialization/algebraic, `intel` kernel compatibility, `freedreno`.
- **Integration role:** Consolidates fixes for both graphics and compute/OpenCL paths.
- **Risks:** Cross-layer fixes (frontend, compiler, backend) suggest issues can reappear under uncommon app/compiler combinations.
- **Study notes:** Strong file for analyzing Rusticl maturation and SPIR-V handling edge cases.

## `sources/graphics/mesa/docs/relnotes/23.1.3.rst`
- **Purpose:** Point release for 23.1.2→23.1.3 with regression cleanup.
- **Important symbols/config:** No features; checksum; bug list includes Godot fonts, virgl stack overflow, Elden Ring RT freezes.
- **Dependencies touched:** `aco`, `radv`, `anv`, `virgl`, `etnaviv`, `nir_opt_constant_folding`, `glBitmap`/display-list path.
- **Integration role:** Stabilizes gaming and virtualization regressions in mid-23.1 lifecycle.
- **Risks:** Compiler/control-flow optimizer fixes are subtle and prone to performance/correctness tradeoffs.
- **Study notes:** Pair with 23.1.4 for continued ANV and glthread performance fixes.

## `sources/graphics/mesa/docs/relnotes/23.1.4.rst`
- **Purpose:** Larger 23.1 bug-fix drop with performance and cache-related fixes.
- **Important symbols/config:** No features; checksum; includes “Confidential issue #4103” placeholder.
- **Dependencies touched:** `glthread` perf/deadlock paths, `anv` cacheline/alignment, `radv/rt`, `panfrost`, `freedreno`, `util/disk_cache` permissions.
- **Integration role:** Important for restoring performance regressions and Intel/AMD correctness in real apps.
- **Risks:** Presence of confidential bug entry implies partial observability for external auditors.
- **Study notes:** Track `util/u_queue` deadlock and display-list fast-path changes as recurring Mesa threading themes.

## `sources/graphics/mesa/docs/relnotes/23.1.5.rst`
- **Purpose:** Small 23.1.x corrective release.
- **Important symbols/config:** Very short bug list (BG3 RDNA3 corruption, Intel SEL assert), no features, checksum.
- **Dependencies touched:** `aco` (16-bit vec packing), `intel/fs` SEL predicate handling, `freedreno/tu`, `gallivm`.
- **Integration role:** Targeted hotfix release for high-visibility game regressions.
- **Risks:** Narrow scope can leave adjacent issues unresolved until next point release.
- **Study notes:** Highlights how single compiler predicate bugs can break broad DX12 title sets.

## `sources/graphics/mesa/docs/relnotes/23.1.6.rst`
- **Purpose:** 23.1 point release with mixed frontend/backend robustness fixes.
- **Important symbols/config:** No features; checksum; bug list includes Chromium Wayland acceleration and Rusticl LDS errors.
- **Dependencies touched:** `nouveau`, `va` frontend encoded-buffer behavior, `zink/lavapipe/llvmpipe`, `anv/hasvk`, `rusticl`, `egl/dri2` mutex paths.
- **Integration role:** Reinforces stability of video encode/decode and threaded frontends.
- **Risks:** Many fixes around locking/error paths indicate deadlock/UAF classes still active.
- **Study notes:** Check this file when mapping evolution of secure-ish tooling (`bin` venv wrapper) and maintenance workflow metadata.

## `sources/graphics/mesa/docs/relnotes/23.1.7.rst`
- **Purpose:** 23.1.x bug-fix release with strong game/regression focus.
- **Important symbols/config:** No features; checksum; notable driconf/workaround entries for specific titles.
- **Dependencies touched:** `radv` DCC/RT/colors, `anv/intel compiler` sample/interpolation, `aco/spill`, `wsi` swapchain extent override via driconf.
- **Integration role:** Combines correctness fixes with per-game compatibility knobs.
- **Risks:** Workaround-heavy patches can accumulate technical debt and behavior divergence.
- **Study notes:** Good source to study Mesa’s policy balance between generic fixes and app-specific driconf overrides.

## `sources/graphics/mesa/docs/relnotes/23.1.8.rst`
- **Purpose:** Small maintenance release.
- **Important symbols/config:** No features; checksum; bug list focused on compiler crash, `st_ReadPixels`, H.264 encoding frame issues.
- **Dependencies touched:** `aco`, `ir3`, `radv` video queue events, `aux/tc` renderpass-optimized subdata, `zink`/`lavapipe`.
- **Integration role:** Patch-set for specific crash/corruption incidents while keeping branch stable.
- **Risks:** Short bug list belies broad `aux/tc` surgery; threading + staging-buffer logic can regress easily.
- **Study notes:** Useful for tracing `aux/tc` complexity and repeated need for state-clobber guards.

## `sources/graphics/mesa/docs/relnotes/23.1.9.rst`
- **Purpose:** Final visible 23.1.x maintenance entry in this set.
- **Important symbols/config:** No features; checksum; bug list includes RADV DCC hangs and ANV fp64 leak.
- **Dependencies touched:** `radv`, `anv`, `aco`, `radeonsi`, `frontends/va`, `zink` swapchain/UAF fixes, Vulkan private-data handling.
- **Integration role:** Late-cycle hardening before focus shifts to 23.3 line.
- **Risks:** Continues pattern of synchronization and descriptor/state emission bugs across Vulkan paths.
- **Study notes:** Compare with early 23.1 notes to see persistent DCC and query/state issues.

## `sources/graphics/mesa/docs/relnotes/23.3.1.rst`
- **Purpose:** First 23.3 bug-fix release after 23.3.0.
- **Important symbols/config:** No features; checksum; bug list includes build-system breakages and ANV/Zink regressions.
- **Dependencies touched:** `spirv` build deps, `anv`, `r600`, `asahi`, `panfrost`, `venus`, `nvk`, Meson/CI glue.
- **Integration role:** Stabilizes new minor branch and unblocks distro build pipelines.
- **Risks:** Build/regression fixes suggest integration testing gaps around parallel builds and packaging environments.
- **Study notes:** Valuable for release engineering analysis (`gen_release_notes`, CI rules, dependency declarations).

## `sources/graphics/mesa/docs/relnotes/23.3.2.rst`
- **Purpose:** 23.3 maintenance continuation.
- **Important symbols/config:** No features; checksum; bug list includes NIR loop behavior and AMD flatpak regression concerns.
- **Dependencies touched:** `nir` scalarization/loop analysis, `radv` workaround for Crysis RT, `rusticl`, `anv`, `wsi` build portability, `hash_table` leaks.
- **Integration role:** Mixture of runtime fixes and infrastructure cleanup (memory leaks, include paths).
- **Risks:** Workaround introduction (`radv_rt_ssbo_non_uniform`) can hide deeper compiler/backend issues.
- **Study notes:** Track this as a key point where workaround-driven game compatibility enters branch notes explicitly.

## `sources/graphics/mesa/docs/relnotes/23.3.3.rst`
- **Purpose:** 23.3.x bug-fix release with SPIR-V and alignment topics.
- **Important symbols/config:** No features; checksum; bug list includes OpCopyLogical parsing and Python 3.12 build compatibility.
- **Dependencies touched:** `vtn` type-compatibility handling, `anv` import constraints, `zink` queue locking/UAF, Meson packaging/distutils compatibility.
- **Integration role:** Keeps branch buildable on newer toolchains while fixing runtime regressions.
- **Risks:** Toolchain compatibility patches can be fragile across distro variants.
- **Study notes:** Reference for Python 3.12 transition impact in Mesa build scripts.

## `sources/graphics/mesa/docs/relnotes/23.3.4.rst`
- **Purpose:** Bug-fix release with notable Intel/RADV/game compatibility updates.
- **Important symbols/config:** No features; checksum; bug list includes Blender AA issues, DX12 launch issues on Arc, zink crashes.
- **Dependencies touched:** `anv` vendor-ID/workarounds, `radv/video`, `panvk/panfrost`, `lavapipe`, `nir` cast/copy-prop work, `venus` pipeline layout lifecycle.
- **Integration role:** Addresses high-visibility app failures and CI freeze issues.
- **Risks:** Vendor/app-specific behavior toggles (e.g., “hide vendor ID”) can complicate debugging and conformance expectations.
- **Study notes:** Good file for studying Mesa’s mitigation approach for proprietary app heuristics.

## `sources/graphics/mesa/docs/relnotes/23.3.5.rst`
- **Purpose:** Smaller 23.3 corrective release focused on rendering/video regressions.
- **Important symbols/config:** No features; checksum; includes security-related env handling shift (`secure_getenv`, `__normal_user`).
- **Dependencies touched:** `util` security/env helpers, `radv` trigger/cache path env use, `disk_cache`, `anv` flush behavior, `panfrost`, `freedreno`.
- **Integration role:** Important from both stability and security-hardening perspective for env-variable-driven behavior.
- **Risks:** Environment-variable gating changes can alter debugging workflows and automation expectations.
- **Study notes:** Key milestone for secure env access standardization across Mesa subsystems.

## `sources/graphics/mesa/docs/relnotes/23.3.6.rst`
- **Purpose:** 23.3.6 maintenance release with mixed graphics correctness and video stability fixes.
- **Important symbols/config:** No features; checksum; bug list spans zink artifacts, panfrost valhall build intermittency, ANV DG2 flakiness.
- **Dependencies touched:** `zink` sparse buffers and lowering order, `radv/uvd` decode submission safety, `panfrost`, `r300`, `iris/anv` flush and workarounds, `driconf` game toggles.
- **Integration role:** Ongoing branch hardening for both desktop gaming and media decode paths.
- **Risks:** Sparse/resource-management changes in `zink` and command submission guards in `radv` are high-regression zones.
- **Study notes:** Use this file to map late-branch stabilization themes: cache/flush correctness, video queue safety, and per-title driconf tuning.
