### `sources/graphics/mesa/docs/relnotes/25.2.1.rst`
- **Purpose:** First 25.2.x stabilization release (2025-08-20), documenting post-25.2.0 bugfixes and exact tarball checksums.
- **Important symbols/config:** Repeats branch contract: OpenGL 4.6 only when explicitly requested at context creation; Vulkan 1.4 reported per-driver via `VkPhysicalDeviceProperties::apiVersion`.
- **Dependencies touched:** Wide cross-driver surface (`anv`, `radv`, `zink`, `nvk/nak`, `panvk`, `r600`, `freedreno`, `venus`), plus build/CI (`meson`, rust toolchain expectations, docs checksum pipeline).
- **Integration role:** Establishes early 25.2 branch reliability baseline, especially around video encode/decode paths, headless/WSI behavior, descriptor/state management, and legacy driver correctness.
- **Risks/study notes:** High subsystem spread implies regression risk in driver-specific paths; recurring themes to track forward are Vulkan WSI/headless stability, AV1 workarounds, descriptor races, and rust/compiler compatibility shifts.

### `sources/graphics/mesa/docs/relnotes/25.2.2.rst`
- **Purpose:** Second 25.2.x bugfix rollup (2025-09-03) with no new features.
- **Important symbols/config:** Same API contract text + checksum block; notable policy changes include temporary feature disables/reverts (`KHR_maintenance8`, texture offset lowering path).
- **Dependencies touched:** Heavy activity in `zink`, `anv/brw`, `nir/aco`, `radv/video`, `lavapipe`, `pan*`, and synchronization primitives.
- **Integration role:** Corrects correctness regressions from 25.2.1 and hardens synchronization/memory behavior (sparse binding, barriers, cache flushes, timeline submit sanitization).
- **Risks/study notes:** Large `zink` and Intel Vulkan churn indicates fragile state-machine areas; watch for follow-up fixes in blit/clear/layout transitions and driver-specific pipeline/barrier handling.

### `sources/graphics/mesa/docs/relnotes/25.2.3.rst`
- **Purpose:** Mid-branch bugfix release (2025-09-17) addressing regressions, crashes, and API conformance breakage.
- **Important symbols/config:** Standard GL/VK version disclaimer and checksum entries; bug list includes major user-visible regressions (device startup stalls, game crashes, GL program breakage).
- **Dependencies touched:** Strong focus on `zink`, `anv`, `radv`, `panfrost/panvk`, `virgl`, `iris`, `tu`, and compiler layers (`aco`, `nir`, `spirv`).
- **Integration role:** Stabilizes runtime correctness for both modern Vulkan paths and legacy GL/TGSI-style workflows.
- **Risks/study notes:** Repeated fixes in same modules (`zink`, `anv`, `radv`) suggest ongoing convergence issues; study commit chains around pipeline/module lifetime and query/descriptor state transitions.

### `sources/graphics/mesa/docs/relnotes/25.2.4.rst`
- **Purpose:** 25.2.x maintenance release (2025-10-01) targeting Intel Xe2/ANV, NAK/NVK, and gallium/compiler regressions.
- **Important symbols/config:** Standard API/version framing; notable bug scope includes semaphore hangs, external modifier correctness, shader compile/runtime faults.
- **Dependencies touched:** `anv`, `iris`, `brw`, `aco`, `zink`, `panvk`, `asahi`, `vulkan/video`, plus build-system/CI reverts.
- **Integration role:** Continues branch hardening for modern Intel/RADV stacks and Vulkan synchronization semantics.
- **Risks/study notes:** Intel fast-clear/compression and Vulkan sync paths remain sensitive; several fixes are workarounds/toggles, so future branch points should revalidate assumptions.

