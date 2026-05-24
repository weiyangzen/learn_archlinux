### `sources/graphics/mesa/docs/relnotes/24.2.5.rst`
- **Purpose:** Patch-release note for Mesa 24.2.5 (2024-10-16), documenting bugfix scope since 24.2.4 plus release artifact hashes.
- **Important symbols/config:** API baseline text (`OpenGL 4.6`, `Vulkan 1.3`, context/version caveats), tarball hashes, and a large backport list with `.pick_status.json` updates.
- **Dependencies surfaced:** Cross-stack driver/compiler areas (`radv`, `anv`, `radeonsi`, `zink`, `nir`, `intel/brw`, `v3d`, `etnaviv`, `freedreno`), plus build/runtime ties (Android headers, LLVM 19 support).
- **Integration role:** Serves as stable-branch changelog and release-validation reference (security/QA uses hash lines; packagers use fix inventory).
- **Risks/quality signals:** Duplicate bug entries (`intel_hang_replay` repeated), typo-level issues in bug text, and many driver-specific toggles/workarounds suggest regression-sensitive release.
- **Study notes:** Strong themes are bindless/image handling crashes, Intel flush plumbing, and AMD RADV/Radeonsi correctness fixes.

### `sources/graphics/mesa/docs/relnotes/24.2.6.rst`
- **Purpose:** Patch-release note for Mesa 24.2.6 (2024-10-30), focused on regressions after 24.2.5.
- **Important symbols/config:** Repeated API-contract preamble, SHA256/SHA512 for `mesa-24.2.6.tar.xz`, bug list highlighting fd-leak/cache-db issues and RADV regressions.
- **Dependencies surfaced:** `util/mesa-db` and multipart cache internals, Vulkan drivers (`radv`, `anv`, `tu`, `hasvk`, `pvr`), GL/GBM format handling, and Intel `hwconfig` logic.
- **Integration role:** Connects low-level cache/resource lifecycle fixes to user-visible stability/perf (fd exhaustion, shader cache pressure).
- **Risks/quality signals:** Duplicate bug headlines again (fd/Shader cache lines repeated), indicating editorial noise; broad subsystem spread increases integration-test burden.
- **Study notes:** Track this file with 24.2.5/24.2.7 as a sequence: cache DB lifecycle hardening and Intel hardware-config path cleanup start here.

### `sources/graphics/mesa/docs/relnotes/24.2.7.rst`
- **Purpose:** Patch-release note for Mesa 24.2.7 (2024-11-13), bugfix-only.
- **Important symbols/config:** Standard API disclaimers + hashes; notable build/config fix: meson dependency addition for `wsi_common_x11.c` on non-DRM platforms.
- **Dependencies surfaced:** Compiler/backend correctness (`brw`, `aco`, `nir`), WSI/build-system (`meson`, X11), and multiple Vulkan driver state/cache fixes (`anv`, `radv`, `nvk`, `tu`).
- **Integration role:** Bridges runtime stability with CI/release operations (CI priority changes, known-failure annotations for lima).
- **Risks/quality signals:** Includes “Confidential issue #12092” without detail, so downstream triage must infer from neighboring commits/issues.
- **Study notes:** Important transition point: more explicit platform/build wiring and cache/flush correctness work that continues into 24.2.8+.

### `sources/graphics/mesa/docs/relnotes/24.2.8.rst`
- **Purpose:** Patch-release note for Mesa 24.2.8 (2024-11-28), concentrated on crash/artifact regressions.
- **Important symbols/config:** Standard API/hashes; many ANV/RADV game-specific issues, plus new RADV `drirc` behavior (“disable DCC for mips, enable for RDR2”).
- **Dependencies surfaced:** Video pipeline (`radv/video`, `gallium/vl`, `frontends/va`), shader IR optimizer internals (`nir_*`), and PanVK/Panfrost swapchain/layout work.
- **Integration role:** Acts as a stabilization release before 24.3.x, combining correctness in rendering, Vulkan sync/lifetime, and media format handling.
- **Risks/quality signals:** Heavy game-specific artifacts imply heuristic/workaround risk; confidential bug reference (`#11770`) limits external root-cause visibility.
- **Study notes:** DCC policy tuning and video-path fixes here are key precursors for later 24.3.x AMD/Intel workaround entries.

