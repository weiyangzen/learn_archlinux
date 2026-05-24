## `sources/graphics/mesa/docs/relnotes/6.5.1.rst`
- **Purpose:** Point release notes for Mesa 6.5.1 (bug-fix-focused follow-on to 6.5).
- **Important symbols/config:** New extension mentions (`GL_APPLE_vertex_array_object`, `GL_EXT_texture_sRGB`, `GL_EXT_gpu_program_parameters`), behavior change in `glVertexAttribARB` aliasing, parser acceptance of `vertex.weight`, and dispatch/API notes (`glXGetProcAddressARB` usage).
- **Dependencies:** DRI driver stack maturity; GLX/Xlib path; architecture-specific dispatch (SPARC) and multiple Unix build environments.
- **Integration role:** Historical marker of early GLSL/program pipeline hardening and DRI driver churn; documents API/ABI-facing behavior shifts.
- **Risks:** Silent app behavior changes from attribute alias removal; extension entrypoint availability assumptions; many bugfixes imply fragile paths (FBO, render-to-texture, fragment program limits).
- **Study notes:** Pair with 6.5 and 6.5.2 to track transition from feature introduction to stabilization.

## `sources/graphics/mesa/docs/relnotes/6.5.2.rst`
- **Purpose:** Incremental 6.5.x release emphasizing bug fixes plus Intel memory-manager milestone.
- **Important symbols/config:** “New DRI memory manager” (i915tex first), requirements callout (`DRM >= 2.2`, recent `xf86-video-intel`), feature impact list (FBO/PBO accel, copy/upload paths), `GLX_SGI_make_current_read` support additions.
- **Dependencies:** Tight coupling to kernel/user-space graphics stack versions (DRM, X.org intel driver).
- **Integration role:** Bridges old DRI memory handling toward newer buffer-centric paths; signals practical perf path for Intel.
- **Risks:** Version skew between Mesa/DRM/X driver can break expected features; deprecating driver hooks (`ResizeBuffers`, `GetBufferSize`) can affect out-of-tree drivers.
- **Study notes:** Useful for understanding pre-GEM Intel memory architecture decisions.

## `sources/graphics/mesa/docs/relnotes/6.5.3.rst`
- **Purpose:** Late 6.5 development release preceding 7.0, with major architectural work.
- **Important symbols/config:** OpenGL 2.0/2.1 API support introduced while keeping `libGL.so.1.5` ABI naming; new GLSL code generator; new VBO infrastructure replacing `array_cache`.
- **Dependencies:** Shared library ABI compatibility constraints on Unix; shader/program infrastructure shared across fixed-function and programmable paths.
- **Integration role:** Major inflection point from legacy array paths to VBO-centric rendering and unified shader execution model.
- **Risks:** Large internal rewrites (GLSL compiler, VBO module) imply regression surface despite release messaging.
- **Study notes:** Read immediately before/after 7.0 notes to separate “landed architecture” from “stabilized architecture.”

## `sources/graphics/mesa/docs/relnotes/6.5.rst`
- **Purpose:** Base 6.5 development release introducing GLSL-era functionality.
- **Important symbols/config:** Initial support for `GL_ARB_shader_objects`, `GL_ARB_shading_language_100`, `GL_ARB_vertex_shader`, `GL_ARB_fragment_shader`; added `GL_EXT_timer_query`, `GL_EXT_packed_depth_stencil`, `GL_EXT_framebuffer_blit`, `GL_ARB_half_float_pixel`; removed older occlusion/pixel-texture extensions.
- **Dependencies:** Early shader stack and driver interface changes (`Driver.Stencil*Separate`, render-to-texture hooks) required downstream driver updates.
- **Integration role:** Foundational shift to programmable pipeline in Mesa core.
- **Risks:** Explicit “known issue” on rendering to depth textures; interface churn for drivers.
- **Study notes:** Baseline for all 6.5.x bug-fix trends.

