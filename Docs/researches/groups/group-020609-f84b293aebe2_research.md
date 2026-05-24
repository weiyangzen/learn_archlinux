## `sources/graphics/mesa/docs/relnotes/18.2.0.rst`
- **Purpose:** Initial 18.2 development release note; establishes branch baseline and risk posture (not yet “stable”).
- **Important symbols/config:** OpenGL 4.5 context/version caveat; large feature list (`GL_ARB_*`, `GL_NV_*`, `GL_ANDROID_*`), Wayland split (`libwayland-egl` removed from Mesa), SHA256 tarball hashes.
- **Dependencies/integration:** Ties Mesa release process to Wayland >= 1.15 packaging, per-driver capability exposure (radeonsi, virgl, i965, nvc0), and freedesktop bug tracker references.
- **Risks/study notes:** Very broad bug list implies high churn area mapping (shader compiler, Vulkan RADV/ANV, Intel hangs, build/tarball issues); use as a “root index” for 18.2 regression archaeology.

## `sources/graphics/mesa/docs/relnotes/18.2.1.rst`
- **Purpose:** First 18.2.x stabilization release.
- **Important symbols/config:** “New features: None”; change log is commit-attribution heavy (not just bug IDs), including Vulkan header/XML bump and UUID/cache fixes.
- **Dependencies/integration:** Strong ties to Meson build correctness, LLVM compatibility, and RADV/ANV behavior under DXVK/Wine workloads.
- **Risks/study notes:** Reverts in GLSL preprocessing show fragile parser/preprocessor area; good file for identifying early stable-branch cherry-pick policy patterns.

## `sources/graphics/mesa/docs/relnotes/18.2.2.rst`
- **Purpose:** Incremental bug-fix release on top of 18.2.1.
- **Important symbols/config:** No new features; fixes include Vulkan WSI/display robustness and conditional randr lease behavior for older `libxcb`.
- **Dependencies/integration:** Integrates with distro toolchains (Debian Stretch/xcb), Gallium/Nine, RADV, and Broadcom VC4/V3D.
- **Risks/study notes:** Useful for tracking environment-conditional fixes (library version gating) versus core rendering bugs.

## `sources/graphics/mesa/docs/relnotes/18.2.3.rst`
- **Purpose:** Continued 18.2 branch hardening.
- **Important symbols/config:** Fixes around GS emit behavior, EGL no-op semantics for non-window surfaces, disk-cache/build-id policy updates.
- **Dependencies/integration:** Cross-cuts Mesa core, NIR, Intel/ANV, RADV, Virgl, and Meson platform constraints (EGL not on Windows/macOS).
- **Risks/study notes:** Multiple no-op/teardown fixes indicate lifetime/state-machine hazards; good reference for API-behavior edge cases.

## `sources/graphics/mesa/docs/relnotes/18.2.4.rst`
- **Purpose:** 18.2 bug-fix release focused on lockups/build issues.
- **Important symbols/config:** Includes LLVM 7 compatibility fixes (SWR), RADV event sync changes, and explicit shared-memory/stencil fixes.
- **Dependencies/integration:** Depends on LLVM toolchain behavior, Meson feature gating, and per-arch driver backends.
- **Risks/study notes:** Header sentence says “fixes bugs found since the 18.2.4 release” (likely typo for 18.2.3); note as documentation quality anomaly.

## `sources/graphics/mesa/docs/relnotes/18.2.5.rst`
- **Purpose:** Stabilization with notable build/install correctness work.
- **Important symbols/config:** `KHR/khrplatform.h` installation fixes (configure + meson), SSE/32-bit linking fixes, GLSL varying/link fixes.
- **Dependencies/integration:** Impacts packaging pipelines, Nine ABI correctness, Wayland EGL resize path, and RADV feature exposure logic.
- **Risks/study notes:** Good file for studying dual build-system parity (autotools vs meson) and header-install regressions.

## `sources/graphics/mesa/docs/relnotes/18.2.6.rst`
- **Purpose:** Bug-fix release with memory/lifetime and build hygiene focus.
- **Important symbols/config:** Transform feedback UAF fixes, `libglapi` symbol visibility corrections, explicit Meson behavior changes.
- **Dependencies/integration:** Touches Intel i965, RADV metadata descriptors, Gallium reference counting, CI/travis dependencies.
- **Risks/study notes:** High signal for resource lifetime bugs and “exports internal API” class regressions.

