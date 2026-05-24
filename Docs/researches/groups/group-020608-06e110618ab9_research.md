## `sources/graphics/mesa/docs/relnotes/17.0.5.rst`
- **Purpose:** Patch release notes for Mesa 17.0.5 (bug-fix-only) with one explicit GL validation bug fix.
- **Important symbols/config:** OpenGL 4.5 capability caveat; compatibility contexts not supported; tarball SHA256s.
- **Dependencies touched (from change log):** i965/anv/radv/radeonsi/r600/nvc0/nir/vbo/util/queue, plus automake/configure plumbing.
- **Integration role:** Documents stabilization work across GL, Vulkan, Intel/AMD/Nouveau paths between 17.0.4 and 17.0.5.
- **Risks:** “cherry-ignore” entries mix with real landed changes; readers can over-assume all listed commits are in-tree.
- **Study notes:** Early signal that sampler-type validation and Vulkan cache/flush correctness were active hotspots.

## `sources/graphics/mesa/docs/relnotes/17.0.6.rst`
- **Purpose:** Bug-fix release notes for 17.0.6 with two explicit bug references (linking symbol + YUV conversion precision).
- **Important symbols/config:** Same OpenGL 4.5 context caveat; SHA256 package integrity.
- **Dependencies touched:** Heavy CI/build-system churn (Travis, scons, automake), plus EGL/Wayland/Android, RADV/ANV, radeonsi.
- **Integration role:** Serves as maintenance bridge with lots of build-matrix hardening and platform gating checks.
- **Risks:** Large CI/build changes in a point release can mask functional regressions unrelated to rendering logic.
- **Study notes:** Good reference for how Mesa point releases often combine runtime fixes and toolchain portability work.

## `sources/graphics/mesa/docs/relnotes/17.0.7.rst`
- **Purpose:** 17.0.7 bug-fix notes focused on Wayland regressions, memory leak, and Intel rendering correctness.
- **Important symbols/config:** OpenGL 4.5 caveat + checksums, no new features.
- **Dependencies touched:** egl/wayland + vulkan/wsi/wayland event-queue work; i965/blorp/vec4; renderonly/vc4; etnaviv.
- **Integration role:** Consolidates synchronization and queueing fixes across EGL/Vulkan Wayland stacks.
- **Risks:** Wayland roundtrip/event queue behavior is timing-sensitive; regressions may appear only in compositor-specific flows.
- **Study notes:** Useful snapshot of repeated “surface lost / back buffer / queue” class issues in this era.

## `sources/graphics/mesa/docs/relnotes/17.1.0.rst`
- **Purpose:** Development release notes introducing 17.1 feature set and a very large resolved bug list.
- **Important symbols/config:** Feature matrix per driver (ARB/NV extensions, OpenGL level bumps); config-option deprecations.
- **Dependencies touched:** Broadly all major drivers and compiler paths (GLSL/NIR/SPIR-V), build systems, platform loaders.
- **Integration role:** Baseline for the 17.1 branch; defines branch policy and ABI/config shifts.
- **Risks:** High churn; mixed API, compiler, and driver changes increase cross-feature regression surface.
- **Study notes:** Key anchor file for tracing when options like `--enable-llvm` superseded prior flags.

## `sources/graphics/mesa/docs/relnotes/17.1.1.rst`
- **Purpose:** First 17.1 stable point release notes; targeted backports after 17.1.0.
- **Important symbols/config:** Same GL 4.5 caveat; two listed bug fixes; SHA256s.
- **Dependencies touched:** radeonsi/radv/anv/i965/etnaviv/virgl/renderonly/build scripts.
- **Integration role:** Stabilizes newly introduced 17.1 codepaths while continuing enablement (Raven IDs, Vega IDs).
- **Risks:** **Date inconsistency** (March 25, 2017 appears earlier than 17.1.0 dated May 10, 2017).
- **Study notes:** Good example of release-note metadata that may need external verification before timeline analysis.

## `sources/graphics/mesa/docs/relnotes/17.1.10.rst`
- **Purpose:** Late 17.1 bug-fix release notes with focus on compute program leak and multiple AMD/Intel fixes.
- **Important symbols/config:** GL 4.5 caveat, checksums, no new features.
- **Dependencies touched:** osmesa/libunwind, vc4 UAF fixes, radv/radeonsi, anv descriptors, st/glsl_to_tgsi, util atomics.
- **Integration role:** End-of-series hardening release with backport hygiene (`cherry-ignore` maintenance).
- **Risks:** Encoding artifact in contributor name (`Nicolai HÃƒÂ¤hnle`) indicates text-quality issues for parsers.
- **Study notes:** Shows recurring themes: memory lifetime bugs, atomics portability, and GFX9 workarounds.