## `sources/graphics/mesa/docs/relnotes/7.0.1.rst`
- **Purpose:** First stable 7.0.x bugfix release.
- **Important symbols/config:** Adds missing OpenGL 2.0 entrypoints (`glVertexAttrib4*` variants), fixes GLSL/API query correctness (`GL_INFO_LOG_LENGTH`, `GL_SHADER_SOURCE_LENGTH`), and reverts `libOSMesa` soname compatibility to avoid link breakage.
- **Dependencies:** Cross-platform build health (MinGW, Windows project file cleanup), GLX Xlib driver behavior.
- **Integration role:** Stabilizes initial 7.0 API surface and ABI compatibility.
- **Risks:** ABI/soname handling shows packaging/linker fragility across downstream apps.
- **Study notes:** Good case study in release engineering tradeoff between versioning semantics and compatibility.

## `sources/graphics/mesa/docs/relnotes/7.0.2.rst`
- **Purpose:** Ongoing 7.0.x stabilization release with broader build and driver fixes.
- **Important symbols/config:** `DESTDIR` install support, pkg-config files (`gl`, `glu`, `glut`, `glw`), chipset support expansion (Intel G33/Q33/Q35), and compiler flags (`-fno-strict-aliasing`, `-fPIC`).
- **Dependencies:** Build/toolchain portability and distro packaging workflows.
- **Integration role:** Improves integration with packaging systems and broadens hardware support.
- **Risks:** Many crash fixes in draw/render paths indicate unstable edge cases (indirect rendering, large draws, zero-count draws).
- **Study notes:** Track emergence of distribution-friendly build metadata in Mesa releases.

## `sources/graphics/mesa/docs/relnotes/7.0.3.rst`
- **Purpose:** Bugfix-only stable release continuing 7.0.x hardening.
- **Important symbols/config:** GLSL correctness fixes (uniform/attribute sizing, `gl_FrontFacing`), FBO lifetime fixes, PBO transfer fixes, parser robustness.
- **Dependencies:** Shader compiler/linker stability and GLX indirect rendering correctness.
- **Integration role:** Consolidates shader API correctness for apps depending on strict GLSL behavior.
- **Risks:** Multiple crash-related fixes suggest prior unsafe failure paths in parser/FBO/object lifetimes.
- **Study notes:** Useful for understanding recurring failure classes: parser robustness, buffer-object IO, and state var parsing.

## `sources/graphics/mesa/docs/relnotes/7.0.4.rst`
- **Purpose:** Bugfix release plus selective feature enablement in drivers.
- **Important symbols/config:** Header updates (`glext.h`, `glxext.h`), OS build support additions (DragonFly, FreeBSD static config), i965 extension enablement (`GL_ARB_point_sprite`, `GL_EXT_texture_sRGB`, GLSL support).
- **Dependencies:** Khronos header sync and per-driver extension gating.
- **Integration role:** Marks i965 moving toward fuller modern feature profile.
- **Risks:** Enabling extensions in specific drivers can expose untested paths for apps that gate features by extension strings.
- **Study notes:** Compare with 7.1 where i965 GLSL and broader infrastructure cleanup continue.

## `sources/graphics/mesa/docs/relnotes/7.0.rst`
- **Purpose:** Stable 7.0 release delivering OpenGL 2.1 API support after 6.5.3.
- **Important symbols/config:** Focus on GLSL bugfixes and driver stability; no sweeping new infra compared to 6.5.3.
- **Dependencies:** R300 and GLX protocol reliability (`glXDestroyPBuffer` fix).
- **Integration role:** “Stabilization checkpoint” after heavy 6.5.3 refactors.
- **Risks:** Remaining shader/math/path correctness bugs in early 2.1 adoption window.
- **Study notes:** Treat as baseline stable target for pre-7.1 users.

## `sources/graphics/mesa/docs/relnotes/7.1.rst`
- **Purpose:** New development release with substantial internal build and driver changes.
- **Important symbols/config:** Autoconf-based configuration cleanup, reduced X server coupling, ATI R500 support in r300 DRI, i965 GLSL support note, explicit non-GEM statement and recommended `DRM 2.3.1`.
- **Dependencies:** Specific DRM version; old memory manager model (pre-GEM).
- **Integration role:** Transition release for build modernization and wider hardware enablement.
- **Risks:** Release explicitly warns about stability; architecture churn can affect downstream integrations.
- **Study notes:** Key for understanding Mesa’s shift from legacy build systems toward autoconf.

