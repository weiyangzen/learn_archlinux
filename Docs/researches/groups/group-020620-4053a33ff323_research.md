### `sources/graphics/mesa/docs/relnotes/22.1.0.rst`
- **Purpose:** Initial 22.1 development release notes (2022-05-18), setting expectations for instability and listing major feature/bugfix deltas.
- **Important symbols/config:** OpenGL 4.6 + Vulkan 1.2 baseline statements; SHA256 tarball checksum; explicit “OpenGL 4.6 only if requested at context creation”; large “New features” block (d3d12 GL4.2, Intel DG2, multiple Vulkan extensions).
- **Dependencies:** Relies on release-note RST structure, tarball naming, and commit/cherry-pick bookkeeping implied by contributor/change sections.
- **Integration role:** Canonical public changelog for packagers/users and downstream distros deciding adoption timing.
- **Risks:** Very large manual bug/changelog list risks duplication/typos and omission; version semantics can be misread if context-creation caveat is ignored.
- **Study notes:** Good anchor for tracking 22.1 branch scope; heavy activity in RADV/ANV/panfrost/zink/lavapipe.

### `sources/graphics/mesa/docs/relnotes/22.1.1.rst`
- **Purpose:** First 22.1 bugfix point release (2022-06-01).
- **Important symbols/config:** “New features: None”; SHA256 provided; OpenGL 4.6 and Vulkan 1.2 compatibility boilerplate unchanged.
- **Dependencies:** `.pick_status.json` update entries show backport workflow linkage.
- **Integration role:** Stabilization checkpoint for early 22.1 regressions (radv/anv/panfrost/nir/build issues).
- **Risks:** Short list may hide wider impact of foundational fixes (e.g., NIR phi lowering).
- **Study notes:** Transition from feature-heavy 22.1.0 to maintenance cadence starts here.

### `sources/graphics/mesa/docs/relnotes/22.1.2.rst`
- **Purpose:** Second 22.1 bugfix release (2022-06-16).
- **Important symbols/config:** “New features: None”; SHA256 present; Vulkan still declared as 1.2.
- **Dependencies:** Backport tracking via `.pick_status.json`; cross-driver fixes (panfrost, d3d12, iris, radeonsi, llvmpipe).
- **Integration role:** Documents regressions from 22.1.1 and platform-specific fixes (x32 FTBFS, random crashes/flicker).
- **Risks:** Repeated low-level compiler/runtime fixes suggest fragile interactions across drivers.
- **Study notes:** Notable for NIR and panfrost correctness fixes plus D3D12 compatibility cleanup.

### `sources/graphics/mesa/docs/relnotes/22.1.3.rst`
- **Purpose:** Third 22.1 bugfix release (2022-06-29).
- **Important symbols/config:** “New features: None”; SHA256 present; Vulkan 1.2 baseline retained.
- **Dependencies:** Includes reversions and CI/status updates; touches zink/anv/turnip/x11/wayland.
- **Integration role:** Continues regression control, especially around query/render correctness and X11 transfer paths.
- **Risks:** Revert entries indicate uncertainty around previous fixes; potential behavior churn.
- **Study notes:** Good file for studying iterative rollback patterns in stable branches.

### `sources/graphics/mesa/docs/relnotes/22.1.4.rst`
- **Purpose:** Fourth 22.1 bugfix release (2022-07-15).
- **Important symbols/config:** Single bug listed (r300 segfault); SHA256 present; still Vulkan 1.2.
- **Dependencies:** Mostly small targeted backports plus bookkeeping.
- **Integration role:** Narrow hotfix-style update with minimal scope expansion.
- **Risks:** Small issue list can underrepresent latent regressions not yet triaged.
- **Study notes:** Useful contrast against broader earlier 22.1.x notes.