## `sources/graphics/mesa/docs/relnotes/17.1.2.rst`
- **Purpose:** 17.1.2 bug-fix notes covering Wayland regressions and build failures.
- **Important symbols/config:** Platform/configure restructuring (`--with-platforms`, surfaceless default, stricter platform checks).
- **Dependencies touched:** configure/automake, EGL/Wayland, RADV/ANV memory model transitions, legacy r100/r200.
- **Integration role:** Important branch point for platform-detection logic and stricter build-time validation.
- **Risks:** Large configure refactor in patch release can alter downstream distro build outcomes.
- **Study notes:** Valuable for tracking when platform capability guards (`HAVE_*_PLATFORM`) were normalized.

## `sources/graphics/mesa/docs/relnotes/17.1.3.rst`
- **Purpose:** Small bug-fix release with GLX current-display regression and Vulkan SGPR/descriptor handling.
- **Important symbols/config:** Standard GL 4.5 caveat/checksums.
- **Dependencies touched:** xlib/glx, radv pipeline/SGPR state, i965 HiZ sync, etnaviv transfer, swr C++ requirement relaxation.
- **Integration role:** Incremental correctness release emphasizing state tracking consistency.
- **Risks:** API-facing GLX fix indicates user-visible breakage in nonstandard FakeGLX contexts.
- **Study notes:** Good release to inspect for minimal-diff patching style in stable branches.

## `sources/graphics/mesa/docs/relnotes/17.1.4.rst`
- **Purpose:** 17.1.4 bug-fix notes with broad bug list (EGL thread safety, i965/radv/radeonsi issues).
- **Important symbols/config:** Added `-pthread` linkage fix; `khrplatform.h` install behavior when EGL disabled.
- **Dependencies touched:** egl/display platform detection, i965 cache/barrier work, etnaviv blit/clear correctness, amdgpu winsys deadlock.
- **Integration role:** Major stabilization pass across threading, synchronization, and platform packaging.
- **Risks:** Thread-safety and deadlock fixes imply prior race conditions; hard to validate exhaustively.
- **Study notes:** Useful for identifying concurrency-driven fixes in EGL and AMD winsys code.

## `sources/graphics/mesa/docs/relnotes/17.1.5.rst`
- **Purpose:** Bug-fix release notes focusing on allocation limits, GLES builtins correctness, and stencil allocation.
- **Important symbols/config:** xlocale detection/build portability; no feature additions.
- **Dependencies touched:** radeon winsys memory policy, ac/nir image atomics, spirv bitcast, swr/svga fixes, st/wgl pixel format.
- **Integration role:** Keeps 17.1 viable on diverse compilers/platforms while fixing runtime correctness.
- **Risks:** Memory-cap policy (70% VRAM) may trade stability for performance in edge workloads.
- **Study notes:** Good snapshot of how old toolchains and API corner cases were handled in backports.

## `sources/graphics/mesa/docs/relnotes/17.1.6.rst`
- **Purpose:** 17.1.6 bug-fix notes with tearing/hang/game issues and extensive cherry-ignore maintenance.
- **Important symbols/config:** Wayland surface extension v6 advertised for anv/radv; SWR GCC requirement lowered.
- **Dependencies touched:** dri3 loader sync, radv SI/CIK fixes, anv attachment/layout handling, st/mesa framebuffer revalidate.
- **Integration role:** Reliability release with many subtle synchronization/cache/invalidation fixes.
- **Risks:** Mixed real patches and cherry-ignore noise increases ambiguity for automated changelog mining.
- **Study notes:** Highlights recurrent fence/swapbuffer scheduling problems in DRI3 path.

