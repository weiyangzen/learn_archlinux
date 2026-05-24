# Research: sources/graphics/mesa/docs/relnotes/new_features.txt

Source group: `group-020632-0549a4735e9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/relnotes/7.6.1.rst`
- **Purpose:** Stable bug-fix point release notes for Mesa 7.6.1 (OpenGL 2.1 API era).
- **Important symbols/config:** MD5s for `MesaLib`, `MesaDemos`, `MesaGLUT`; header bumps (`glext.h` v56, `glxext.h` v25, `wglext.h` v17); new `r600` driver mention.
- **Dependencies:** References install doc (`../install`), GLX/GLSL/DRI feature set, platform build fixes (AIX, BlueGene, MSVC).
- **Integration role:** Historical changelog used by packagers/reproducibility checks and driver capability tracking.
- **Risks:** Mixture of feature + fix wording in a “bug-fix” release can mislead stability assumptions.
- **Study notes:** Track recurring subsystems (GLX, GLSL, i9xx/r3xx/r6xx, swrast) as long-term hot spots.

## `sources/graphics/mesa/docs/relnotes/7.6.rst`
- **Purpose:** Development-release notes introducing Mesa 7.6 baseline.
- **Important symbols/config:** Large extension additions (ARB/EXT), Gallium OpenVG state tracker, early `llvmpipe`, `--with-max-width/height` configure options.
- **Dependencies:** Driver-specific support matrix (Gallium, Intel DRI, software); kernel memory manager for radeon FBO path.
- **Integration role:** Defines capability jump before 7.6.1 stabilization.
- **Risks:** Feature availability varies by driver; release explicitly warns reliability concerns.
- **Study notes:** Key transition point: buffer-manager rewrite for radeon/r200/r300 + Gallium expansion.

## `sources/graphics/mesa/docs/relnotes/7.7.1.rst`
- **Purpose:** Bug-fix release notes for 7.7 branch.
- **Important symbols/config:** MD5 artifacts; fixes in SVGA Gallium, swrast MRT blending, GLX vertex-array attrib push/pop path.
- **Dependencies:** GLX protocol/state, Gallium codegen/state tracker, Windows build chain.
- **Integration role:** Stabilizes 7.7 development release behavior.
- **Risks:** “Assorted fixes” wording lacks exhaustive scope.
- **Study notes:** Good signal of cross-layer bug flow: parser/codegen/state tracker/frontend APIs.

## `sources/graphics/mesa/docs/relnotes/7.7.rst`
- **Purpose:** Development release introducing 7.7 changes.
- **Important symbols/config:** New VMware SVGA Gallium driver; new ARB/NV depth/provoking extensions; texture/surface format infrastructure rewrite.
- **Dependencies:** Virtualized graphics path (VMware guest/host), Intel i965/software drivers.
- **Integration role:** Architecture pivot toward Gallium and core format refactoring.
- **Risks:** r300g marked unstable-quality.
- **Study notes:** “Removed unused driver hooks” suggests ABI/internal API cleanup impacts.

## `sources/graphics/mesa/docs/relnotes/7.8.1.rst`
- **Purpose:** Immediate post-7.8 critical-fix release (still “development-like”).
- **Important symbols/config:** GLX enum correction (`GLX_INTEL_swap_event`, `glxext.h` v27), DRI2 invalidate drawable ID fix.
- **Dependencies:** GLX headers/protocol, non-`GLX_DIRECT_RENDERING` build paths, OS X build.
- **Integration role:** Corrects regressions introduced by 7.8.
- **Risks:** Explicitly advises users to stay on 7.7.1 or wait for 7.8.2.
- **Study notes:** Header synchronization with Khronos/OpenGL.org is a recurring release task.

