### `sources/graphics/mesa/docs/relnotes/20.1.0.rst`
- **Purpose:** Initial 20.1 development release note (dated 2020-05-27), establishing branch baseline and feature set.
- **Important symbols/configuration:** Declares OpenGL 4.6 and Vulkan 1.2 support with per-driver caveats; includes release artifact checksum `mesa-20.1.0.tar.xz`; “New features”, “Bug fixes”, and very large “Changes” contributor/commit rollup.
- **Dependencies:** Depends on project release process/docs conventions (RST structure, versioning language, SHA256 publication) and on per-driver capability reporting (`i965`, `iris`, `radv`, `radeonsi`, `zink`, `freedreno`, etc.).
- **Integration role:** Canonical historical snapshot for 20.1 branch start; used by distro packagers, QA triage, and downstream maintainers to map regressions/features to release boundary.
- **Risks:** Extremely long bug/changes lists increase risk of duplication, stale issue phrasing, and discoverability problems; mixed typo quality can reduce grep-ability in automated mining.
- **Study notes:** Treat as anchor document for all later 20.1.x bugfix releases; compare subsequent point releases against this baseline to track stabilization trajectory.

### `sources/graphics/mesa/docs/relnotes/20.1.1.rst`
- **Purpose:** First 20.1.x bugfix release note (2020-06-10) for regressions after 20.1.0.
- **Important symbols/configuration:** `New features: None`; checksum for `mesa-20.1.1.tar.xz`; repeated API-version caveats; short focused bug list (GLSL/NIR/RADV/iris/i965/build fixes).
- **Dependencies:** Relies on cherry-pick/backport tracking (`.pick_status.json` mentions in Changes) and cross-component fixes (compiler, Vulkan overlay, drivers, build scripts).
- **Integration role:** Signals immediate post-major stabilization and backport policy effectiveness.
- **Risks:** Duplicate bug entries appear in list; release-note quality depends on consistent dedup and issue-title normalization.
- **Study notes:** Good source to study early “regression containment” priorities right after a feature-heavy .0 release.

### `sources/graphics/mesa/docs/relnotes/20.1.10.rst`
- **Purpose:** Late-cycle 20.1 bugfix release note (2020-10-14) for issues since 20.1.9.
- **Important symbols/configuration:** `New features: None`; checksum for `mesa-20.1.10.tar.xz`; compact bug list emphasizing RADV/ACO rendering issues, subgroup hangs, and build fixes.
- **Dependencies:** Tied to shader compiler layers (`nir`, `spirv`, `aco`), Intel FS backend, and RADV/radeonsi correctness patches.
- **Integration role:** Demonstrates long-tail maintenance of a stable branch with targeted high-impact fixes.
- **Risks:** Small release notes can under-document broader context of included backports; harder to infer severity weighting from terse bullets.
- **Study notes:** Useful for identifying recurring AMD Vulkan themes late in 20.1 lifecycle.

### `sources/graphics/mesa/docs/relnotes/20.1.2.rst`
- **Purpose:** Bugfix release note (2020-06-24) for defects after 20.1.1.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.2.tar.xz`; bug list spans RADV performance/rendering, freedreno crashes, zink+HUD crash, control-flow correctness.
- **Dependencies:** Mix of Vulkan WSI, shader compilers (`aco`, `nir`, `spirv`), Gallium state tracker, and platform/build system fixes (BSD/meson/futex).
- **Integration role:** Continues stabilization while broadening platform portability and driver-specific workarounds.
- **Risks:** Driver-specific workarounds (e.g., per-title toggles) can accumulate technical debt and behavior divergence.
- **Study notes:** Compare with 20.1.1 to see escalation from critical regressions to compatibility/performance tuning.

### `sources/graphics/mesa/docs/relnotes/20.1.3.rst`
- **Purpose:** Bugfix release note (2020-07-08) for post-20.1.2 issues.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.3.tar.xz`; bug list includes Intel/RADV/V3D correctness, BE architecture problems, lock/unlock safety.
- **Dependencies:** Strong CI/bare-metal pipeline changes plus multi-architecture correctness (`big-endian`, x86/arm infra, WINE/tooling).
- **Integration role:** Bridges runtime fixes with CI infrastructure hardening, indicating release quality depends on test-lab evolution.
- **Risks:** Heavy CI/process commits in release notes can obscure user-visible fixes unless categorized.
- **Study notes:** Good reference for how Mesa stable branches absorb both product and infrastructure backports.