### `sources/graphics/mesa/docs/relnotes/24.3.1.rst`
- **Purpose:** First 24.3 patch note (2024-12-04), fixing regressions since 24.3.0.
- **Important symbols/config:** Same API baseline + checksums; notable revert (`gbm: mark surface buffers as explicit flushed`) and Wayland WSI timing/event fixes.
- **Dependencies surfaced:** `zink` primitive-ID pipeline, `nir` SSA dominance tests, Wayland WSI timing paths, Rusticl validation checks.
- **Integration role:** Early branch-stabilization checkpoint for 24.3, combining rendering correctness, compositor interop, and CI/megadriver build plumbing.
- **Risks/quality signals:** Early minor after .0 includes several cross-cutting regressions (fullscreen artifacts, dmabuf/CCS behavior), signaling high churn at branch cutover.
- **Study notes:** Compare with 24.2.8: many commits are forward/backports of late-24.2 fixes into 24.3 stable line.

### `sources/graphics/mesa/docs/relnotes/24.3.2.rst`
- **Purpose:** Mesa 24.3.2 patch note (2024-12-19) with performance, memory-leak, and compatibility fixes.
- **Important symbols/config:** Standard API/hashes; repeated Intel workaround policy via `drirc/anv: force_vk_vendor=-1` for specific titles; RADV Indiana Jones toggles.
- **Dependencies surfaced:** WSI threading/timing (`x11`, `wayland`), Intel hwconfig handling, ACO GFX12 optimizer constraints, VA frontend return-path/build portability.
- **Integration role:** Consolidates runtime reliability under real workloads (game launches, queue init, present-mode transitions) and compiler correctness.
- **Risks/quality signals:** Game-specific `drirc` toggles improve compatibility but can mask deeper vendor/app-detection fragility.
- **Study notes:** Key file for understanding policy-based mitigations (`force_vk_vendor`, DCC toggles, terminate-to-discard lowering) in stable maintenance.

### `sources/graphics/mesa/docs/relnotes/24.3.3.rst`
- **Purpose:** Mesa 24.3.3 patch note (2025-01-03), focused on targeted regressions and correctness fixes.
- **Important symbols/config:** Standard API text and hashes; bug list emphasizes gaming regressions (X1-85, X-Plane, Artifact Classic), plus VAAPI quality fixes.
- **Dependencies surfaced:** PanVK/CS robustness, Freedreno alignment paths, RADV DGC teardown, ANV index-buffer updates, ISL aux-surface policy.
- **Integration role:** Mid-cycle hardening drop reducing high-visibility regressions while tightening CI rules (`docs/ci: warnings as errors`).
- **Risks/quality signals:** Many hardware/game-specific reports imply potential edge-case coverage gaps across GPU generations.
- **Study notes:** Read with 24.3.2/24.3.4 to track Intel/AMD workaround lifecycle and regression closure velocity.

### `sources/graphics/mesa/docs/relnotes/24.3.4.rst`
- **Purpose:** Mesa 24.3.4 patch note (2025-01-22), broad bugfix release across build, runtime, video, and driver compatibility.
- **Important symbols/config:** Same API/hashes; notable platform/config items include 32-bit format fixups, GLX frontend-screen guards, macOS `applegl_create_display()` restoration, and explicit license/docs restructuring.
- **Dependencies surfaced:** Large surface area: `anv`, `radv`, `radeonsi`, `etnaviv`, `rusticl`, `lavapipe`, `svga`, VA-API threading/locking, and shader compiler hashing/cache keys.
- **Integration role:** Stabilization-heavy maintenance point: combines legal/docs hygiene, build portability, and critical runtime safety (UAF/race/mutex correctness).
- **Risks/quality signals:** Includes disabling/support-gating actions (`radv: disable GFX12+ support`, mark CDNA unsupported) which reduce breakage but may impact feature expectations.
- **Study notes:** High-value file for dependency governance: licensing cleanup + platform-specific restore paths indicate release engineering maturing alongside driver triage.
