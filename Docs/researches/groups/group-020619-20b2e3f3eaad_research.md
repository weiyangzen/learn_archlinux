## `sources/graphics/mesa/docs/relnotes/21.3.8.rst`

- **Purpose:** Patch release notes for Mesa `21.3.8` (2022-03-18), documenting post-`21.3.7` fixes on the stable 21.3 branch.
- **Important symbols/config:** Declares OpenGL/Vulkan API level language, release artifact checksum (`mesa-21.3.8.tar.xz`), `New features: None`, curated bug list, and backport commit ledger by author.
- **Dependencies:** Depends on Mesa release process metadata (`.pick_status.json`, release tarball generation, driver feature matrices).
- **Integration role:** Serves as user-facing changelog + maintainer backport trace for distro packagers and regression triage.
- **Risks:** Very long commit lists can obscure high-impact regressions; duplicated/ambiguous bug titles reduce traceability to issue IDs.
- **Study notes:** Strong concentration in `radv/anv/zink/panfrost/ir3`; includes policy-level change (`meson amber option`) and many branch bookkeeping entries.

## `sources/graphics/mesa/docs/relnotes/21.3.9.rst`

- **Purpose:** Final listed 21.3.x bugfix notes here (2022-06-08), covering fixes after `21.3.8`.
- **Important symbols/config:** Stable template fields, checksum, no new features, short bug list (MSVC x86 build regression + radeonsi crash), targeted reverts.
- **Dependencies:** Uses same release-note schema and backport tracking workflow as other stable notes.
- **Integration role:** Minimal delta release communication for downstreams validating late 21.3 stability.
- **Risks:** Sparse bug section may underrepresent practical impact unless readers inspect commit list.
- **Study notes:** Notable density around `intel/perf`, `anv`, `zink`, and one explicit GLX revert in stable branch.

## `sources/graphics/mesa/docs/relnotes/22.0.0.rst`

- **Purpose:** Major development release notes for Mesa `22.0.0` (2022-03-09), including new features and a very large fix/backport surface.
- **Important symbols/config:** Development-release warning, checksum, extensive `New features` (dynamic rendering, Vulkan 1.3 on RADV/ANV, sparse texture work, d3d12 GLES3.1, OpenSWR move), massive bug and change inventory.
- **Dependencies:** Pulls from broad subsystem churn (core Mesa, Gallium, Vulkan runtime, driver backends, CI/tooling, docs, meson constraints).
- **Integration role:** Branch transition anchor from 21.x to 22.0; canonical reference for feature enablement and removals (classic drivers/OpenSWR path changes).
- **Risks:** Scale and breadth imply high regression potential; mixed refactors + feature landings complicate bisecting.
- **Study notes:** Key themes: Vulkan runtime unification, Intel/ANV mesh+sync evolution, RADV synchronization2/1.3, zink expansion, major cleanup/removal in legacy code paths.

## `sources/graphics/mesa/docs/relnotes/22.0.1.rst`

- **Purpose:** First 22.0 bugfix follow-up (2022-03-29) for issues found after `22.0.0`.
- **Important symbols/config:** Standard stable-note template, checksum, no new features, compact bug list including freedreno and MSVC/radeonsi regressions.
- **Dependencies:** Backports selected from mainline into 22.0 branch; includes release tooling (`pick` workflow) updates.
- **Integration role:** Stabilization checkpoint after a large .0 release.
- **Risks:** Contains both driver fixes and release-tooling edits; tooling commits in relnotes can distract from runtime-critical changes.
- **Study notes:** High-value fixes cluster in `anv/lavapipe/zink/llvmpipe/panfrost`; includes DG2 workarounds and AMD gfx1036/1037 enablement.

## `sources/graphics/mesa/docs/relnotes/22.0.2.rst`

- **Purpose:** Second 22.0 stable patch notes (2022-04-21), addressing a broad bug spread.
- **Important symbols/config:** Standard headers/checksum; bug list spans Vulkan sync/timeouts, Intel rendering/compiler faults, panfrost memory behavior, RADV/NIR validation, r300 artifacts.
- **Dependencies:** Heavy reliance on NIR/compiler correctness, Vulkan WSI/sync paths, and per-driver backports.
- **Integration role:** Continues hardening across Vulkan and classic Gallium drivers after 22.0 adoption widened.
- **Risks:** Cross-cutting fixes in NIR/spirv/compiler layers can have multi-driver side effects.
- **Study notes:** Useful for studying “shared IR bug -> many drivers affected” patterns (NIR, linker, lower_tex/lower_int64, indirect draw helpers).

## `sources/graphics/mesa/docs/relnotes/22.0.3.rst`

- **Purpose:** Third 22.0 bugfix release notes (2022-05-04) with regression cleanup.
- **Important symbols/config:** Same template/checksum; bug list highlights freedreno/turnip issues, RADV/ACO XFB and corruption reports, Intel arithmetic regressions, WSI fd growth.
- **Dependencies:** Depends on correctness of Vulkan sync wrappers, IR transforms (`nir_opt_if` class), and AMD surface equations.
- **Integration role:** Mid-cycle correction for rendering correctness and synchronization/resource-management regressions.
- **Risks:** Includes concurrency/race and assertion-class fixes (amdgpu/addrlib, sync fd behavior), often fragile and hardware-specific.
- **Study notes:** Watch interplay between compiler/NIR changes and observable game regressions (Grid Autosport, Quake 2 RTX, Rage 2).

## `sources/graphics/mesa/docs/relnotes/22.0.4.rst`

- **Purpose:** Fourth 22.0 stable patch notes (2022-05-19), focused on targeted regressions.
- **Important symbols/config:** Standard metadata; bug list includes Turnip crash, RADV DCC artifact case, RX 5700XT crash, and clover opaque pointer assert.
- **Dependencies:** Involves Vulkan drivers (`tu`, `radv`, `anv`) plus panfrost/NIR and clover LLVM compatibility.
- **Integration role:** Short-cycle stability pass with emphasis on GPU-specific crash/corruption fixes and LLVM toolchain compatibility.
- **Risks:** DCC/wave32 and sparse/binding-path fixes are performance-sensitive; subtle behavior changes possible.
- **Study notes:** Good snapshot of how stable branches absorb both runtime and build-system/toolchain breakages.

## `sources/graphics/mesa/docs/relnotes/22.0.5.rst`

- **Purpose:** Fifth 22.0 patch release notes (2022-06-01), continued bugfix-only stabilization.
- **Important symbols/config:** Same structure/checksum; bug list covers NIR phi-lowering assert, sparc build break, GTK3 aborts, RADV conditional rendering, ANV line issue, panfrost rendering issues.
- **Dependencies:** Touches ACO/NIR, meson/build metadata, ANV, RADV, panfrost, zink, and GLX/radeonsi paths.
- **Integration role:** Late 22.0 maintenance update reducing crash/assert and portability issues.
- **Risks:** Compiler/register-lowering fixes can alter generated code broadly; small-looking relnote entries may hide impactful backend changes.
- **Study notes:** Recurrent themes: NIR robustness, zink resource validation behavior, and platform/build portability (sparc/editorconfig/build-id).