## `sources/graphics/mesa/docs/relnotes/18.2.7.rst`
- **Purpose:** Stability release targeting Vulkan query/copy synchronization and leak cleanup.
- **Important symbols/config:** RADV timestamp/query waits, ANV query copy flush ordering, virgl command-buffer sizing.
- **Dependencies/integration:** Strong interplay with DXVK/VKD3D test surfaces, Android WSI handling, and Wayland EGL failure paths.
- **Risks/study notes:** Use to trace GPU hang fixes tied to synchronization semantics, especially query pool operations.

## `sources/graphics/mesa/docs/relnotes/18.2.8.rst`
- **Purpose:** Final 18.2.x cadence release before 18.3 stabilization overlap.
- **Important symbols/config:** Vulkan CTS and VKD3D regressions, PCI ID updates, NIR copy-prop and constant-folding fixes.
- **Dependencies/integration:** Meson portability (ppc64le/libsensors), ANV partial resolve behavior, RADV stencil/image index handling.
- **Risks/study notes:** Good map of late-branch conformance fixes and “stable backport with cherry-ignore” mechanics.

## `sources/graphics/mesa/docs/relnotes/18.3.0.rst`
- **Purpose:** New 18.3 development release introducing feature set expansion.
- **Important symbols/config:** New GL/EGL features (`GL_AMD_*`, `GL_EXT_*`, `EGL_EXT_device_*`), Wayland `libwayland-egl` removal note repeated, large bug tracker rollup.
- **Dependencies/integration:** Broad integration across Gallium, i965, RADV/ANV, build systems, and app compatibility workarounds.
- **Risks/study notes:** `Changes` section is `TBD`; this file is feature/bug catalog, not final curated changelog.

## `sources/graphics/mesa/docs/relnotes/18.3.1.rst`
- **Purpose:** Minimal point release immediately after 18.3.0.
- **Important symbols/config:** “Bug fixes: None”; only checksum/version updates plus disabling `VK_EXT_pci_bus_info` for ANV/RADV.
- **Dependencies/integration:** Vulkan extension advertisement policy adjustment.
- **Risks/study notes:** Useful as a marker for extension enable/disable reversals independent of large patchsets.

## `sources/graphics/mesa/docs/relnotes/18.3.2.rst`
- **Purpose:** Substantial 18.3 bug-fix rollup.
- **Important symbols/config:** Fixes span Vulkan CTS, NIR copy-prop regression, Blender/GPU hangs, ppc64le build constraints.
- **Dependencies/integration:** Integrates many prior 18.2.8-era fixes plus additional Intel/RADV/virgl/meson work.
- **Risks/study notes:** Good candidate for studying stable branch backport aggregation and overlap between release lines.

## `sources/graphics/mesa/docs/relnotes/18.3.3.rst`
- **Purpose:** Ongoing stabilization with shader/link and RADV reliability fixes.
- **Important symbols/config:** Includes `glLinkProgram` latency fix area, RADV freeze bugs, SWR/ICC build checks.
- **Dependencies/integration:** Build-system diagnostics, putimageshm2 path additions (GLX/DRI/gallium), ANV binding fixes.
- **Risks/study notes:** Strong example of mixed runtime + build regression handling in one point release.

## `sources/graphics/mesa/docs/relnotes/18.3.4.rst`
- **Purpose:** Bug-fix release focused on regressions and assertion failures.
- **Important symbols/config:** Includes `nir_instr_as_deref` assertion fix path, DXVK regressions, Vulkan crash fallout from 19.0.0-rc1.
- **Dependencies/integration:** ANV/RADV, freedreno, VA-API profile reporting, Wayland PRIME/offload format negotiation.
- **Risks/study notes:** Highlights cross-branch regression spillover (master/RC affecting stable users).

## `sources/graphics/mesa/docs/relnotes/18.3.5.rst`
- **Purpose:** Large maintenance release with broad bug surface.
- **Important symbols/config:** Many driconf/game workarounds (Civ6, overlay/font issues), scissor/primitive restart fixes, descriptor and HTILE correctness.
- **Dependencies/integration:** Heavy interaction with Wine/DXVK/Vulkan CTS, Meson path handling, Intel and AMD compiler paths.
- **Risks/study notes:** Useful for workload-specific workaround analysis and policy around enabling NIR per-app.

## `sources/graphics/mesa/docs/relnotes/18.3.6.rst`
- **Purpose:** Late 18.3 stabilization release.
- **Important symbols/config:** Meson RPATH stripping, `DESTDIR=''` installer fix, ARB fragment interlock gating by generation, RT flush flags.
- **Dependencies/integration:** Packaging/install tooling, GLSL linker invariance behavior, RADV depth-stencil GENERAL layout regression.
- **Risks/study notes:** Good final checkpoint for 18.3 lifecycle quality gates (installability + conformance + crash fixes).

