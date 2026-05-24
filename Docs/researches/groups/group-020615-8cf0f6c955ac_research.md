## `sources/graphics/mesa/docs/relnotes/20.3.0.rst`
- **Purpose:** Initial 20.3 development release note (dated 2020-12-03), documenting the feature baseline, known fixes, and full contributor/backport history for the 20.3 branch start.
- **Important symbols/configuration:** States OpenGL 4.6 and Vulkan 1.2 API support with driver-dependent reported versions; includes tarball SHA256 (`2999738e...`); records many new extension toggles (`GLX_EXT_swap_control`, `VK_KHR_shader_terminate_invocation`, `GL_NV_half_float`, etc.).
- **Dependencies:** Tied to Mesa driver families and subsystems (RADV/ANV/iris/radeonsi/panfrost/v3dv/zink/turnip/lavapipe, NIR/SPIR-V/ACO/LLVM, CI and driconf infrastructure).
- **Integration role:** Canonical changelog input for distro packagers, regression triage, and release engineering; also signals major architectural movement (notably early `v3dv` bring-up and broad NIR/driver plumbing changes).
- **Risks:** Very large hand-maintained list increases risk of duplicates, stale bug text, typo drift, and difficult root-cause traceability without commit cross-links.
- **Study notes:** High-value file for mapping 20.3-era architecture shifts; treat as “branch genesis” and compare subsequent point releases for regression fallout.

## `sources/graphics/mesa/docs/relnotes/20.3.1.rst`
- **Purpose:** First 20.3 bugfix release note (2020-12-16), focused on stabilization after 20.3.0.
- **Important symbols/configuration:** No new features; OpenGL/Vulkan capability statements repeated; SHA256 `af751b49...`; bug list highlights regressions in iris/radeonsi/zink/radv/turnip and CI.
- **Dependencies:** Uses same release-note template and `.pick_status.json` tracking flow; depends on fast backports across multiple drivers.
- **Integration role:** Marks first post-release hardening wave and identifies immediately visible regressions for downstream users.
- **Risks:** Short bug descriptions without subsystem detail can hide impact scope; repeated “known issue” style entries may under-specify reproducer context.
- **Study notes:** Useful for identifying which 20.3.0 changes destabilized quickly (especially Intel and AMD paths).

## `sources/graphics/mesa/docs/relnotes/20.3.2.rst`
- **Purpose:** Second bugfix release note (2020-12-30), continuing regression cleanup.
- **Important symbols/configuration:** No new features; SHA256 `cce001b6...`; key fixes include SPIR-V/OpenGL `OpArrayLength`, framebuffer completeness checks, and ACO phi/RA correctness.
- **Dependencies:** Strong reliance on compiler stack components (SPIR-V translator, NIR optimization passes, ACO register allocation) plus turnip/freedreno correctness fixes.
- **Integration role:** Connects user-facing breakages to core compiler/frontend fixes, not just driver-local patches.
- **Risks:** Compiler-level fixes can have broad behavioral side effects across drivers; release notes do not encode test coverage breadth.
- **Study notes:** Good checkpoint for SPIR-V/NIR correctness evolution in late 2020.

## `sources/graphics/mesa/docs/relnotes/20.3.3.rst`
- **Purpose:** Third bugfix release note (2021-01-13) with continued stability and correctness fixes.
- **Important symbols/configuration:** No new features; SHA256 `f74e212d...`; notable items include NIR algebraic NaN/-0 behavior fixes, RADV workaround toggles (`RADV_DEBUG=invariantgeom`), and gallium NIR-to-TGSI leak/UBO fixes.
- **Dependencies:** Cross-cuts Vulkan utility layers (`device-select`, `overlay`), NIR algebraic passes, ACO address handling, and gallium state tracking.
- **Integration role:** Captures correctness-sensitive math and state-management fixes likely to affect rendering determinism.
- **Risks:** Subtle shader/algebraic fixes may alter long-standing behavior in edge cases; typo-level inconsistencies (`overay`) show manual-edit fragility.
- **Study notes:** Important for tracing “visual artifact” regressions to optimizer behavior rather than hardware-specific code alone.

## `sources/graphics/mesa/docs/relnotes/20.3.4.rst`
- **Purpose:** Fourth bugfix release note (2021-01-29), with emphasis on Intel Vulkan/OpenGL regressions plus portability fixes.
- **Important symbols/configuration:** No new features; SHA256 `dc21a987...`; includes macOS timing/libunwind compatibility fixes, ANV stencil/AUX correctness, zink feature-cap gating, and protected-content handling corrections.
- **Dependencies:** ANV/iris + NIR/SPIR-V pipeline, zink feature negotiation, EGL protected-content paths, platform toolchain/runtime APIs.
- **Integration role:** Stabilizes cross-platform build/runtime behavior while tightening feature exposure correctness.
- **Risks:** Feature-cap mismatches (reported vs actual support) can cause app-level misbehavior; protected-content path mistakes can be high-impact for media stacks.
- **Study notes:** Good file for studying platform portability and capability-advertisement discipline in Mesa point releases.

## `sources/graphics/mesa/docs/relnotes/20.3.5.rst`
- **Purpose:** Fifth bugfix release note (2021-03-24), broad regression/performance cleanup later in the 20.3 lifecycle.
- **Important symbols/configuration:** No new features; SHA256 `909a72df...`; many RADV/ACO fixes (descriptor layout hashing, VRAM policy, robustness exposure, WGP/WQM behavior), plus ANV queue/timeline correctness and panfrost/lima/zink/st fixes.
- **Dependencies:** Heavy interaction among RADV winsys, ACO optimizer/RA, Vulkan device-select layer, Mesa state tracker, and Gallium plumbing.
- **Integration role:** Late-branch consolidation release addressing real-game regressions, hangs, and overhead issues reported by users.
- **Risks:** Late-cycle performance/robustness fixes can be sensitive to hardware generation differences; several entries target edge synchronization and memory-model behavior.
- **Study notes:** Treat as “maturity snapshot” of 20.3 branch stability work, especially for RADV/ACO regression patterns.
