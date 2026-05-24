## `sources/graphics/mesa/docs/relnotes/25.0.6.rst`
- **Purpose:** Stable-branch bugfix release notes for Mesa 25.0.6 (post-25.0.5), with API baseline statements and tarball checksums.
- **Important symbols/config:** `MESA_GLSL_DISABLE_IO_OPT`, `glGetInternalformativ`, `GL_STENCIL_INDEX8`, multiple RADV/radeonsi/r600/pan/anv fixes, and driconf/game workaround additions.
- **Dependencies:** Tied to driver subsystems (`radv`, `radeonsi`, `anv`, `llvmpipe`, `panfrost`, `freedreno`), kernel/DRM behavior, and Vulkan/OpenGL conformance paths.
- **Integration role:** Canonical “what changed” artifact for downstream packagers and QA to map regressions to known fixes and backports.
- **Risks:** High concentration of GPU hang/corruption fixes implies regression-sensitive areas (copy paths, dynamic viewport/scissor, video decode/encode, sparse/image formats).
- **Study notes:** Start from AMD Vulkan + Gallium video paths and shared NIR/ACO/LLVM fixes; many user-visible game regressions are fixed here.

## `sources/graphics/mesa/docs/relnotes/25.0.7.rst`
- **Purpose:** Next stable hotfix increment after 25.0.6; mostly regression cleanup and additional game/video issues.
- **Important symbols/config:** `radv_disable_hiz_his_gfx12`, DOOM/Foundation workarounds in driconf/util, `vkCmdBindDescriptorSets` crash context, `rustfmt`-related NVK tooling fixes.
- **Dependencies:** Vulkan frontends (`radv`, `anv`, `nvk`, `lavapipe`), Gallium (`radeonsi`, `llvmpipe`), NIR/VTN compiler plumbing.
- **Integration role:** Stabilizes 25.0 branch before/alongside 25.1 adoption; tracks backported commit set and pick status.
- **Risks:** Continued SDMA/predicate/DGC and video encode/decode fixes indicate fragile synchronization and command-processing edges.
- **Study notes:** Compare with 25.0.6 to identify recurring themes: AMD queue/copy correctness, Intel descriptor/preemption issues, and NIR memory-safety fixes.

## `sources/graphics/mesa/docs/relnotes/25.1.0.rst`
- **Purpose:** Development branchpoint release notes (new features + massive change log), not purely stability-focused.
- **Important symbols/config:** Major feature surfacing on `panvk`/`NVK`/`RADV`; many extension toggles (`VK_*`, `GL_*`), new driconf knobs, `RADV_PERFTEST` docs, API/version headers updates.
- **Dependencies:** Very broad: compiler stack (NIR, ACO, LLVM, SPIR-V), multiple Vulkan/Gallium drivers, CI/tooling/meson, kernel uAPI syncs.
- **Integration role:** Defines 25.1 capability expansion and architectural refactors; baseline for later 25.1.x stabilization.
- **Risks:** Large refactors (glapi cleanup, NIR metadata/progress migration, RADV command emission rewrites, panvk feature bring-up) increase short-term regression probability.
- **Study notes:** Treat as “feature + refactor map.” Build a subsystem timeline (RADV/panvk/anv/nvk/CI) before reading subsequent 25.1.x bugfix notes.

## `sources/graphics/mesa/docs/relnotes/25.1.1.rst`
- **Purpose:** First stabilization release for 25.1 line, backporting urgent fixes from 25.0.6/25.0.7 classes plus new 25.1 regressions.
- **Important symbols/config:** Includes fixes around primitive restart, DGC/predication, immutable sampler handling, color material/stencil formats, and `radv_force_64k_sparse_alignment`.
- **Dependencies:** AMD-heavy path (`radv`, `radeonsi`, `aco`, `ac/llvm`) plus `anv`, `panvk`, `zink`, `llvmpipe`.
- **Integration role:** Converts risky 25.1.0 transition into deployable branch for distros.
- **Risks:** Mix of graphics correctness and GPU hang fixes suggests incomplete hardening in command/state transitions.
- **Study notes:** Useful for identifying which 25.1.0 regressions were immediately severe enough for fast backport.

## `sources/graphics/mesa/docs/relnotes/25.1.2.rst`
- **Purpose:** Continued 25.1 stabilization with focus on real-world breakage reports and platform integration issues.
- **Important symbols/config:** Mentions confidential issue, game regressions, VirtIO/Weston/QEMU failures, CL/rusticl correctness, and video format gating (`minCodedExtent`, codec limits).
- **Dependencies:** `anv`, `radv`, `radeonsi`, `zink`, `freedreno`, `panvk/panfrost`, virtualization and WSI layers.
- **Integration role:** Bridges Mesa core/driver fixes with virtualization/containerized desktop use cases.
- **Risks:** Virtualized graphics and unsupported codec-path activation remain brittle; can produce hangs/crashes rather than soft failures.
- **Study notes:** Track this release for “non-benchmark” integration bugs (desktop session start, VM display stack, unsupported hardware capability fallback).

## `sources/graphics/mesa/docs/relnotes/25.1.3.rst`
- **Purpose:** Minimal emergency bugfix release.
- **Important symbols/config:** Single functional fix: `UPDATE_DB_SUMMARIZER_TIMEOUT` emission on GFX12 (RADV/radeonsi).
- **Dependencies:** Narrowly AMD GFX12 register programming path.
- **Integration role:** Fast corrective patch release after a high-impact crash-on-upgrade issue.
- **Risks:** Demonstrates that low-level register programming regressions can require immediate micro-release.
- **Study notes:** Good marker for release engineering responsiveness and how single-commit regressions are isolated.