## `sources/graphics/mesa/docs/relnotes/17.1.7.rst`
- **Purpose:** 17.1.7 bug-fix notes centered on RADV freezes, GLSL type assertions, format support, WGL swap stalls.
- **Important symbols/config:** Standard no-feature point release framing.
- **Dependencies touched:** radv flush/MSAA/denorm behavior, i965 blit relocs, glsl ast updates, util/compiler guards.
- **Integration role:** Continues branch hardening of Vulkan + compiler edge cases.
- **Risks:** Multiple GPU-hang fixes indicate high fragility in command stream/fence handling on SI-era hardware.
- **Study notes:** Shows close coupling between NIR/GLSL optimizer correctness and runtime stability.

## `sources/graphics/mesa/docs/relnotes/17.1.8.rst`
- **Purpose:** 17.1.8 bug-fix notes for copy-image regression and compressed texture subimage crash.
- **Important symbols/config:** No new features; checksum metadata.
- **Dependencies touched:** mesa texture face-copy logic, radv framebuffer null handling, i965 URB emission, egl/wayland roundtrip.
- **Integration role:** Narrow correctness patch release with targeted rendering/data-path fixes.
- **Risks:** Cubemap/compressed path fixes often cover sparse test space; latent format-specific issues may remain.
- **Study notes:** Demonstrates fast follow-up cadence for regressions introduced in prior maintenance releases.

## `sources/graphics/mesa/docs/relnotes/17.1.9.rst`
- **Purpose:** 17.1.9 bug-fix notes for s390x, xlocale removal, and readpixels cleanup warning.
- **Important symbols/config:** Continues branch baseline; no features.
- **Dependencies touched:** radv usage/hash state, egl wayland leak fixes, big-endian gallivm path, vbo minmax key.
- **Integration role:** Portability and correctness tightening across architecture endianness and memory safety.
- **Risks:** Endian-specific fixes imply non-x86 paths were under-tested and potentially still fragile.
- **Study notes:** Good release for understanding BE support maintenance in Mesa.

## `sources/graphics/mesa/docs/relnotes/17.2.0.rst`
- **Purpose:** Development release notes for 17.2 with new extension exposure and massive bug closure list.
- **Important symbols/config:** New GL features per driver; explicit change: `GL_APPLE_vertex_array_object` support removed.
- **Dependencies touched:** All major subsystems; broad Vulkan/GL/build/platform interactions.
- **Integration role:** Defines 17.2 feature baseline and accumulated fixes from 17.1.x cycle.
- **Risks:** Very high integration complexity; removal of extension support can affect compatibility expectations.
- **Study notes:** Core reference for migration from 17.1 stable into 17.2 development branch.

## `sources/graphics/mesa/docs/relnotes/17.2.1.rst`
- **Purpose:** First 17.2 stable bug-fix release notes with focus on RADV GFX9 and shader-cache pointer serialization.
- **Important symbols/config:** No new features; standard GL 4.5 caveat.
- **Dependencies touched:** radv winsys/image paths, i965 mapping/subslice mode, glsl cache blob layout fixes.
- **Integration role:** Stabilizes early 17.2 regressions and cleans serialization invariants.
- **Risks:** Mixed contributor-name encoding artifact (`Nicolai HÃƒÂ¤hnle`) again affects tooling quality.
- **Study notes:** Important for shader cache ABI safety and pointer-elimination rationale.

## `sources/graphics/mesa/docs/relnotes/17.2.2.rst`
- **Purpose:** 17.2.2 bug-fix notes addressing armel build, compute-program leak, LLVM5/SCons support.
- **Important symbols/config:** `-latomic` detection, libunwind distcheck enablement.
- **Dependencies touched:** vc4 UAF and retry fixes, radv/nir/gfx9 image ops, i965 atomic intrinsics, egl/dri2 swap fallback.
- **Integration role:** Portability + memory-safety heavy patch release.
- **Risks:** Multiple UAF fixes in vc4 indicate serious lifetime-management defects.
- **Study notes:** Useful for build-system evolution alongside driver fixes in one release.

## `sources/graphics/mesa/docs/relnotes/17.2.3.rst`
- **Purpose:** 17.2.3 bug-fix notes for Xorg startup regressions, SCons 3, Vulkan KMS crash.
- **Important symbols/config:** No feature changes; update cadence continues.
- **Dependencies touched:** radv LLVM lowering, anv fill-buffer/attachments, glsl blob overrun checks, util/queue race fix.
- **Integration role:** Mid-branch reliability release with strong emphasis on robustness checks.
- **Risks:** Queue/race fixes and UAF-like fixes imply concurrency bugs may still surface under stress.
- **Study notes:** Good source for “defensive API” trend: returning false on blob growth/read failures.

