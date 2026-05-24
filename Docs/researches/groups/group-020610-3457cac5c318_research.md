### FILE: `sources/graphics/mesa/docs/relnotes/19.1.0.rst`
- **Purpose:** Initial 19.1 development-release notes (June 11, 2019): release positioning, checksum, feature matrix highlights, major bugfix list, and a very large per-author change log.
- **Important symbols/config:** `mesa-19.1.0.tar.xz` SHA256; OpenGL 4.5 caveat text; extension names (GL/VK), many driver tags (`iris`, `i965`, `radv`, `radeonsi`, `panfrost`, `turnip`), and env/config knobs (`MESA_GLSL=errors`, `AMD_DEBUG`, driconf options).
- **Dependencies surfaced:** Strong coupling to NIR/GLSL compiler stack, Vulkan WSI path, Gallium frontends, Meson/SCons/build tooling, LLVM behavior, DRM/libdrm/platform headers.
- **Integration role:** Baseline release document for the full 19.1.x branch; later 19.1.x notes repeatedly reference regressions introduced here and backports from this change set.
- **Risks:** Very large churn (new drivers + compiler rewrites + build-system shifts) implies high regression probability; duplicate feature line (`VK_KHR_shader_float16_int8` appears twice) indicates doc hygiene risk; “development release” stability warning is explicit.
- **Study notes:** Use this file as the anchor for subsystem timelines (especially `iris`, `radv`, `panfrost`, `turnip`, and NIR evolution) and for mapping later 19.1.x bugfixes back to origin.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.1.rst`
- **Purpose:** First 19.1 bugfix release notes (June 25, 2019), explicitly “no new features.”
- **Important symbols/config:** `mesa-19.1.1.tar.xz` SHA256; focused bug IDs; commits heavily concentrated in `radv/anv`, `virgl`, `glx`, `util`, and build scripts.
- **Dependencies surfaced:** Vulkan drivers, GLX/GLVND integration, Meson Android-target interactions, file/util runtime code paths.
- **Integration role:** Stabilization pass immediately after 19.1.0; addresses build breaks and regressions that block packaging/adoption.
- **Risks:** Early post-release fixes suggest incomplete hardening in 19.1.0; build-system permutations (clang/meson/android) remain fragile.
- **Study notes:** Good checkpoint for “minimum patch level after 19.1.0” when triaging old distro issues.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.2.rst`
- **Purpose:** Second 19.1 bugfix release notes (July 9, 2019), no features.
- **Important symbols/config:** `mesa-19.1.2.tar.xz` SHA256; bugs include VAAPI crashes, descriptor set handling, shader-loop/render correctness.
- **Dependencies surfaced:** `radv` descriptor-count logic, `anv` format support, `spirv` lowering, `glsl` correctness, Meson/toolchain checks.
- **Integration role:** Continues corrective backports for runtime correctness and build portability.
- **Risks:** Descriptor-set and SPIR-V fixes indicate high-risk Vulkan memory/layout paths; reverts in workaround flags can re-open earlier behavior differences.
- **Study notes:** Track `variable descriptor count` fixes across 19.1.2–19.1.4; this is where it becomes explicit.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.3.rst`
- **Purpose:** Third 19.1 bugfix release notes (July 23, 2019), no features.
- **Important symbols/config:** `mesa-19.1.3.tar.xz` SHA256; bug set centers on Intel/Iris/Vulkan/SPIR-V robustness and shader-cache/compiler correctness.
- **Dependencies surfaced:** NIR SSA/loop/repair passes, Vulkan overlay/wsi paths, `anv/radv` command-buffer and descriptor handling.
- **Integration role:** Deep compiler/runtime stabilization, not just build fixes; broadens from syntax/build to semantic correctness.
- **Risks:** Shader-processing hangs and SSA corruption reports imply high impact in compiler middle-end; overlay/wsi fixes indicate presentation-path fragility.
- **Study notes:** Compare NIR-related fixes here with 19.1.4/19.1.7/19.1.8 to understand recurring repair-SSA themes.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.4.rst`
- **Purpose:** Fourth 19.1 bugfix release notes (Aug 7, 2019), no features.
- **Important symbols/config:** `mesa-19.1.4.tar.xz` SHA256; bug list mirrors 19.1.3 text, while “Changes” are new.
- **Dependencies surfaced:** `radv/anv` descriptor/query/memory metadata paths, `spirv` barrier ordering/access qualifiers, EGL/GBM and import/export paths.
- **Integration role:** Follow-on patching for unresolved/recurring 19.1.3 issues plus additional driver correctness.
- **Risks:** Repeated bug list across consecutive release notes can cause ambiguity for downstream triage; Vulkan descriptor/metadata logic still churns.
- **Study notes:** Treat 19.1.3 + 19.1.4 as a pair for issue closure tracking rather than relying only on Bug list deltas.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.5.rst`
- **Purpose:** Fifth 19.1 bugfix release notes (Aug 23, 2019), no features.
- **Important symbols/config:** `mesa-19.1.5.tar.xz` SHA256; smaller bug list focusing on flicker/render correctness in Intel and RADV paths.
- **Dependencies surfaced:** `radv` NIR pass ordering and binning quirks, `i965/anv` GPGPU↔3D transition workaround, `radeonsi` SDMA behavior.
- **Integration role:** Narrower stabilization window targeting game-visible artifacts/perf/corruption.
- **Risks:** Hardware-specific workarounds (Raven/Vega/scissor/binning) may be sensitive to later refactors.
- **Study notes:** Useful for regressions where symptoms are flicker/visual instability rather than crashes.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.6.rst`
- **Purpose:** Sixth 19.1 bugfix release notes (Sep 3, 2019), no features.
- **Important symbols/config:** `mesa-19.1.6.tar.xz` SHA256; bug list includes 32-bit correctness, VA-API nouveau crashes, shader hang scenarios.
- **Dependencies surfaced:** NIR loop/lcssa/algebraic passes, Intel compiler lowering requests, Wayland EGL buffer sizing, EGL blob-cache teardown.
- **Integration role:** Addresses architecture-specific correctness (notably 32-bit) and further compiler/hang hardening.
- **Risks:** Compiler optimization toggles for older Intel gens can cause behavior divergence across hardware generations.
- **Study notes:** Key file for historical 32-bit Mesa behavior and late-branch stability fixes.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.7.rst`
- **Purpose:** Seventh 19.1 bugfix release notes (Sep 17, 2019), no features.
- **Important symbols/config:** `mesa-19.1.7.tar.xz` SHA256; adds explicit Vulkan 1.1 statement in header text; includes driconf/minImageCount-related options.
- **Dependencies surfaced:** NIR SSA repair/unreachable-block handling, `anv/radv` driconf + WSI image-count override, TGSI-to-NIR interpolation mapping.
- **Integration role:** Branch hardening for Vulkan presentation behavior and compiler non-termination/recursion edge cases.
- **Risks:** WSI override knobs can trade correctness/perf/latency; recursion/SSA fixes imply prior catastrophic compiler edge cases.
- **Study notes:** Important pivot where release notes consistently highlight Vulkan API level and WSI configurability.

### FILE: `sources/graphics/mesa/docs/relnotes/19.1.8.rst`
- **Purpose:** Eighth 19.1 bugfix release notes (Oct 21, 2019), no features.
- **Important symbols/config:** `mesa-19.1.8.tar.xz` SHA256; bug tracker references include both Bugzilla and GitLab issues (migration period); GLVND `.pc` handling called out.
- **Dependencies surfaced:** Build ecosystem (`meson`, `scons`, `pkg-config`, `libdrm`, `libXvMC`), Solaris portability, Intel/RADV/Iris fixes, anon file/memfd utilities.
- **Integration role:** Late-branch maintenance focused on packaging/build portability plus selected runtime correctness.
- **Risks:** Mixed tracker IDs and compatibility re-additions (GLVND pkg-config behavior) can confuse downstream packaging policy.
- **Study notes:** Best snapshot for “distribution build breakages” and bug-tracker transition impact in this branch.

### FILE: `sources/graphics/mesa/docs/relnotes/19.2.0.rst`
- **Purpose:** New 19.2 development release notes (2019-09-25), with fresh feature additions and carried bugfixes.
- **Important symbols/config:** `mesa-19.2.0.tar.xz` SHA256; explicit OpenGL 4.5 and Vulkan 1.1 caveats; notable new GL/VK extension list; driconf options (`vk_x11_override_min_image_count`, strict image count references).
- **Dependencies surfaced:** Continued heavy dependence on NIR compiler internals, Vulkan driver backends (`radv`, Intel), Gallium/WSI, and build scripts.
- **Integration role:** Transition point from 19.1 maintenance branch to next development cycle; incorporates late 19.1 fixes plus new capability exposure.
- **Risks:** Development-release warning applies; new feature enablement mixed with ongoing regression backports suggests possible instability pockets.
- **Study notes:** Use as branch boundary: compare against 19.1.8 to isolate what is “new feature enablement” vs “stabilization carryover.”