## `sources/graphics/mesa/docs/relnotes/7.10.1.rst`
- **Purpose:** Bugfix release for 7.10 with very large backport set.
- **Important symbols/config:** Heavy GLSL/glcpp correctness hardening, `GL_ARB_ES2_compatibility` API/dispatch plumbing (`glDepthRangef`, `glClearDepthf`, `glGetShaderPrecisionFormat`), memory allocator migration (`talloc` → `ralloc`), extensive i965/i915 fixes.
- **Dependencies:** GLSL compiler/parser generation pipeline, Gallium state tracker, LLVM interactions (llvmpipe/gallivm), GLX protocol encoding correctness.
- **Integration role:** Critical stabilization node for shader compiler correctness and ES2 compatibility in desktop stack.
- **Risks:** Huge cherry-pick volume raises regression risk despite bug-fix intent; autogenerated parser/lexer refreshes can alter compiler behavior widely.
- **Study notes:** Use contributor/commit list as subsystem map for 7.10 branch hotspots.

## `sources/graphics/mesa/docs/relnotes/7.10.2.rst`
- **Purpose:** Follow-up 7.10 bugfix release with narrower scope.
- **Important symbols/config:** GLSL redeclaration/initializer and function-call validation fixes; i965/r300/r600 bug fixes; note about reverted commits not listed.
- **Dependencies:** Shader linker/AST-to-HIR logic and Gallium st/mesa robustness.
- **Integration role:** Continues convergence on stable shader semantics and driver correctness.
- **Risks:** Commit-message bug ID mismatch note (`34367` vs `34376`) signals traceability noise.
- **Study notes:** Good for tracking how shader semantic validation was incrementally tightened.

## `sources/graphics/mesa/docs/relnotes/7.10.3.rst`
- **Purpose:** Bugfix release since 7.10.2, with broad subsystem touch.
- **Important symbols/config:** Build gating for flex/bison, renderbuffer `format` correctness fixes, GLSL recursion/freezing fixes, many i965/SNB and r300/r600 corrections.
- **Dependencies:** Toolchain prerequisites, GLX/DRI interaction, Gallium/llvmpipe + compiler behavior.
- **Integration role:** Stabilizes both build reliability and runtime correctness in mature 7.10 branch.
- **Risks:** Numerous GPU-hang and crash fixes indicate high-risk driver paths on Intel/Radeon generations.
- **Study notes:** Review alongside 7.11 to see which fixes were branch-specific versus carried forward.

## `sources/graphics/mesa/docs/relnotes/7.10.rst`
- **Purpose:** Major development release notes with exhaustive change log.
- **Important symbols/config:** New extensions (`GL_ARB_explicit_attrib_location`, `GL_ARB_texture_rg`, `GL_EXT_separate_shader_objects`, `GL_NV_primitive_restart`), new i965 fragment backend and Sandybridge support, massive subsystem churn (GLSL, i965, r600g, nv50, llvmpipe/gallivm, EGL/GLX, build systems).
- **Dependencies:** Strong dependency matrix across libdrm/kernel capabilities, LLVM behavior, parser generators, and multi-platform build tooling (autoconf/scons).
- **Integration role:** Architectural expansion release that seeds many later stability point releases (7.10.x, 7.11.x).
- **Risks:** Extremely high change volume across core/compiler/drivers; extension enablement can outpace maturity on some drivers.
- **Study notes:** Treat as a branch-level index; use commit author sections to prioritize subsystem deep dives.

## `sources/graphics/mesa/docs/relnotes/7.11.1.rst`
- **Purpose:** First bugfix release for 7.11.
- **Important symbols/config:** Focus on GLSL implicit conversion correctness, compressed-paletted texture handling for ES1.x, GLX/DRI2 coexistence fixes, i965/Ivybridge/SNB stability updates, meta save/restore correctness.
- **Dependencies:** DRI2/GLX interaction, Intel backend robustness, Gallium/swrast correctness.
- **Integration role:** Stabilizes aggressive 7.11 feature release for production usage.
- **Risks:** GPU hang / lockup bug volume suggests unstable hardware-specific paths remained.
- **Study notes:** Bug list is broad and practical; useful input for regression-test suite prioritization.