## `sources/graphics/mesa/docs/relnotes/17.2.4.rst`
- **Purpose:** 17.2.4 bug-fix notes for VAAPI constant-buffer regression and OpenCL LLVM build issue.
- **Important symbols/config:** Includes reverts (e.g., ATI_fragment_shader texture updates).
- **Dependencies touched:** radv image offset width, intel constant-buffer mode revert, clover/clang compatibility, vc4 aliasing.
- **Integration role:** Corrective release balancing forward fixes with selective reverts.
- **Risks:** Reverts indicate prior fixes had side effects; branch stability depended on rollback strategy.
- **Study notes:** Valuable for identifying when revert-first policy is used in stable branches.

## `sources/graphics/mesa/docs/relnotes/17.2.5.rst`
- **Purpose:** 17.2.5 bug-fix notes for linker precision regression, shader ballot tests, r600 endless-loop optimizer.
- **Important symbols/config:** No new features; AMD GFX9 and i965 BLORP updates.
- **Dependencies touched:** radv GFX9 output constraints, r600/sb scheduler bailout, st/dri modifier exposure guard.
- **Integration role:** Continues tightening shader compiler correctness and hardware workarounds.
- **Risks:** Optimizer loop bailout can avoid hangs but may degrade code quality/perf in corner cases.
- **Study notes:** Good case of balancing correctness vs optimization aggressiveness.

## `sources/graphics/mesa/docs/relnotes/17.2.6.rst`
- **Purpose:** 17.2.6 bug-fix notes with broad GLX/EGL/i965/radv/r600 corrections and multiple CTS-related hangs.
- **Important symbols/config:** opencl ICD install path de-hardcoding; glvnd check loosening.
- **Dependencies touched:** intel fs/eu predicates & 64-bit handling, radv syncobj lifetime, egl wayland fallback.
- **Integration role:** High-density stabilization release before 17.2 endgame.
- **Risks:** Many low-level compiler register-stride and MOV_INDIRECT fixes indicate fragile codegen paths.
- **Study notes:** Strong release for studying Intel backend hazard/contiguity fixes.

## `sources/graphics/mesa/docs/relnotes/17.2.7.rst`
- **Purpose:** 17.2.7 bug-fix notes covering depth/stencil format errors, interpolation semantics, compute ID correctness.
- **Important symbols/config:** Documentation corrected to remove wrongly listed bug from prior release.
- **Dependencies touched:** glsl symbol table/linker checks, r600/radeonsi fast clear and DCC import/export fixes, i965 fast-clear disable on gen9+.
- **Integration role:** Consolidates correctness in shader language semantics and depth/stencil handling.
- **Risks:** Disabling fast-clears on gen9+ can reduce performance; done to avoid correctness failures/hangs.
- **Study notes:** Tracks interplay of correctness fixes and perf regressions in aux/compression paths.

## `sources/graphics/mesa/docs/relnotes/17.2.8.rst`
- **Purpose:** 17.2.8 bug-fix notes for Vulkan multi-layer blit and SPIR-V crash path.
- **Important symbols/config:** no feature changes; checksum update.
- **Dependencies touched:** spirv block load, radv multi-layer blits, i965 pull-load offset temp handling, r600 DX10 clamp.
- **Integration role:** Narrow stability update close to branch end.
- **Risks:** Multi-layer image path fixes suggest prior assumptions about single-layer operations.
- **Study notes:** Good minimal release for tracing specific Vulkan blit fixes through later branches.

## `sources/graphics/mesa/docs/relnotes/17.3.0.rst`
- **Purpose:** Development release notes introducing 17.3 features, including integrated S3TC (`libtxc_dxtn`) and new extensions.
- **Important symbols/config:** Feature exposure changes + huge bug list; notes kernel dependency caveat for native fence sync.
- **Dependencies touched:** wide cross-stack coverage (GL, Vulkan, drivers, build).
- **Integration role:** Baseline definition for 17.3 branch behavior and compatibility shifts.
- **Risks:** Integrating formerly external S3TC path changes legal/packaging/runtime assumptions downstream.
- **Study notes:** Key pivot release for texture compression feature policy.