## `sources/graphics/mesa/docs/relnotes/7.8.2.rst`
- **Purpose:** Bug-fix continuation for 7.8 series.
- **Important symbols/config:** Header upgrades (`glext.h` v61); extensive Intel (i965/i915), GLX, GLSL, OSMesa fixes; many bug links.
- **Dependencies:** DRI2/GLX internals, shader compiler/linker, platform builds (OpenBSD/OS X/GCC3.3).
- **Integration role:** Major stabilization checkpoint across classic + Gallium stacks.
- **Risks:** Breadth implies high regression surface despite being “bug-fix.”
- **Study notes:** Useful for mapping historically fragile paths: FBO/depth-stencil/meta ops/GLSL arrays.

## `sources/graphics/mesa/docs/relnotes/7.8.3.rst`
- **Purpose:** Draft/incomplete bug-fix notes for 7.8.3.
- **Important symbols/config:** Placeholder MD5 entries (`x`), TBD date, change note on radeon mip-image memory usage.
- **Dependencies:** Mix of swrast/GLSL/osmesa/radeon/r600/r300c paths.
- **Integration role:** Likely pre-release staging document.
- **Risks:** Incomplete metadata and one malformed bug link indicate editorial unreliability.
- **Study notes:** Treat as partial historical artifact; corroborate with git tags/changelog.

## `sources/graphics/mesa/docs/relnotes/7.8.rst`
- **Purpose:** Development release notes for 7.8.
- **Important symbols/config:** New EGL + OpenGL ES 1.1/2.0 state trackers; several EXT/NV/APPLE extensions; removal of color-index rendering and old GCC support.
- **Dependencies:** swrast/i965/Gallium feature split; EGL and GLES docs.
- **Integration role:** Marks API/platform modernization toward EGL/GLES.
- **Risks:** Development release warning + major removals can break legacy apps/builds.
- **Study notes:** Capture deprecation timeline (color-index, compiler floor).

## `sources/graphics/mesa/docs/relnotes/7.9.1.rst`
- **Purpose:** Bug-fix release notes with exhaustive commit shortlog for 7.9.1.
- **Important symbols/config:** Massive bug list and contributor-by-commit breakdown; `git log mesa-7.9..mesa-7.9.1`.
- **Dependencies:** Nearly all Mesa layers (GLSL/glcpp, i965/i915/r300/r600, GLX/EGL, build tooling).
- **Integration role:** Rich forensic source for regression provenance and branch cherry-picks.
- **Risks:** “Likely incomplete” bug list despite large scope.
- **Study notes:** High-value file for building subsystem ownership map by contributor.

## `sources/graphics/mesa/docs/relnotes/7.9.2.rst`
- **Purpose:** Follow-up bug-fix release with broad GLSL/ES2/i965 fixes.
- **Important symbols/config:** Numerous bug IDs; major allocator shift references (`talloc` -> `ralloc`); `git log mesa-7.9.1..mesa-7.9.2`.
- **Dependencies:** Parser/compiler, dispatch/API generation, ES2 compatibility, build systems.
- **Integration role:** Consolidates stability and internal memory-management transition.
- **Risks:** Deep internal allocator migration can introduce subtle lifetime bugs.
- **Study notes:** Track memory allocator evolution and its effect on shader compiler stability.

## `sources/graphics/mesa/docs/relnotes/7.9.rst`
- **Purpose:** Development release introducing 7.9.
- **Important symbols/config:** New Intel GLSL compiler, experimental r600 Gallium driver, Evergreen support, many extension adds, demos moved to separate repo.
- **Dependencies:** Driver capability matrix, extension headers (`glext`/`glxext`/`wglext` version bumps).
- **Integration role:** Major compiler and Gallium-era transition milestone.
- **Risks:** Experimental driver + broad GLSL rewrite implies compatibility churn.
- **Study notes:** Core reference for when legacy slang/compiler behavior switched to Intel-written GLSL stack.