## `sources/graphics/mesa/docs/relnotes/7.11.2.rst`
- **Purpose:** Small follow-up bugfix release to 7.11.1.
- **Important symbols/config:** Fixes build warning-as-error issue and CopyTexImage RGBA→LA handling; removes reliance on `ctx->Driver.CopyTexImage*` hooks.
- **Dependencies:** Core/meta texture copy paths and Intel stencil handling with DRI2 backend.
- **Integration role:** Quick corrective release for regressions introduced in 7.11.1.
- **Risks:** Hook-removal changes can affect out-of-tree drivers expecting old callbacks.
- **Study notes:** Short release; best read as patchset delta to 7.11.1 rather than standalone milestone.

## `sources/graphics/mesa/docs/relnotes/7.11.rst`
- **Purpose:** Development release with many new ARB/EXT features and major backend evolution.
- **Important symbols/config:** Broad extension enablement across Gallium/swrast/i965, 16-wide FS execution in i965, initial Ivybridge support, removal of old MSVC project files and `GL_SGI_texture_color_table` in swrast.
- **Dependencies:** Gallium capability coverage, i965 backend maturity, GLX/EGL/DRI plumbing.
- **Integration role:** Feature-heavy platform step beyond 7.10 with large regression surface.
- **Risks:** Very long bug list including many regressions from 7.10.3; driver/compiler interactions were fragile.
- **Study notes:** Use this note set as a “known-regression ledger” when auditing 7.11 branch behavior.

## `sources/graphics/mesa/docs/relnotes/7.2.rst`
- **Purpose:** Stable bugfix release after 7.1 development cycle.
- **Important symbols/config:** Explicitly non-GEM, DRI2 prototype removed, recommends `DRM 2.3.1`, plus i965 G41 support.
- **Dependencies:** Legacy (pre-GEM) memory manager stack.
- **Integration role:** Stabilizes post-7.1 code while intentionally stepping back from early DRI2.
- **Risks:** Feature/backport mismatch risk if users expect master-branch GEM behavior.
- **Study notes:** Important for understanding the temporary divergence between release branch and master architecture.

## `sources/graphics/mesa/docs/relnotes/7.3.rst`
- **Purpose:** Development release after 7.2.
- **Important symbols/config:** GLSL 1.20 support; Intel DRI moves to GEM + DRI2; deprecates legacy interfaces (`XMesa`, `FXMesa`, Allegro, old headers).
- **Dependencies:** New Intel memory/display stack and updated build/runtime assumptions.
- **Integration role:** Migration point away from legacy APIs toward modern Linux graphics plumbing.
- **Risks:** Deprecation/removal may break downstream code that still includes deprecated headers/interfaces.
- **Study notes:** Pair with 7.2 to capture GEM/DRI2 transition timing.

## `sources/graphics/mesa/docs/relnotes/7.4.1.rst`
- **Purpose:** Stable 7.4.x bugfix release.
- **Important symbols/config:** Fixes GLSL variable indexing edge cases (`gl_EyePlane[]`, `gl_ObjectPlane[]`), DRI2 front-buffer fixes, hash lock/deadlock concerns.
- **Dependencies:** DRI2 behavior and shader program generation paths.
- **Integration role:** Reliability patching on top of 7.4 baseline.
- **Risks:** DRI2 front-buffer path noted as “not quite complete,” signaling incomplete closure.
- **Study notes:** Useful for front-buffer and context synchronization bug history.

## `sources/graphics/mesa/docs/relnotes/7.4.2.rst`
- **Purpose:** Incremental bugfix release for 7.4 branch.
- **Important symbols/config:** Front-buffer rendering fix for DRI1, swrast texture rectangle clamp/filter bug, texture-object lifetime leak, i965 GLSL and R300 memory reference fix.
- **Dependencies:** DRI1/DRI2 coexistence and per-driver texture lifecycle handling.
- **Integration role:** Continues rendering-path stabilization across software and hardware drivers.
- **Risks:** Memory/lifetime bugs in texture paths can present as hard-to-reproduce crashes.
- **Study notes:** Track texture state validation and lifecycle fixes across 7.4.x.