## `sources/graphics/mesa/docs/relnotes/17.3.1.rst`
- **Purpose:** 17.3.1 bug-fix notes, largely focused on carrying 17.2.8-era fixes into 17.3 stable.
- **Important symbols/config:** no new features; added sha1 test wiring in scons.
- **Dependencies touched:** radv blits/debug-report exposure, i965 MOCS scheme, shader cache/debug utilities.
- **Integration role:** First stabilization pass after 17.3.0 feature expansion.
- **Risks:** Disabling/altering extension exposure (`VK_EXT_debug_report`) can impact app behavior assumptions.
- **Study notes:** Shows selective feature de-advertising as a stability tactic.

## `sources/graphics/mesa/docs/relnotes/17.3.2.rst`
- **Purpose:** 17.3.2 bug-fix notes for i965 observer issue and workaround drirc expansion.
- **Important symbols/config:** Adds `AllowGLSLCrossStageInterpolationMismatch` workaround hooks.
- **Dependencies touched:** radv gfx9 blit/copy/depth-stencil layout handling, EGL platform software path behavior.
- **Integration role:** Tightens Vulkan image operations and app-specific compatibility controls.
- **Risks:** Workaround proliferation may hide spec violations but improve real-world app compatibility.
- **Study notes:** Good release for studying drirc-driven compatibility mechanisms.

## `sources/graphics/mesa/docs/relnotes/17.3.3.rst`
- **Purpose:** 17.3.3 bug-fix notes with heavy RADV resolve/queue fixes and GLSL std430 correction.
- **Important symbols/config:** Mako template import handling noted for anv extension generation.
- **Dependencies touched:** radv resolve/subpass/cache ops, anv primary-state consistency, loader/dri3 renderbuffer lifetime.
- **Integration role:** Addresses Vulkan correctness under complex subpass/compute-queue scenarios.
- **Risks:** Many resolve and cache-ordering changes suggest prior ordering bugs with high GPU-hang potential.
- **Study notes:** Important for debugging attachment mapping/resolve behaviors in RADV.

## `sources/graphics/mesa/docs/relnotes/17.3.4.rst`
- **Purpose:** 17.3.4 bug-fix notes with major i965 CCS/perf/hang work and broad Vulkan/meta cleanup.
- **Important symbols/config:** `VK_KHX_multiview` advertisement stopped in radv/anv.
- **Dependencies touched:** i965 cache tracking, aux usage handling, radv meta resolve policies, configure/meson cherry-ignore churn.
- **Integration role:** Large stabilization release combining performance recovery and hang prevention.
- **Risks:** Re-enabling fast-clears after prior disable creates regression risk if guard logic incomplete.
- **Study notes:** Crucial for understanding gen9 CCS_D incident-response sequence.

## `sources/graphics/mesa/docs/relnotes/17.3.5.rst`
- **Purpose:** 17.3.5 tiny maintenance release; effectively one functional fix plus version/docs updates.
- **Important symbols/config:** no bugs listed, only `ac/nir` typo/conflict resolution fix.
- **Dependencies touched:** minimal (`ac/nir` + docs/version).
- **Integration role:** Micro-release for low-risk patch delivery.
- **Risks:** Sparse changelog reduces traceability if downstream sees unrelated regressions.
- **Study notes:** Example of “surgical” point release practice.

## `sources/graphics/mesa/docs/relnotes/17.3.6.rst`
- **Purpose:** 17.3.6 bug-fix notes targeting Intel compute/CCS-related crashes and hangs.
- **Important symbols/config:** no new features.
- **Dependencies touched:** i965 draw aux usage/resolves, compute dispatch RT dependency handling.
- **Integration role:** Focused Intel stabilization following 17.3.4/17.3.5 aux-state churn.
- **Risks:** Aux-state state-machine changes can introduce subtle rendering regressions outside covered bugs.
- **Study notes:** Good file for tracing final fixes to gen9 CCS compute interaction issues.

## `sources/graphics/mesa/docs/relnotes/17.3.7.rst`
- **Purpose:** 17.3.7 bug-fix notes with wide bug list (RADV fences, WebGL flicker, Wayland compile, SWR build, etc.).
- **Important symbols/config:** standard metadata; many cherry-ignore updates.
- **Dependencies touched:** RADV fence wait semantics, i965 pull loads/sbe fixes, r600 callstack workaround, loader vtable callback reinstatement.
- **Integration role:** Late-branch aggregate stabilization across many subsystems.
- **Risks:** Extremely broad patch surface for a point release; higher chance of interaction regressions.
- **Study notes:** Contains many “fix of fix” patterns worth tracking when auditing branch maturity.