## `sources/graphics/mesa/docs/relnotes/8.0.1.rst`
- **Purpose:** First bug-fix release after 8.0 (OpenGL 3.0 baseline).
- **Important symbols/config:** Bug set concentrated on Intel/i965 + image conversion assertions.
- **Dependencies:** i965 HiZ path, swrast span handling, r600g tiling.
- **Integration role:** Stabilizes OpenGL 3.0-era baseline across key drivers.
- **Risks:** Regressions around depth/stencil and format conversion are correctness-critical.
- **Study notes:** Good pivot from OpenGL 2.1-era releases to 3.0 capability expectations.

## `sources/graphics/mesa/docs/relnotes/8.0.2.rst`
- **Purpose:** Bug-fix release continuing 8.0 branch hardening.
- **Important symbols/config:** glReadPixels/glGetTexImage fast-path fixes, point size handling, GL3 query logic, ES mapi generation.
- **Dependencies:** mesa core pixel paths, i915/i965, svga, darwin builds.
- **Integration role:** Improves correctness/perf around readback and pointcoord in WebGL/ES-like workloads.
- **Risks:** Readback path changes can affect broad app set.
- **Study notes:** Watch `_mesa_rebase_rgba_*` introduction for pixel transfer semantics.

## `sources/graphics/mesa/docs/relnotes/8.0.3.rst`
- **Purpose:** Bug-fix release with very wide driver and core fixes.
- **Important symbols/config:** Extensive bug list; many i965/vbo/mesa core state fixes; memory leaks addressed.
- **Dependencies:** Intel classic stack, Gallium, Darwin/Haiku portability, glsl unrolling controls.
- **Integration role:** Large stability sweep before later 8.0.x maintenance.
- **Risks:** Volume of changes increases backport conflict probability.
- **Study notes:** Contains many “display list + instancing + MRT” fixes useful for API-behavior archaeology.

## `sources/graphics/mesa/docs/relnotes/8.0.4.rst`
- **Purpose:** Bug-fix release for 8.0.x with validation/security-ish correctness fixes.
- **Important symbols/config:** New `_mesa_error_check_format_and_type`; GL3 sample-count policy tweak; many st/mesa + i965 fixes.
- **Dependencies:** meta/decompress paths, glx tests, ralloc, svga synchronization, Android/common build scripts.
- **Integration role:** Tightens API error checking and state-tracker robustness.
- **Risks:** Stricter validation can surface latent app bugs.
- **Study notes:** Useful file for “spec compliance hardening” changes.

## `sources/graphics/mesa/docs/relnotes/8.0.5.rst`
- **Purpose:** Late 8.0 bug-fix release targeting rendering regressions and crashes.
- **Important symbols/config:** GLX swap-event correctness, texStorage/internal-format checks, i965 depth-coordinate hang workarounds.
- **Dependencies:** i965 FS/VS backends, st/mesa renderbuffer lifecycle, r600g Cayman paths.
- **Integration role:** Final stabilization before 9.x adoption in many distros.
- **Risks:** Heavy Intel and Gallium changes in stable branch.
- **Study notes:** Useful for GLX_INTEL_swap_event support gating behavior.

## `sources/graphics/mesa/docs/relnotes/8.0.rst`
- **Purpose:** Development release notes for Mesa 8.0 (OpenGL 3.0 API).
- **Important symbols/config:** New extensions across r300g/r600g/i965/gallium; major removals (old DRI1-era drivers, BeOS, fbdev, classic r300/r600).
- **Dependencies:** DRI2 requirement, Gallium replacement trajectory.
- **Integration role:** Major pruning and modernization release.
- **Risks:** Large removals impact legacy hardware/platform users.
- **Study notes:** Critical deprecation milestone file.

## `sources/graphics/mesa/docs/relnotes/9.0.1.rst`
- **Purpose:** 9.0 branch bug-fix release (OpenGL 3.1 core-profile context model).
- **Important symbols/config:** Emphasizes 3.1 availability only via explicit context creation (no ARB_compatibility).
- **Dependencies:** glx/egl/wayland/gbm and i965 depth-texture paths.
- **Integration role:** Clarifies API model shift and patches early 9.0 regressions.
- **Risks:** Context-creation semantics can confuse app compatibility expectations.
- **Study notes:** Use for documenting core-profile-only behavior in this era.