## `sources/graphics/mesa/docs/relnotes/7.4.3.rst`
- **Purpose:** Bugfix release with mixed core/driver corrections.
- **Important symbols/config:** FBO attachment rule fix for depth/stencil textures, `GL_VERTEX_ARRAY_BINDING_APPLE` query support, VBO crash fix, viewport clamp correction.
- **Dependencies:** API correctness in GLX/FBO/VBO and software rasterizer path.
- **Integration role:** Strengthens standards conformance and platform interoperability.
- **Risks:** Multiple memory leak/reference bugs indicate resource-management fragility in this era.
- **Study notes:** Includes both conformance-oriented and crash-oriented fixes; good for test coverage derivation.

## `sources/graphics/mesa/docs/relnotes/7.4.4.rst`
- **Purpose:** Emergency-style micro bugfix release immediately after 7.4.3.
- **Important symbols/config:** Single listed fix: i965/i915 segfault during screen destruction.
- **Dependencies:** Intel driver teardown paths.
- **Integration role:** Targeted stability patch.
- **Risks:** Minimal release scope implies a high-impact blocker fix.
- **Study notes:** Shows branch practice of rapid point releases for critical regressions.

## `sources/graphics/mesa/docs/relnotes/7.4.rst`
- **Purpose:** Stable development release from 7.3 baseline.
- **Important symbols/config:** Adds `MESA_GLX_FORCE_DIRECT`; reports GLSL version 1.20 via `GL_SHADING_LANGUAGE_VERSION`; updates `glxext.h` version 48.
- **Dependencies:** GLX behavior for software/Xlib driver and shader query plumbing.
- **Integration role:** Consolidates 7.3-era transitions into stable branch.
- **Risks:** Mixed bugfix profile suggests still-active correctness issues in uniform handling and array textures.
- **Study notes:** Good “anchor” document for 7.4.x bugfix sequence.

## `sources/graphics/mesa/docs/relnotes/7.5.1.rst`
- **Purpose:** First bugfix release for 7.5 (Gallium-focused generation).
- **Important symbols/config:** New configure knobs `--with-max-width` / `--with-max-height`; many Gallium and Intel rendering fixes; display mode edge cases (`glBegin/glEnd`, selection/feedback).
- **Dependencies:** Gallium3D path maturity and driver-specific front/swap behavior.
- **Integration role:** Stabilizes early Gallium adoption in practical workloads.
- **Risks:** Core rendering path fixes plus cross-compilation fixes indicate broad integration friction.
- **Study notes:** Track as early indicator of Gallium production-readiness issues.

## `sources/graphics/mesa/docs/relnotes/7.5.2.rst`
- **Purpose:** Follow-up bugfix release for 7.5.x.
- **Important symbols/config:** Intel B43 detection, display-list compilation of `glUseProgram`/`glUniform*`, GLSL version-directive linker/preprocessor fix (Wine-facing), Gallium mipmap and drawpixels corrections.
- **Dependencies:** Display list compiler behavior with shader APIs, Gallium texture/mipmap internals.
- **Integration role:** Improves app compatibility (notably Wine and shader-heavy apps).
- **Risks:** Shader/display-list interaction historically brittle; fixes suggest previous undefined behavior.
- **Study notes:** Important for understanding when shader program state became reliably display-list-compilable.

## `sources/graphics/mesa/docs/relnotes/7.5.rst`
- **Purpose:** Development release introducing Gallium3D architecture in Mesa.
- **Important symbols/config:** Gallium drivers listed (softpipe, i915, Cell, nouveau, R300) with explicit incompleteness warning; added extensions (`GL_ARB_framebuffer_object`, `GL_EXT_texture_swizzle`, `GL_NV_texture_env_combine4`, etc.); GLSL linker/varying-limit improvements.
- **Dependencies:** New Gallium abstraction layer and shader-capable hardware assumptions.
- **Integration role:** Foundational architectural shift from classic Mesa driver model toward Gallium ecosystem.
- **Risks:** Explicitly warns several Gallium drivers were incomplete; extension availability may not imply robust implementation.
- **Study notes:** Core historical reference for Mesa’s modern driver architecture transition.