## `sources/graphics/mesa/docs/relnotes/17.3.8.rst`
- **Purpose:** 17.3.8 bug-fix notes for Nine tracking issues, copy-image regressions, shader compiler assertions.
- **Important symbols/config:** endian-detection build logic update (meson/configure).
- **Dependencies touched:** st/nine, anv pipeline compile-fail handling, i965 texture cache invalidation, NIR/GLSL loop-unroll fixes.
- **Integration role:** Final-wave correctness fixes emphasizing compiler and D3D9 state tracker stability.
- **Risks:** Loop-unroll fixes indicate potential optimizer non-termination in corner cases.
- **Study notes:** Useful when studying how NIR and GLSL pass ordering affects termination and correctness.

## `sources/graphics/mesa/docs/relnotes/17.3.9.rst`
- **Purpose:** 17.3.9 bug-fix notes for debug message leaks, i965/radeonsi/radv correctness, and utility varargs safety.
- **Important symbols/config:** clarifies version override behavior comments (`MESA_GLES_VERSION_OVERRIDE`/GL override logic).
- **Dependencies touched:** util `va_list` safety, NIR indirect deref/interp handling, st/nine FF shader constants.
- **Integration role:** End-stage cleanup release for memory/resource lifetime and edge-case correctness.
- **Risks:** Low-level varargs and memory-free fixes can affect many callsites indirectly.
- **Study notes:** Good for studying postmortem cleanup of long-running leak reports.

## `sources/graphics/mesa/docs/relnotes/18.0.0.rst`
- **Purpose:** Development release notes for 18.0 with major feature exposure (r600 compute-era GL features, Cannonlake support).
- **Important symbols/config:** i965 disk shader cache toggle semantics; program binary support note.
- **Dependencies touched:** cross-driver feature enablement plus extensive bug list spanning build/runtime/compiler.
- **Integration role:** Sets 18.0 development baseline and feature expectations.
- **Risks:** Big feature uplift on older architectures (r600/evergreen) can expose latent compiler/backend issues.
- **Study notes:** Key historical marker for r600 OpenGL 4.3-era functionality.

## `sources/graphics/mesa/docs/relnotes/18.0.1.rst`
- **Purpose:** First 18.0 stable point release notes carrying many 17.3.8/17.3.9 fixes forward.
- **Important symbols/config:** significant meson/autotools parity and symlink/versioning corrections.
- **Dependencies touched:** st/nine, nir lower passes, radv resolve logic, freedreno a5xx fixes, build system pathing.
- **Integration role:** Stabilizes 18.0.0 while improving build-system reliability.
- **Risks:** Build-system fixes (especially DESTDIR/symlink behavior) can break downstream packaging scripts.
- **Study notes:** Good release for meson migration-era issues.

## `sources/graphics/mesa/docs/relnotes/18.0.2.rst`
- **Purpose:** 18.0.2 bug-fix notes for debug leaks, GFX9/RADV scissor issues, and EGL drawable update consistency.
- **Important symbols/config:** checksum format changed to explicit `SHA256:` labels.
- **Dependencies touched:** radv scissor/IB submit limits, i965 scheduler deps/size_read semantics, st/dri drawable lifetime.
- **Integration role:** Incremental runtime + build correctness maintenance.
- **Risks:** Includes a revert of a just-landed st/dri dangling-pointer fix, signaling unresolved tradeoffs.
- **Study notes:** Track this release when investigating drawable lifetime regressions across 18.0.x.

## `sources/graphics/mesa/docs/relnotes/18.0.3.rst`
- **Purpose:** 18.0.3 bug-fix notes focused on Vulkan texture3d demo crashes/asserts.
- **Important symbols/config:** no feature changes.
- **Dependencies touched:** radv imported BO resource cleanup, anv allocator pool behavior, util_queue deadlock fix.
- **Integration role:** Narrow hotfix release for high-impact Vulkan regressions.
- **Risks:** Targeted fixes may not cover broader memory-allocation edge cases in similar paths.
- **Study notes:** Useful for debugging SIGBUS/relocation handling in RADV winsys.