### `sources/graphics/mesa/docs/relnotes/22.1.5.rst`
- **Purpose:** Fifth 22.1 bugfix release (2022-08-03).
- **Important symbols/config:** SHA256 present; Vulkan 1.2; fixes focus on radv/anv/zink/panfrost/llvmpipe.
- **Dependencies:** Stable-branch backporting and driver-specific CI expectations.
- **Integration role:** Addresses dynamic-state and conformance regressions (notably Intel + AMD Vulkan paths).
- **Risks:** Multiple graphics-state fixes imply high chance of edge-case regressions in pipeline state interactions.
- **Study notes:** Strong signal of cross-driver Vulkan state management hardening.

### `sources/graphics/mesa/docs/relnotes/22.1.6.rst`
- **Purpose:** Sixth 22.1 bugfix release (2022-09-22).
- **Important symbols/config:** SHA256 is `TBD`; one explicit bugfix theme (ANV sample locations); Vulkan 1.2 statement.
- **Dependencies:** Minimal change set and release-note plumbing.
- **Integration role:** Micro-release for a specific correctness issue.
- **Risks:** `TBD` checksum is a packaging/verifiability risk if not updated before distribution.
- **Study notes:** Demonstrates minimal emergency-point-release pattern.

### `sources/graphics/mesa/docs/relnotes/22.1.7.rst`
- **Purpose:** Seventh 22.1 bugfix release (2022-09-22), immediately after 22.1.6.
- **Important symbols/config:** Vulkan baseline changes to **1.3**; SHA256 still `TBD`; multiple crash/regression items across r300/radeonsi/anv/turnip/freedreno.
- **Dependencies:** Includes `gen_release_notes.py` change to advertised Vulkan version.
- **Integration role:** Corrective follow-up release and branch metadata update.
- **Risks:** Same-day back-to-back release plus missing checksum suggests release-process pressure.
- **Study notes:** Important pivot point where 22.1 branch notes advertise Vulkan 1.3.

### `sources/graphics/mesa/docs/relnotes/22.2.1.rst`
- **Purpose:** First 22.2 bugfix release (2022-10-11).
- **Important symbols/config:** Vulkan 1.3 baseline; SHA256 present; “New features: None.”
- **Dependencies:** `.pick_status.json` + docs index maintenance; broad driver backports (radv/r600/turnip/iris/anv/zink/lavapipe).
- **Integration role:** Early stabilization of new minor branch.
- **Risks:** Mixed RT/render correctness and hangs suggest high-complexity code paths in flight.
- **Study notes:** Good starting point for 22.2 regression tracking.

### `sources/graphics/mesa/docs/relnotes/22.2.2.rst`
- **Purpose:** Second 22.2 bugfix release (2022-10-19).
- **Important symbols/config:** Vulkan 1.3, SHA256 present; no new features.
- **Dependencies:** Stable backports with emphasis on zink/radv/anv/r300/nouveau/virgl.
- **Integration role:** Rapid follow-up addressing crashes/color/capability mismatches.
- **Risks:** Frequent cap/feature-flag fixes indicate potential API exposure mismatches.
- **Study notes:** Useful for analyzing feature-advertisement correctness vs implementation readiness.

### `sources/graphics/mesa/docs/relnotes/22.2.3.rst`
- **Purpose:** Third 22.2 bugfix release (2022-11-07).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; bug list includes GL and Vulkan regressions.
- **Dependencies:** Continued `.pick_status.json` flow and per-driver backports.
- **Integration role:** Mid-cycle bugfix aggregation across panfrost/r300/radeonsi/radv/intel.
- **Risks:** Mixed frontend/backend fixes (VA, shader compiler, driver runtime) can have broad blast radius.
- **Study notes:** Highlights interaction between shader IR fixes and runtime behavior.

### `sources/graphics/mesa/docs/relnotes/22.2.4.rst`
- **Purpose:** Fourth 22.2 bugfix release (2022-11-16).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; issues include DXVK/radv, panfrost regressions, clover windows naming.
- **Dependencies:** CI infra changes and many low-level fixes (NIR, ACO, WSI, zink memory handling).
- **Integration role:** Significant regression-correction wave shortly after 22.2.3.
- **Risks:** Memory/layout/barrier fixes imply subtle correctness hazards if partially backported.
- **Study notes:** Strong example of stable branch handling for intertwined GPU/compiler regressions.