## `sources/graphics/mesa/docs/relnotes/9.0.2.rst`
- **Purpose:** Bug-fix release with many compiler/linker and driver fixes.
- **Important symbols/config:** Huge change list including ES context validation, glcpp robustness, streamout and array sizing fixes.
- **Dependencies:** GLSL/glcpp, i965 VS spilling, egl/wayland context handling, LLVM/gallium.
- **Integration role:** Significant 9.0 branch maturity jump.
- **Risks:** Numerous parser / linker fixes indicate unstable shader edge cases.
- **Study notes:** Good reference for when GLfixed, ES precision, and layout qualifier handling stabilized.

## `sources/graphics/mesa/docs/relnotes/9.0.3.rst`
- **Purpose:** Bug-fix release for 9.0.x with GLX, softpipe, i965, r600 adjustments.
- **Important symbols/config:** Fixes extension exposure, multisample gating, renderbuffer deletion/context lifetime issues.
- **Dependencies:** st/glx, xlib paths, i965 sampler/state setup, u_upload/vbuf helpers.
- **Integration role:** Stabilizes software and Intel stacks; tightens extension enable policy.
- **Risks:** Memory/lifetime fixes indicate prior use-after-free risk zones.
- **Study notes:** Track `GL_EXT_framebuffer_multisample` enable criteria changes.

## `sources/graphics/mesa/docs/relnotes/9.0.rst`
- **Purpose:** Development release notes for Mesa 9.0.
- **Important symbols/config:** New drivers (`nv30`, `radeonsi`), Clover OpenCL tracker, multiple ARB/EGL/GLX additions, Makefile build removal.
- **Dependencies:** Autotools/SCons build systems; external GLU repo split.
- **Integration role:** Large platform/API expansion plus build-system cleanup.
- **Risks:** “TBD” bug section indicates incomplete release-note completeness.
- **Study notes:** Key file for introduction timing of Clover and radeonsi.

## `sources/graphics/mesa/docs/relnotes/9.1.1.rst`
- **Purpose:** First bug-fix release for 9.1.
- **Important symbols/config:** Fixes across i965 uniforms/UBO math, r600g cache/htile behavior, gbm format init.
- **Dependencies:** Intel FS scheduler, Gallium draw/polygon offset paths, wayland/winsys integration.
- **Integration role:** Stabilizes early OpenGL ES 3.0 / Radeon HD series support claims from 9.1.
- **Risks:** UBO and DMA/hyperz fixes are performance + correctness sensitive.
- **Study notes:** Correlate with 9.1 feature promises for practical readiness.

## `sources/graphics/mesa/docs/relnotes/9.1.2.rst`
- **Purpose:** 9.1 bug-fix update focused on build/link hygiene and UBO/rendering correctness.
- **Important symbols/config:** HyperZ default disable on 9.1; inline/C99 unification; texture immutability and sampler-binding fixes.
- **Dependencies:** radeon LLVM linkage, automake visibility, i965 UBO paths, llvmpipe limits.
- **Integration role:** Important for distro build portability and runtime reliability.
- **Risks:** Toolchain changes can create downstream packaging divergence.
- **Study notes:** Good source for historical rationale behind HyperZ conservative defaults.

## `sources/graphics/mesa/docs/relnotes/9.1.3.rst`
- **Purpose:** Bug-fix release with GLX/EGL swap interval, i965 hang fixes, GLSL/UBO corrections.
- **Important symbols/config:** GLX_DONT_CARE matching fix, EGL swap interval correctness, IR validation behavior improvements.
- **Dependencies:** glx matcher logic, i965 blorp/hw contexts, gallivm stride handling.
- **Integration role:** Addresses desktop compositor + conformance regressions.
- **Risks:** Multiple hang/perf fixes imply fragile Intel pipeline state sequencing.
- **Study notes:** Valuable for understanding swap-interval regressions between 9.0 and 9.1.