## `sources/graphics/mesa/docs/relnotes/18.0.4.rst`
- **Purpose:** 18.0.4 bug-fix notes for r600/radv rendering issues and KBL hang cases.
- **Important symbols/config:** includes OpenCL autotools link-order fix.
- **Dependencies touched:** radv logic-op/sign conversion/resolve layering, r600 constant bounds, i965/anv PIPE_CONTROL stall bits.
- **Integration role:** Correctness/perf balance release with mixed GL/Vulkan/media fixes.
- **Risks:** GPU hang fixes in desktop compositors imply sensitivity to command ordering/stalls.
- **Study notes:** Useful for comparing ISP disable stall handling between i965 and anv.

## `sources/graphics/mesa/docs/relnotes/18.0.5.rst`
- **Purpose:** 18.0.5 bug-fix notes for display list `glUniform*ui`, RADV compute shader crash, and image load/store correctness.
- **Important symbols/config:** touches addrlib NDEBUG concern; no new features.
- **Dependencies touched:** i965 buffer texture range helpers, spirv CFG loop traversal fix, etnaviv rnndb tarball inclusion.
- **Integration role:** Late 18.0 branch hardening around shader/image correctness and API completeness.
- **Risks:** Revert in image-unit validation logic indicates prior simplification broke real workloads.
- **Study notes:** Strong reference for GL image load/store edge handling across classic + gallium paths.

## `sources/graphics/mesa/docs/relnotes/18.1.0.rst`
- **Purpose:** Development release notes for 18.1 introducing compatibility-profile and extension additions (incl. semaphore extensions, i965 shader cache default-on).
- **Important symbols/config:** Compatibility contexts may report lower version; explicit policy shift from earlier wording.
- **Dependencies touched:** very broad; includes NIR transition impacts, meson/build, Vulkan and classic drivers.
- **Integration role:** Sets 18.1 development baseline and compatibility posture.
- **Risks:** Massive bug list and feature additions imply high regression potential in early 18.1.x.
- **Study notes:** Key file for tracking shift in compatibility-context messaging and cache default behavior.

## `sources/graphics/mesa/docs/relnotes/18.1.1.rst`
- **Purpose:** 18.1.1 bug-fix release notes; no explicit bug IDs listed, mostly backported changes.
- **Important symbols/config:** no new features; release bookkeeping done in docs/version.
- **Dependencies touched:** radv multiview/logic ops, virgl texture-buffer alignment, i965 miptree aux buffer unification.
- **Integration role:** First stabilization release for 18.1 branch.
- **Risks:** “None” bug section with many functional changes can under-communicate impact.
- **Study notes:** Useful to compare against 18.0.5 to see direct carry-forward of fixes.

## `sources/graphics/mesa/docs/relnotes/18.1.2.rst`
- **Purpose:** 18.1.2 bug-fix notes (though bug list says none) with significant radv/i965 build and resource fixes.
- **Important symbols/config:** **Checksum anomaly**: lists `mesa-18.1.1` filenames under 18.1.2.
- **Dependencies touched:** radv GFX9 merged shader logic, atomic checks in build systems, i965 screen modifier query behavior.
- **Integration role:** Strengthens 18.1 branch around shader cache, atomics portability, and Vulkan stability.
- **Risks:** Metadata mismatch in checksums can mislead artifact verification tooling.
- **Study notes:** Flag this file when building automated release-data ingestion.

## `sources/graphics/mesa/docs/relnotes/18.1.3.rst`
- **Purpose:** 18.1.3 bug-fix notes for RADV sparse MRT, copy-prop safety with SSBO/shared vars, ProgramBinary XFB metadata.
- **Important symbols/config:** header body typo: says “Mesa 18.1.2 implements…” in 18.1.3 notes.
- **Dependencies touched:** glsl copy-prop restrictions, radv HTILE/TCS regs/bind points, meson auto-option behavior.
- **Integration role:** Compiler correctness and Vulkan render-target mapping stabilization.
- **Risks:** Documentation version typo indicates caution needed when deriving machine-readable release metadata.
- **Study notes:** Good release for studying safety limits in GLSL optimization passes.

## `sources/graphics/mesa/docs/relnotes/18.1.4.rst`
- **Purpose:** 18.1.4 bug-fix notes for sampler2DRect keyword reservation, Rocket League crash, compute-shader linker test.
- **Important symbols/config:** no new features.
- **Dependencies touched:** glx drawable validation, anv cmd_buffer dirty-state handling, i965 fs/vec4 cmod/sign handling.
- **Integration role:** Correctness-focused release on parsing/linking and Intel codegen.
- **Risks:** push-constant/descriptor dirtiness fixes imply prior state-desync bugs in anv.
- **Study notes:** Useful for ES2 keyword reservation behavior and GLSL lexer/parser compliance.