## `sources/graphics/mesa/docs/relnotes/25.1.4.rst`
- **Purpose:** Broader bugfix release after emergency 25.1.3, restoring cross-driver stability.
- **Important symbols/config:** Multi-planar format/extended usage fixes (`VK_FORMAT_G8_B8R8_2PLANE_420_UNORM`), ANV/BMG game issues, LLVM21/clc build fixes, pan/radv/zink/etnaviv correctness patches.
- **Dependencies:** Strong Intel Vulkan + multi-planar path involvement; also panfrost/panvk and AMD fixes.
- **Integration role:** Stabilizes both runtime behavior and build portability (toolchain/version churn).
- **Risks:** Video/YCbCr/extended usage compatibility remains a sensitive area across ANV/WSI/EGL boundaries.
- **Study notes:** Review alongside 25.1.5/25.1.6 for evolving fixes in protected/multi-planar/image-format compatibility logic.

## `sources/graphics/mesa/docs/relnotes/25.1.5.rst`
- **Purpose:** Bugfix release with emphasis on crash safety and build-system correctness.
- **Important symbols/config:** `dzn_meta_init` error propagation, cooperative matrix initializer fix, FD handling/meson virtio-vdrm inclusion logic, sparse queue timestamp caveat.
- **Dependencies:** DZN, ANV, RADV, panfrost/panvk, freedreno, zink, rusticl, and Meson build graph.
- **Integration role:** Hardens failure paths (return codes, init failure roll-up, mmap error handling) and cross-config builds.
- **Risks:** Error-path bugs can silently corrupt state (`VK_SUCCESS` on failure) and are high-severity despite small patch size.
- **Study notes:** Prioritize reading fixes touching “init/teardown/error reporting” since these impact reliability disproportionately.

## `sources/graphics/mesa/docs/relnotes/25.1.6.rst`
- **Purpose:** Stability and threading/synchronization cleanup, especially WSI/X11 safety and descriptor/race fixes.
- **Important symbols/config:** Explicit rejection of thread-unsafe X11 displays in Vulkan WSI; descriptor layout/indexing fixes; RADV E5B9G9R9 and variable descriptor count fixes.
- **Dependencies:** WSI/X11, Zink/Kopper, ANV/iris, RADV/ACO, panvk/panfrost, build tooling (`symbols-check`).
- **Integration role:** Prevents undefined behavior in multi-threaded display interactions and descriptor-heavy paths.
- **Risks:** WSI/thread safety bugs can manifest as sporadic crashes; descriptor count bugs can cause hard-to-debug memory/state corruption.
- **Study notes:** Map this release’s WSI policy changes to application behavior changes (expected early failures instead of latent crashes).

## `sources/graphics/mesa/docs/relnotes/25.1.7.rst`
- **Purpose:** Bugfix release centered on race conditions, semaphore/timeline lifetime, and video conversion/perf regressions.
- **Important symbols/config:** Timeline sync ref-holding changes in Vulkan common code; `vkAcquireNextImage` handling of `VK_NOT_READY`; rusticl queue/image cleanup and zink unbind fixes.
- **Dependencies:** Vulkan sync core, WSI X11, RADV/radeonsi video paths, NIR algebraic/phi handling.
- **Integration role:** Improves synchronization correctness shared across drivers, reducing cross-driver crash classes.
- **Risks:** Sync bugs are cross-cutting; fixes may alter timing-sensitive behavior in apps previously “working by accident.”
- **Study notes:** Study with 25.1.6/25.1.8 for continuity in semaphore/ring/race-condition hardening.

## `sources/graphics/mesa/docs/relnotes/25.1.8.rst`
- **Purpose:** Bugfix release addressing virtio/venus/asahi/headless crashes plus targeted RADV/Intel/i915 regressions.
- **Important symbols/config:** `vn_ring` use-after-release fix, headless WSI robustness, `intel_wa.h` dependency correction, queue-family/barrier handling touches.
- **Dependencies:** Venus/virtio Vulkan, headless WSI, Asahi AGX, RADV, i915, panvk.
- **Integration role:** Critical for virtualized/headless and non-desktop test/deploy scenarios.
- **Risks:** Use-after-free and dependency omissions indicate both runtime safety and build reproducibility hazards.
- **Study notes:** Key release for CI/lab environments using headless Vulkan and virtio stacks.

## `sources/graphics/mesa/docs/relnotes/25.1.9.rst`
- **Purpose:** Latest listed 25.1.x bugfix release in this set, with focused fixes for AMD/Intel rendering correctness and AV1/H264/HEVC behavior.
- **Important symbols/config:** Sparse/page commitment level check fix (`glTexPageCommitmentARB`/`glTexturePageCommitmentEXT`), ANV barrier and descriptor-mode fixes, RADV pipeline hash/cache flush fixes.
- **Dependencies:** RADV/radeonsi video and rendering state, ANV descriptor/barrier paths, Qiang Yu’s core mesa sparse-level validation.
- **Integration role:** Tightens correctness in advanced APIs (sparse resources, descriptor buffers, raytracing, AV1 decode workarounds).
- **Risks:** Advanced feature paths (sparse, descriptor buffer, RT barriers) remain regression-prone and hardware-specific.
- **Study notes:** Use as end-of-sequence checkpoint for 25.1 branch maturity; many fixes are about “edge semantics” rather than broad feature work.