## `sources/graphics/mesa/docs/relnotes/19.0.0.rst`
- **Purpose:** Major 19.0 development release note with very broad feature and fix scope.
- **Important symbols/config:** New GL/VK features, huge bug-fix matrix, extensive per-author changes; includes `Release Notes / TBD`.
- **Dependencies/integration:** Captures wide subsystem integration: NIR evolution, Vulkan extensions, build migration (Meson/autotools/scons), many drivers.
- **Risks/study notes:** `TBD` date and extremely long `Changes` list make it both canonical and noisy; treat as historical index, not a concise migration guide.

## `sources/graphics/mesa/docs/relnotes/19.0.1.rst`
- **Purpose:** First 19.0.x bug-fix release.
- **Important symbols/config:** Fixes mirror late 18.3.6 concerns (DESTDIR, meson build errors, interlock gating, UUID handling).
- **Dependencies/integration:** ANV/RADV memory handling around `spirv_to_nir`, installer scripts, build portability.
- **Risks/study notes:** Shows immediate post-major stabilization via selective backports and small reverts.

## `sources/graphics/mesa/docs/relnotes/19.0.2.rst`
- **Purpose:** Bug-fix release targeting packaging and decode/render regressions.
- **Important symbols/config:** “New features” section present but effectively empty; focuses on RPATH stripping, VA-API decode artifacts, HTILE handling.
- **Dependencies/integration:** Meson megadriver packaging, Radeon VCN decode path, RADV conditional metadata updates.
- **Risks/study notes:** Watch for documentation structure inconsistencies (empty feature section) when auto-parsing notes.

## `sources/graphics/mesa/docs/relnotes/19.0.3.rst`
- **Purpose:** Incremental bug-fix release.
- **Important symbols/config:** Fixes include megadriver symlink cleanup, fence fd checks, NIR struct deref offset correction.
- **Dependencies/integration:** Meson install symlink behavior, virgl fencing, Intel/ANV pipeline state fixes.
- **Risks/study notes:** Intro text has typo “since the l9.0.2 release”; useful to flag OCR/typing errors in release-doc datasets.

## `sources/graphics/mesa/docs/relnotes/19.0.4.rst`
- **Purpose:** Stability release with multiple regressions affecting Wine/GLX/Vulkan.
- **Important symbols/config:** Temporary enable/disable churn around descriptor indexing capabilities; GLX synthetic error handling reverted.
- **Dependencies/integration:** Wayland WSI acquire semantics, GLX behavior critical to Wine, RADV GFX9 workarounds.
- **Risks/study notes:** Demonstrates fast revert cycles when compatibility regressions hit popular game stacks.

## `sources/graphics/mesa/docs/relnotes/19.0.5.rst`
- **Purpose:** Bug-fix release for runtime crashes and symbol/export issues.
- **Important symbols/config:** OSMesa Gallium symbol exposure fix, HEVC decode crash fixes, RADV game workaround additions.
- **Dependencies/integration:** Meson `glapi` exposure through OSMesa, Intel FS RA fixes, AMD video and Vulkan paths.
- **Risks/study notes:** Includes revert-of-revert patterns (softpipe buffer change), signaling unstable patch lines.

## `sources/graphics/mesa/docs/relnotes/19.0.6.rst`
- **Purpose:** Rapid follow-up bug-fix release (same date as 19.0.5).
- **Important symbols/config:** Reverts around winsys buffer unbinding and shader binary format behavior; fixes Electron/Steam corruption regressions.
- **Dependencies/integration:** Build dependencies for generated Vulkan files, 32-bit/SWR fixes, RADV CS space/depth clear constraints.
- **Risks/study notes:** Same-day patch release indicates urgent regression response workflow in stable branch.

## `sources/graphics/mesa/docs/relnotes/19.0.7.rst`
- **Purpose:** Regular bug-fix release after rapid 19.0.6 cycle.
- **Important symbols/config:** Virgl capability-version compatibility fix, RADV memory budget/FMAsK/alpha-to-coverage fixes, meson build toggles.
- **Dependencies/integration:** Host/guest virgl feature negotiation, Intel perf metric fixes, Vulkan build path for Android-only combos.
- **Risks/study notes:** Good reference for capability probing/version fallback design in virtual GPU stacks.

## `sources/graphics/mesa/docs/relnotes/19.0.8.rst`
- **Purpose:** Emergency fix release for a critical 19.0.7 issue.
- **Important symbols/config:** No explicit bug IDs; single functional change (`egl/x11` zero-initialize `dri2_surf`) plus version/checksum update.
- **Dependencies/integration:** EGL X11 surface init path.
- **Risks/study notes:** Minimal content but high operational importance; useful example of “surgical” emergency stable release.
