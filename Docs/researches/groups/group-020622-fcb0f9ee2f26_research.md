## `sources/graphics/mesa/docs/relnotes/24.0.0.rst`
- **Purpose:** Initial 24.0 branch release note (development release), establishing major feature baseline and known regressions before stable point fixes.
- **Important symbols/configuration:** Declares API targets (`OpenGL 4.6`, `Vulkan 1.3`), release checksum, large `New features` set (notably RADV/Asahi/NVK/D3D12), and very large `Bug fixes` + `Changes` contributor log.
- **Dependencies:** Depends on accurate per-driver capability state and curated commit/cherry-pick history; tightly coupled to Mesa driver namespaces (`radv`, `anv`, `zink`, `asahi`, `nvk`, etc.).
- **Integration role:** Anchor document for downstream packagers/users to understand what changed at branch cut and what should be expected to break/improve before 24.0.x stabilization.
- **Risks:** High manual-maintenance risk (duplicate lines, typo noise, repeated items), and potential mismatch between listed features and actual runtime exposure by driver/platform.
- **Study notes:** This file is the best source for “why 24.0 exists” and for mapping major architectural direction (NVK/NAK growth, Asahi GL progression, RADV extension churn).

## `sources/graphics/mesa/docs/relnotes/24.0.1.rst`
- **Purpose:** First stabilization update for 24.0, explicitly bug-fix only.
- **Important symbols/configuration:** `New features: None`; includes targeted fixes across Rusticl, RADV, ANV, Panfrost, r300, radeonsi, and driconf workarounds.
- **Dependencies:** Requires correct backport selection from mainline and stable-branch cherry-pick tracking.
- **Integration role:** Confirms post-24.0.0 triage path and begins narrowing regressions introduced by the large 24.0.0 feature wave.
- **Risks:** Small release can still carry behavior shifts via workaround toggles (`driconf`) and driver-specific assumptions.
- **Study notes:** Use this to identify first-wave regressions attributable to 24.0.0 rollout.

## `sources/graphics/mesa/docs/relnotes/24.0.2.rst`
- **Purpose:** Second bug-fix rollup for 24.0.x.
- **Important symbols/configuration:** `New features: None`; fixes include video decode correctness, DRI_PRIME corruption paths, multiview/layer export issues, and Zink flicker.
- **Dependencies:** Video stacks (`VA-API`, `VDPAU`), Vulkan WSI/multiplane behavior, and driver-specific pipeline state tracking.
- **Integration role:** Continues hardening for mixed graphics+video workloads and cross-GPU/offload scenarios.
- **Risks:** Fixes touch subtle synchronization/layout behavior (multiplane, pipeline stats, modifier paths), which can regress edge hardware.
- **Study notes:** Good checkpoint for seeing how quickly 24.0.x stabilized video + offload regressions.

## `sources/graphics/mesa/docs/relnotes/24.0.3.rst`
- **Purpose:** Third bug-fix release, with additional build/CI portability corrections.
- **Important symbols/configuration:** `New features: None`; notable fixes for `time_t64` build breakages, RADV robustness, Rusticl callbacks, and Intel/MTL regressions.
- **Dependencies:** Toolchain/environment compatibility (`_TIME_BITS`, `_FILE_OFFSET_BITS`), CI device matrix updates, and shader compiler correctness.
- **Integration role:** Bridges runtime bugfixing with build-system portability so distros can ship reliably across architectures.
- **Risks:** Cross-cutting fixes (build flags + runtime drivers) can mask root-cause ownership and complicate regression bisects.
- **Study notes:** Review alongside CI changes to understand which failures were infra-triggered vs driver-triggered.