## `sources/graphics/mesa/docs/relnotes/9.1.4.rst`
- **Purpose:** 9.1 maintenance release with security and stability fixes.
- **Important symbols/config:** Includes CVE-2013-1993 related DRI integer overflows; many NULL checks and primitive restart fixes.
- **Dependencies:** DRI/GLX xlib, i965 URB/restart handling, r600/radeonsi semantics.
- **Integration role:** Security-relevant stable update plus Haswell GT3 enablement.
- **Risks:** Contains stray `pp` text, indicating minor editorial noise.
- **Study notes:** Flag this file in audits due to explicit CVE entries.

## `sources/graphics/mesa/docs/relnotes/9.1.5.rst`
- **Purpose:** Small bug-fix release for 9.1 branch.
- **Important symbols/config:** Uniform location encoding improvements, i965 array-upload caution, wayland global_remove handling.
- **Dependencies:** GLSL uniform location internals, register allocator, st/xlib pitch calculations.
- **Integration role:** Incremental hardening with smaller patch scope.
- **Risks:** Fewer listed fixes may hide unlisted regressions (“likely incomplete”).
- **Study notes:** Watch uniform-location scheme changes for app reflection behavior.

## `sources/graphics/mesa/docs/relnotes/9.1.6.rst`
- **Purpose:** Bug-fix release targeting Wayland EGL, WebGL crashes, compressed array mipmaps.
- **Important symbols/config:** Adds compressed `GL_TEXTURE_2D_ARRAY` mipmap generation handling; LLVM 3.2 requirement for some backends.
- **Dependencies:** meta decompression, loop analysis, egl-wayland event/roundtrip behavior, VDPAU PRIME.
- **Integration role:** Important for ES/WebGL correctness and Wayland stability.
- **Risks:** Loop-analysis asserts indicate compiler control-flow fragility.
- **Study notes:** Track this release for compressed-array texture support maturity.

## `sources/graphics/mesa/docs/relnotes/9.1.7.rst`
- **Purpose:** Later 9.1 bug-fix release.
- **Important symbols/config:** Fixes constant vertex attributes, attrib location behavior, compressed mip border black-fade issue.
- **Dependencies:** vbo attribute-0 handling, i965 gen4 shadow compare, nouveau/nv50 transfer init.
- **Integration role:** Final polish for 9.1 line before 9.2 stabilization.
- **Risks:** No explicit `git log` block here, reducing traceability vs earlier files.
- **Study notes:** Useful for attribute pipeline and primitive restart behavior timeline.

## `sources/graphics/mesa/docs/relnotes/9.1.rst`
- **Purpose:** Development release notes for Mesa 9.1.
- **Important symbols/config:** Adds ARB_ES3_compatibility, texture cube map array, OpenGL ES 3.0 on Intel HD2k-4k, OpenGL 3.1 core on Radeon HD2k-6k.
- **Dependencies:** Driver-specific enablement; removal of VAAPI tracker and NV vertex/fragment program support in swrast.
- **Integration role:** Marks ES3 and broader GL3.1 readiness claims.
- **Risks:** “TBD” bug-fix section means incomplete historical defect context.
- **Study notes:** Key milestone for ES3 support claims by hardware family.

## `sources/graphics/mesa/docs/relnotes/9.2.1.rst`
- **Purpose:** First bug-fix release after 9.2.
- **Important symbols/config:** Precision qualifiers on samplers/struct members restored; GL_MAX_VERTEX_OUTPUT_COMPONENTS ES3 query support.
- **Dependencies:** GLSL parser/semantic checks, i965 cache initialization, wayland/GBM packaging flags.
- **Integration role:** Early stabilization of new 9.2 features (freedreno, HUD, UVD support).
- **Risks:** Parenthesized release date suggests late edit/finalization artifact.
- **Study notes:** Good file for precision-qualifier regression history.