### `sources/graphics/mesa/docs/relnotes/22.3.1.rst`
- **Purpose:** First 22.3 bugfix release (2022-12-14).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; substantial ANV/RADV RT-related fixes.
- **Dependencies:** New 22.3 branch stabilization plus release-note/index updates.
- **Integration role:** Establishes early reliability baseline for 22.3 users.
- **Risks:** Ray tracing and robustness fixes touch high-risk synchronization/validation paths.
- **Study notes:** Good file for tracking Intel+AMD RT maturity issues.

### `sources/graphics/mesa/docs/relnotes/22.3.2.rst`
- **Purpose:** Second 22.3 bugfix release (2022-12-29).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; addresses segmentation faults, RT hangs, LLVM static-linking issues.
- **Dependencies:** Includes OpenCL/clover/static LLVM linkage concerns, plus v3dv/radv/anv fixes.
- **Integration role:** Corrects both runtime regressions and build-system integration breakages.
- **Risks:** Build/link fixes can be distro-sensitive; runtime RT fixes may vary by hardware generation.
- **Study notes:** Cross-cutting release touching compiler toolchain and driver runtime.

### `sources/graphics/mesa/docs/relnotes/22.3.3.rst`
- **Purpose:** Third 22.3 bugfix release (2023-01-11).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; notable glthread regressions and radv barrier init bug.
- **Dependencies:** `gen_release_notes.py` robustness improvements appear in change list.
- **Integration role:** Stability update with both GPU-driver and release-tooling fixes.
- **Risks:** glthread-related fixes imply possible threading/state tracking fragility across OpenGL workloads.
- **Study notes:** Useful when studying interactions between driver behavior and `mesa_glthread`.

### `sources/graphics/mesa/docs/relnotes/22.3.4.rst`
- **Purpose:** Fourth 22.3 bugfix release (2023-01-26).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; includes zink assertion fixes and RADV swapchain image-creation implementation fixes.
- **Dependencies:** Heavy WSI/zink/radv/lavapipe interplay; docs generator now includes links.
- **Integration role:** Stabilizes memory/layout/resource management in Vulkan-facing paths.
- **Risks:** Assertions and swapchain/import/export fixes suggest prior undefined behavior in edge resource paths.
- **Study notes:** Strong case study for WSI/resource-lifetime complexity.

### `sources/graphics/mesa/docs/relnotes/22.3.5.rst`
- **Purpose:** Fifth 22.3 bugfix release (2023-02-08).
- **Important symbols/config:** Vulkan 1.3; SHA256 present; includes eglGetMscRateANGLE multi-monitor rework and major GFX11/radv/radeonsi fixes.
- **Dependencies:** Loader/EGL/Kopper integration plus AMD architecture split (GFX1103 variants).
- **Integration role:** Performance/correctness patch set for desktop gaming and presentation timing paths.
- **Risks:** Reverts and architecture-specific fixes indicate instability in newly enabled defaults/workarounds.
- **Study notes:** Important for understanding display timing API correctness and GFX11 churn.

### `sources/graphics/mesa/docs/relnotes/22.3.6.rst`
- **Purpose:** Sixth 22.3 bugfix release (2023-02-22).
- **Important symbols/config:** Vulkan 1.3; SHA256 path oddly includes `builddir/meson-dist/...` (format inconsistency vs earlier notes).
- **Dependencies:** Continues cross-driver fixes (ANV/HASVK/Turnip/RADV/Zink/Crocus/Lima).
- **Integration role:** Latest maintenance point in this set; resolves device-loss/render/access-mask issues and memory leaks.
- **Risks:** Nonstandard checksum line format may confuse tooling expecting plain tarball name; many synchronization/access-mask fixes are high sensitivity.
- **Study notes:** Good endpoint for 22.3.x stabilization trajectory; shows ongoing balance of runtime correctness + release hygiene.