### `sources/graphics/mesa/docs/relnotes/25.2.5.rst`
- **Purpose:** 25.2.x bugfix release (2025-10-15) focused on game-specific regressions, cache/build failures, and video/runtime correctness.
- **Important symbols/config:** Same GL/VK branch contract; includes confidential issue reference and LLVM-22 build compatibility fixes.
- **Dependencies touched:** `anv/allocator`, `radv` (meta/RT/cache), `zink`, `r600`, `panfrost`, `clc`, `meson` option logic.
- **Integration role:** Improves release usability under newer toolchains and fixes memory/resource management in Vulkan runtime and RT/video paths.
- **Risks/study notes:** Option coupling (`llvm`, `amd-use-llvm`) and allocator-width changes are high-impact for distro builds; monitor for 32/64-bit offset regressions and cache invalidation mismatches.

### `sources/graphics/mesa/docs/relnotes/25.2.6.rst`
- **Purpose:** 25.2.x patch release (2025-10-29) with emphasis on ANV regressions, NVK sample locations, Zink fullscreen flicker, and build breakages.
- **Important symbols/config:** Unchanged API disclaimer/checksum format; adds multiple descriptor-count/sample-location corrections across Vulkan drivers.
- **Dependencies touched:** `anv/brw/isl`, `tu`, `nvk`, `panvk`, `radv/radeonsi`, `llvmpipe`, `wsi`, `nir`.
- **Integration role:** Consolidates synchronization/lifetime fixes and descriptor/property conformance for Vulkan CTS-heavy areas.
- **Risks/study notes:** Recurring fixes around `maxVariableDescriptorCount`, sample locations, and WSI color-space support indicate cross-driver spec-interpretation drift; good target for conformance matrix review.

### `sources/graphics/mesa/docs/relnotes/25.2.7.rst`
- **Purpose:** 25.2.x stabilization (2025-11-12) for GL correctness, RustiCL interop leaks, RADV GPU faults, and Asahi import correctness.
- **Important symbols/config:** Standard version/checksum metadata; notable per-app workarounds added via `driconf`.
- **Dependencies touched:** `radv/aco`, `rusticl/st/interop`, `asahi/pan*`, `brw`, `llvmpipe`, `nvk`, `c11/threads`.
- **Integration role:** Bridges low-level compiler hazard fixes with app-facing reliability via targeted driconf/workaround entries.
- **Risks/study notes:** Duplicate bug entry for Asahi NV12 import hints release-note generation noise; still, trend shows sustained pressure on cross-API interop and hazard scheduling logic.

### `sources/graphics/mesa/docs/relnotes/25.2.8.rst`
- **Purpose:** Final shown 25.2.x point release (2025-12-04), broad bugfix bundle before 25.3 maintenance cadence.
- **Important symbols/config:** Same API contract/checksum shape; key build config change: auto-disabling `amd-use-llvm`/`draw-use-llvm` when `llvm=disabled`.
- **Dependencies touched:** `radv/video`, `anv/brw`, `venus`, `zink`, `meson`, `driconf`, `wsi/wayland`, `rusticl`.
- **Integration role:** Cleans up lingering synchronization, video encode, and platform-specific rendering issues; improves build option coherence.
- **Risks/study notes:** Mixed runtime + build-system fixes in one release imply integration-test breadth is critical; monitor Vulkan video encode behavior across RADV/Radeonsi and Venus sync semantics.

### `sources/graphics/mesa/docs/relnotes/25.3.1.rst`
- **Purpose:** First 25.3.x bugfix release (2025-12-03) after 25.3.0, largely carrying urgent fixes seen in late 25.2.x.
- **Important symbols/config:** Maintains GL/VK version disclaimer pattern and checksum publication; includes Windows/MSVC and loader-build fixes.
- **Dependencies touched:** `anv/brw`, `radv/video`, `venus`, `zink`, `meson`, `loader`, `driconf`, `freedreno/tu`.
- **Integration role:** Serves as rapid stabilization bridge into 25.3 line, especially for Intel Vulkan, Android/Zink, and encode/sync regressions.
- **Risks/study notes:** Significant overlap with 25.2.8 indicates close backport/forward-port coupling; track divergence risk between stable branches.