## `sources/graphics/mesa/docs/relnotes/9.2.2.rst`
- **Purpose:** Narrow bug-fix release for 9.2.x.
- **Important symbols/config:** Fixes `glInvalidateFramebuffer` enum handling and GLSL program-resource visitor union usage.
- **Dependencies:** Core invalidation path, i965 texture layout, svga buffer upload copy logic.
- **Integration role:** Low-volume corrective update.
- **Risks:** Small release may still include behavior changes in error validation.
- **Study notes:** Relevant for API error-code conformance tests.

## `sources/graphics/mesa/docs/relnotes/9.2.3.rst`
- **Purpose:** 9.2 bug-fix release with i965 flush ordering and osmesa correctness.
- **Important symbols/config:** Removes error on query generation/deletion during active query; multiple Gen6/Gen7 depth/stencil/HiZ packet fixes.
- **Dependencies:** i965 command stream ordering, wayland wl_drm buffer identification.
- **Integration role:** Stabilizes command-stream synchronization behavior.
- **Risks:** Flush-order fixes are hardware-sensitive; regression risk high.
- **Study notes:** Track this for “post-sync non-zero flush” sequencing knowledge.

## `sources/graphics/mesa/docs/relnotes/9.2.4.rst`
- **Purpose:** Bug-fix release with emphasis on freedreno and i965 MSAA alignment.
- **Important symbols/config:** large freedreno a3xx compiler/runtime fix set; `GL_TEXTURE_LOD_BIAS` set/get enabled.
- **Dependencies:** freedreno + recent libdrm compatibility, st/mesa feedback mode handling.
- **Integration role:** Expands practical viability of freedreno in 9.2 line.
- **Risks:** Fast-moving freedreno compiler work can have hidden regressions.
- **Study notes:** Good snapshot of early freedreno stabilization burst.

## `sources/graphics/mesa/docs/relnotes/9.2.5.rst`
- **Purpose:** Bug-fix release for 9.2 with swrast and i965 MRT-alpha-test fixes.
- **Important symbols/config:** Fixes inverted software front-buffer rendering/readback; GLSL empty-struct warning regression resolved.
- **Dependencies:** swrast old path, glx config fallback, nv50 fence/wait semantics.
- **Integration role:** Matures software rendering correctness and old-gen Intel MRT behavior.
- **Risks:** Front-buffer inversion fixes can affect tooling/screenshots/tests.
- **Study notes:** Important for understanding software path Y-orientation regression timeline.

## `sources/graphics/mesa/docs/relnotes/9.2.rst`
- **Purpose:** Development release notes for Mesa 9.2.
- **Important symbols/config:** Adds `GL_ARB_texture_multisample`, `GL_ARB_texture_buffer_range`, freedreno driver, Gallium HUD, VDPAU UVD support.
- **Dependencies:** Kernel >=3.10 for some video decode; i965 Gen6+ kernel >=3.6 note; Wayland/EGL/X11 build options.
- **Integration role:** Feature-heavy release with explicit removals (`d3d1x`, several extensions).
- **Risks:** Very large bug list indicates broad churn across drivers and stacks.
- **Study notes:** Central file for 9.2-era capability and deprecation map.

## `sources/graphics/mesa/docs/relnotes/new_features.txt`
- **Purpose:** Rolling plain-text feature queue (likely for upcoming release-note synthesis).
- **Important symbols/config:** Mixed OpenCL/Vulkan/GL items (e.g., `cl_khr_subgroup_rotate`, `VK_KHR_maintenance11`, `OpenCL 3.1` on rusticl drivers).
- **Dependencies:** Driver-specific backends (`radeonsi`, `iris`, `panvk`, `pvr`, `RADV`, `panfrost`, `asahi`, `zink`, `llvmpipe`).
- **Integration role:** Input artifact for release-note generation and feature gating communication.
- **Risks:** No dates/versions/validation status; easy to misreport as already shipped.
- **Study notes:** Treat as staging backlog; cross-check with finalized `.rst` release notes before external use.