## `sources/graphics/mesa/docs/relnotes/18.1.5.rst`
- **Purpose:** 18.1.5 bug-fix notes for NIR crashes, access violations on large draws, RPM build failures.
- **Important symbols/config:** **Title anomaly**: heading still says “Mesa 18.1.4 Release Notes”.
- **Dependencies touched:** radv binning/rbplus/sample handling, disk cache timestamp behavior, anv descriptor binding asserts.
- **Integration role:** Mid-branch stability update with memory/resource handling fixes.
- **Risks:** Heading/version mismatch can break tooling that parses titles rather than filename/version field.
- **Study notes:** Track for disk cache fallback behavior when cache disabled.

## `sources/graphics/mesa/docs/relnotes/18.1.6.rst`
- **Purpose:** 18.1.6 bug-fix notes for long-standing game rendering issues, shader cache + debug interaction, TFP regression.
- **Important symbols/config:** stricter autotools validation around glvnd/mangling/shared glapi.
- **Dependencies touched:** i965/anv INTEL_DEBUG shader-cache gating, VC4 leaks/workarounds, wayland/egl resize initialization.
- **Integration role:** Stabilization plus packaging/build correctness hardening.
- **Risks:** Disabling shader cache under debug flags changes perf characteristics and may hide timing bugs.
- **Study notes:** Good reference for debug-mode feature gating strategy.

## `sources/graphics/mesa/docs/relnotes/18.1.7.rst`
- **Purpose:** 18.1.7 bug-fix notes for i965 viewport subpixel bits and kms unmap segfault.
- **Important symbols/config:** no features; small focused release.
- **Dependencies touched:** i965 viewport precision capability reporting, radv Android define, kms winsys map/unmap safety.
- **Integration role:** Correctness patch release with minimal surface area.
- **Risks:** Small releases can still affect capability queries consumed by CTS/application feature detection.
- **Study notes:** Useful for capability-reporting correctness (not just rendering correctness).

## `sources/graphics/mesa/docs/relnotes/18.1.8.rst`
- **Purpose:** 18.1.8 bug-fix notes for multisample/stencil regressions, DXVK hangs, shader-cache portability issues.
- **Important symbols/config:** mako minimum version docs updated.
- **Dependencies touched:** radv format property checks/CMASK/offchip limits, i965 miptree/map/blit path corrections, egl dRI2 FOURCC guards.
- **Integration role:** Broad late-branch stabilization for Vulkan and Intel texture/mipmap paths.
- **Risks:** Many Intel miptree/blit adjustments imply prior hidden assumptions around pitch/tiling and could have perf side effects.
- **Study notes:** Good source for modifier/format sanity-check patterns in EGL/DRI2.

## `sources/graphics/mesa/docs/relnotes/18.1.9.rst`
- **Purpose:** 18.1.9 bug-fix notes for preprocessor define matching, utility varargs safety, DXVK tessellation hangs.
- **Important symbols/config:** **Title anomaly**: heading says “Mesa 18.1.8 Release Notes”.
- **Dependencies touched:** util `va_list` correctness, radv UUID/SGPR setup, anv pipeline/scissor/query writes, r600/radeonsi HTILE fixes.
- **Integration role:** Final 18.1 line cleanup emphasizing robustness and parser/runtime correctness.
- **Risks:** Multiple low-level `va_copy`/UUID issues can affect diagnostics, cache identity, and reproducibility.
- **Study notes:** Strong endpoint file for identifying release-note metadata drift and final branch stabilization patterns.

---

### Cross-file study takeaways
- Release-note files are both **historical metadata** and **integration signals**; they expose where branch risk concentrated (Wayland/DRI3 sync, RADV GFX9, i965 aux/CCS, GLSL/NIR optimizer safety).
- Multiple files contain **metadata anomalies** (dates, headings, checksum filenames, encoding artifacts). Any automated mining should validate against filename/version fields and possibly tarball manifests.
- Frequent `cherry-ignore` entries indicate the notes are partially tied to stable-branch backport workflows; treat them as workflow context, not always direct runtime behavior changes.
