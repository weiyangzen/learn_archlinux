## `sources/graphics/mesa/docs/relnotes/26.0.0.rst`

- **Purpose:** Initial 26.0 development release note (dated 2026-02-11), documenting new capabilities, known fixes, and the full contributor/backport surface for the branch point.
- **Important symbols/configuration:** Declares API targets (`OpenGL 4.6`, `Vulkan 1.4`) with driver-dependent reported versions; explicitly states OpenGL 4.6 requires request at context creation; includes release artifact hashes (`SHA256`, `SHA512`) for `mesa-26.0.0.tar.xz`.
- **Dependencies:** Depends on correctness of extension exposure per driver (ANV, RADV, NVK, panvk, pvr, tu, hasvk, lavapipe, HK), CI status, and stable-pick machinery (`.pick_status.json`, release tooling entries visible in change log).
- **Integration role:** Canonical release-engineering reference for packagers, downstream bug triage, and API/extension support baselining at 26.0 start.
- **Risks:** Very large bug/change lists increase curation risk (duplication, typo, stale status, ambiguous bug wording); per-driver feature statements can be misread as global support.
- **Study notes:** This file is a strong map of active subsystems in 26.0.0 (notably `radv`, `anv`, `panvk`, `tu`, `pvr`, `nir/aco`); useful for hotspot analysis and regression lineage.

## `sources/graphics/mesa/docs/relnotes/26.0.1.rst`

- **Purpose:** First stable bugfix release for 26.0 (dated 2026-02-25), explicitly “bug fix only”.
- **Important symbols/configuration:** Retains same API-capability disclaimers and checksum fields; `New features: None`; bug list focuses on regressions and build/runtime failures (ANV, RADV, radeonsi, turnip, venus, lavapipe/intel perf).
- **Dependencies:** Backports from mainline plus stable branch pick workflow (`.pick_status.json` updates); release-note generation tooling compatibility (`python 3.14` fix in `bin/gen_release_notes`).
- **Integration role:** Stabilization checkpoint after 26.0.0, narrowing high-impact regressions while preserving feature surface.
- **Risks:** Small release window can leave partial subsystem fixes (e.g., platform-specific paths) and potential follow-on regressions.
- **Study notes:** Compare with 26.0.0 bug list to trace which issues were prioritized immediately versus deferred to later point releases.

## `sources/graphics/mesa/docs/relnotes/26.0.2.rst`

- **Purpose:** Second 26.0 bugfix release (dated 2026-03-12), continuing regression cleanup.
- **Important symbols/configuration:** `New features: None`; includes classic API/version caveats and tarball hashes; bug list includes build breaks (`glx_screen.frontend_screen`), driver regressions (A770, RDNA4, panfrost bi), and GL/Gallium issues.
- **Dependencies:** Cross-cutting fixes touch `glx/egl/wsi`, `radv/radeonsi`, `pan/bi`, `tu/ir3`, `spirv/nir`; relies on consistency between frontend and driver-side assumptions.
- **Integration role:** Mid-cycle hardening release reducing correctness/build blockers across multiple vendors and backends.
- **Risks:** Broad cross-subsystem touchpoints raise interaction risk (especially `nir/spirv` and WSI/frontend changes).
- **Study notes:** Good candidate for “regression class” tagging: build-system regressions, shader compiler regressions, and queue/layout sync regressions appear repeatedly.

## `sources/graphics/mesa/docs/relnotes/26.0.3.rst`

- **Purpose:** Fast-follow bugfix release (dated 2026-03-18) for urgent regressions after 26.0.2.
- **Important symbols/configuration:** `New features: None`; bug list is short and severity-focused (hard lock on `rv350`, turnip crash, lavapipe crash, zink mesh shader breakage).
- **Dependencies:** Fixes land in focused areas (`vtn`, `tu/kgsl`, `radv/video`, `zink/mesa/st`, `pan/compiler`, `freedreno`, `venus`).
- **Integration role:** Rapid stabilization patch, likely intended to unblock high-impact crashes/hangs rather than broad cleanup.
- **Risks:** Short-cycle releases can under-test secondary paths while addressing urgent failures.
- **Study notes:** Useful to study how quickly mesh-shader and RT-related regressions were patched in stable; indicates high churn in those areas.

## `sources/graphics/mesa/docs/relnotes/26.0.4.rst`

- **Purpose:** Fourth 26.0 bugfix release (dated 2026-04-01), with another wide regression sweep.
- **Important symbols/configuration:** Same API/version caveats and checksum pattern; `New features: None`; bug list covers HiZ artifacts, RADV RT correctness, nouveau sample-location crash, ANV game regressions, build regressions, and venus/wsi assertion failures.
- **Dependencies:** Heavy reliance on shader/compiler (`nir`, `nak`, `brw`), driver stacks (`anv`, `radv`, `radeonsi`, `panfrost/panvk`, `pvr`, `nvk`, `tu`), and WSI/frontend correctness.
- **Integration role:** Consolidates post-26.0.3 fixes into a broader stability pass, important for downstream distros tracking 26.0.x.
- **Risks:** Continued volume of point-release fixes suggests persistent regression pressure in rapidly evolving paths (RT, mesh/task, WSI, memory/barrier handling).
- **Study notes:** Track recurring themes across 26.0.1–26.0.4: dual-source blend correctness, mesh/task interactions, cache/barrier synchronization, and platform-specific WSI edge cases.