### `sources/graphics/mesa/docs/relnotes/25.3.2.rst`
- **Purpose:** 25.3.x maintenance release (2025-12-17) focused on crash/hang fixes, memory leaks, and RGP/ReBAR behavior.
- **Important symbols/config:** Standard metadata; introduces explicit RADV toggle/workaround (`radv_hide_rebar_on_dgpu`) for app compatibility.
- **Dependencies touched:** `anv`, `radv`, `panvk/panfrost`, `tu/ir3`, `nir`, `ac`, `rust` dependency build rules, `driconf`.
- **Integration role:** Improves device-memory/reporting correctness and tightens leak/error-path behavior across Vulkan drivers.
- **Risks/study notes:** Many bugfixes are around allocator/state/error paths rather than feature logic, suggesting robustness debt; prioritize stress and OOM-path validation.

### `sources/graphics/mesa/docs/relnotes/25.3.3.rst`
- **Purpose:** 25.3.x bugfix drop (2026-01-01) addressing GL artifacts, build portability, slab-memory behavior, and query/statistics correctness.
- **Important symbols/config:** Same API disclaimer/checksum structure; notable includes enabling pipeline statistics in `glCreateQueries`.
- **Dependencies touched:** `anv` slab allocator, `radv`, `panvk/panfrost`, `v3d`, `ethos/rocket` 32-bit portability, `drisw`, `wsi/display`.
- **Integration role:** Strengthens portability and correctness across non-LP64 and mixed driver stacks while fixing app-visible regressions.
- **Risks/study notes:** Build-system/ABI-check issues plus runtime fixes in same release suggest CI matrix fragility; watch architecture-specific paths.

### `sources/graphics/mesa/docs/relnotes/25.3.4.rst`
- **Purpose:** 25.3.x patch release (2026-01-23) with substantial RADV/ANV/WSI and compiler correctness updates.
- **Important symbols/config:** Standard release metadata; explicit headless WSI extensions support improvements (`VkSurfacePresentModeCompatibilityKHR` population etc.).
- **Dependencies touched:** `radv/aco/ac`, `anv/brw`, `zink`, `panvk/panfrost`, `wsi/headless`, `mesa core`, `nir/opcodes`.
- **Integration role:** Moves branch toward stronger spec conformance in headless/present paths and fixes several UB/crash-class bugs.
- **Risks/study notes:** High count of `.pick_status.json` entries reflects heavy backport traffic; likely elevated cherry-pick conflict risk for downstream maintainers.

### `sources/graphics/mesa/docs/relnotes/25.3.5.rst`
- **Purpose:** 25.3.x bugfix release (2026-02-06) centered on RADV regressions, TU transient/LRZ faults, and build/linking issues.
- **Important symbols/config:** Same GL/VK disclaimer and checksum blocks; includes static linking regression context around `spirv-tools`.
- **Dependencies touched:** `radv`, `tu`, `anv/video`, `nvk`, `clc/llvm22`, `r600`, `zink expectations in CI`.
- **Integration role:** Corrects recent regressions in synchronization/render correctness and toolchain compatibility.
- **Risks/study notes:** Multiple game-specific RADV workarounds indicate unstable edge behavior; combine CTS + real-world game repro coverage when validating.

### `sources/graphics/mesa/docs/relnotes/25.3.6.rst`
- **Purpose:** 25.3.x follow-up patch (2026-02-19) addressing ANV hangs, Venus device-creation crash, and GL binding semantics regressions.
- **Important symbols/config:** Standard metadata; notable internal API cleanup replacing VLA usage with `STACK_ARRAY` in `nir/spirv`, plus Windows VK build dependency adjustment.
- **Dependencies touched:** `anv/brw/isl`, `venus`, `radv/meta`, `mesa core`, `pan/bi`, `glx`, `gallivm`, `meson`.
- **Integration role:** Improves branch safety in memory/layout-sensitive code and fixes longstanding correctness in GL state unbinding behavior.
- **Risks/study notes:** This release mixes semantic fixes and infrastructure changes (Python 3.14 tooling, C23 const fixes); downstream packagers should retest both runtime and tooling pipelines.