## `sources/graphics/mesa/docs/relnotes/24.0.4.rst`
- **Purpose:** Fourth bug-fix release, focused on GPU hangs/misrendering and decode correctness.
- **Important symbols/configuration:** `New features: None`; includes new/adjusted workarounds (e.g., RADV game-specific behavior), cooperative matrix fixes, and Radeon/NVK stability fixes.
- **Dependencies:** Tight coupling to per-game driconf/runtime toggles, Vulkan video decode paths, and shader compiler validation.
- **Integration role:** Improves “real game” stability profile for 24.0.x while reducing severe crash/hang reports.
- **Risks:** Workaround-heavy fixes can accumulate technical debt and produce title-specific behavior divergence.
- **Study notes:** Track workaround additions here to understand Mesa’s policy tradeoff between correctness and compatibility pragmatism.

## `sources/graphics/mesa/docs/relnotes/24.0.5.rst`
- **Purpose:** Fifth bug-fix release with continued ANV/NVK/Zink/radv and build-toolchain cleanup.
- **Important symbols/configuration:** `New features: None`; includes `radv_zero_vram` enablement for RDR2, LLVM 18 link/build fixes, and Intel Xe KMD enablement adjustments.
- **Dependencies:** LLVM/Clang version behavior, Vulkan memory/protected-content paths, and frontend/nine + WSI integration.
- **Integration role:** Reduces blocker issues for newer toolchains and modern game compatibility on stable branch.
- **Risks:** Toolchain fixes may be platform-specific; enabling defaults (e.g., Xe KMD) can shift behavior for existing users.
- **Study notes:** Useful release for understanding 24.0.x interaction with LLVM 18 transition period.

## `sources/graphics/mesa/docs/relnotes/24.0.6.rst`
- **Purpose:** Sixth bug-fix update emphasizing RADV/r600 regressions and synchronization correctness.
- **Important symbols/configuration:** `New features: None`; fixes include RADV multiplane aspect mask handling, occlusion query waits, and r600 shader backend ordering/barrier behavior.
- **Dependencies:** Depends on accurate barrier/order semantics in compiler backends (`aco`, `sfn`) and Vulkan image-copy rules.
- **Integration role:** Stabilizes older AMD generations and low-level correctness paths that can cause hangs/artifacts.
- **Risks:** Backend ordering fixes are subtle and can produce non-obvious performance/behavior side effects.
- **Study notes:** This release is a good case study in stable-branch maintenance for legacy hardware paths.

## `sources/graphics/mesa/docs/relnotes/24.0.7.rst`
- **Purpose:** Seventh bug-fix rollup for Intel, RADV event handling, Panfrost, Zink, and VAAPI.
- **Important symbols/configuration:** `New features: None`; includes `vkCmdWaitEvents2` dependency fix in RADV and multiple stability fixes in upload/synchronization/resource handling.
- **Dependencies:** Vulkan synchronization model correctness, VAAPI encode settings, and cross-driver feature exposure consistency.
- **Integration role:** Improves API-conformance behavior where wrong dependency handling caused functional breakage.
- **Risks:** Sync fixes often reveal latent ordering assumptions in other drivers/frontends.
- **Study notes:** Compare with 24.0.6/24.0.8 to track RADV and Zink sync/resource lifecycle hardening over successive point releases.

## `sources/graphics/mesa/docs/relnotes/24.0.8.rst`
- **Purpose:** Eighth bug-fix release in 24.0.x line, with WSI plane handling and video decode robustness fixes.
- **Important symbols/configuration:** `New features: None`; notable items include WSI memory-plane binding fix, Enshrouded zerovram workaround, VCN decode/DPB handling corrections, and build fixups.
- **Dependencies:** Vulkan WSI modifier/plane semantics, VA-API/VCN decode reference management, and platform-specific build dependencies.
- **Integration role:** Late-cycle polish for correctness in multiplane memory binding and AMD video decode edge cases.
- **Risks:** Multiplane/memory-plane fixes are high-impact for compositor/display stacks; regressions can appear only on specific modifier paths.
- **Study notes:** This file marks mature stabilization behavior: mostly targeted correctness fixes plus minimal-risk release-process metadata updates.