### `sources/graphics/mesa/docs/relnotes/20.1.4.rst`
- **Purpose:** Bugfix release note (2020-07-22) addressing regressions since 20.1.3.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.4.tar.xz`; issues include SPIR-V parser failures, Panfrost stutter/regressions, Intel stack breakage.
- **Dependencies:** Relies on `nir/opt_if`, SPIR-V CFG handling, EGL/DRI2 context binding paths, and panfrost memory/fence lifecycle.
- **Integration role:** Focused corrective release for compiler/parser reliability and driver runtime stability.
- **Risks:** Parser/control-flow bugs imply potential broad shader acceptance fragility; memory lifetime bugs indicate crash risk.
- **Study notes:** Track SPIR-V and NIR control-flow fixes here as precursors to later robustness patches.

### `sources/graphics/mesa/docs/relnotes/20.1.5.rst`
- **Purpose:** Bugfix release note (2020-08-05) for issues since 20.1.4.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.5.tar.xz`; includes panfrost RA failures, VRAM/memory object leaks, Intel bounds issues, RADV/radeonsi fixes.
- **Dependencies:** Compiler backends (`aco`, Intel IR/EU), memory object lifecycle in `mesa/st`, and release-note tooling updates (`gen_release_notes` auto-commit).
- **Integration role:** Strengthens memory safety/resource cleanup and compiler RA correctness in stable branch.
- **Risks:** Memory leaks + OOB issues are high-severity stability/security-adjacent concerns; workaround-heavy fixes may mask root causes.
- **Study notes:** Important checkpoint for memory/resource management reliability across GL/VK paths.

### `sources/graphics/mesa/docs/relnotes/20.1.6.rst`
- **Purpose:** Bugfix release note (2020-08-19) for post-20.1.5 regressions.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.6.tar.xz`; bug list emphasizes SPIR-V type/copy rules, RADV metadata/layout behavior, ANV subgroup crashes, Panfrost fence waits.
- **Dependencies:** Cross-layer interactions: `spirv` translator, `nir`, Vulkan drivers (`radv`, `anv`), driconf app-specific overrides.
- **Integration role:** Shows Mesa’s stable strategy of combining generic compiler fixes with per-app Vulkan workarounds.
- **Risks:** App-name-based driconf overrides improve compatibility but increase config complexity and maintenance burden.
- **Study notes:** Read alongside 20.1.7/20.1.8 for continuity of RADV and SPIR-V robustness work.

### `sources/graphics/mesa/docs/relnotes/20.1.7.rst`
- **Purpose:** Bugfix release note (2020-09-02) for issues since 20.1.6.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.7.tar.xz`; includes RADV 3D blit and hang fixes, Intel Vulkan alpha-to-coverage/assertions, GLSL OOB vector safety.
- **Dependencies:** Touches Vulkan WSI/X11 flow control, ACO numerical correctness, OpenBSD portability, and build standard alignment (C++14 in scons).
- **Integration role:** Mid-late stabilization release balancing correctness, portability, and build-system consistency.
- **Risks:** Deadlock/hang fixes in WSI and GPU paths are fragile areas; regression potential remains high across window-system permutations.
- **Study notes:** Strong file for studying Mesa’s concurrent handling of driver bugs and platform portability in one point release.

### `sources/graphics/mesa/docs/relnotes/20.1.8.rst`
- **Purpose:** Bugfix release note (2020-09-16) for regressions after 20.1.7.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.8.tar.xz`; includes crashes/assertions in debug/context code, MSAA-related visual issues, and overflow/threading fixes.
- **Dependencies:** Mix of EGL/X11, Gallium execution paths, Intel/BLORP aux handling, ACO integer safety, and context teardown in core Mesa.
- **Integration role:** Hardening release focused on correctness under edge cases and error paths.
- **Risks:** Assertion-trigger and overflow fixes indicate latent reliability hazards that may only appear under fuzz/debug/stress.
- **Study notes:** Useful sample of “defensive maintenance” where many patches are small but prevent catastrophic failure modes.

### `sources/graphics/mesa/docs/relnotes/20.1.9.rst`
- **Purpose:** Bugfix release note (2020-09-30) for issues since 20.1.8.
- **Important symbols/configuration:** No new features; checksum for `mesa-20.1.9.tar.xz`; bug list includes Horizon Zero Dawn corruption, VK device loss, robustness2 failures, primitive-ID and MSAA copy correctness.
- **Dependencies:** Key components: `ac/surface`, `nir` bounds/liveness passes, Intel FS/SWSB, RADV null-descriptor handling, VL video helpers.
- **Integration role:** Pre-20.1.10 stabilization pass with emphasis on real-world game regressions and shader safety.
- **Risks:** Continued OOB and descriptor-path fixes suggest high complexity in bounds/IO lowering; regressions can reappear under uncommon shaders.
- **Study notes:** Compare with 20.1.10 to see which late issues were fully resolved vs. still needing follow-up in stable branch.
