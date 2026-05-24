### `sources/graphics/mesa/docs/relnotes/10.0.1.rst`
- Purpose/integration: first 10.0 stable bugfix note; records post-10.0 regressions and backports across EGL/Wayland, i965, nouveau, swrast, r300 tests.
- Key symbols/config: `git log mesa-10.0..mesa-10.0.1`, OpenGL 3.3 caveat (context-creation requirement, no compat contexts), MD5 tarball checksums.
- Risks/study notes: bug list is explicitly incomplete; many fixes are driver-specific (nv50 fence/state, Wayland swap path), so cross-driver behavior parity is limited.

### `sources/graphics/mesa/docs/relnotes/10.0.2.rst`
- Purpose/integration: incremental stable maintenance for 10.0.1 regressions (HiZ hangs, GLSL crashes, clear behavior, leaks).
- Key symbols/config: `git log mesa-10.0.1..mesa-10.0.2`, MD5 checksums, repeated GL 3.3 context caveat.
- Risks/study notes: heavy emphasis on leak/error-path cleanup implies prior lifecycle fragility; fixes touch GL core + state tracker + multiple drivers, so regression surface is broad.

### `sources/graphics/mesa/docs/relnotes/10.0.3.rst`
- Purpose/integration: stabilizes build/toolchain and correctness (SSE4.1 gating, AC_PATH_TOOL, MSVC 2013 support, API query fixes).
- Key symbols/config: `git log mesa-10.0.2..mesa-10.0.3`, MD5 checksums, notable API paths (`glReadBuffer(GL_NONE)`, `GL_RGBA_SIGNED_COMPONENTS_EXT`).
- Risks/study notes: simultaneous compiler portability and shader/driver changes indicate possible branch churn; check for platform-conditional behavior differences.

### `sources/graphics/mesa/docs/relnotes/10.0.4.rst`
- Purpose/integration: bugfix release focused on shader-link/assertion issues, texture-buffer crashes, and context/init correctness.
- Key symbols/config: `git log mesa-10.0.3..mesa-10.0.4`, MD5 checksums, broad fixes in `glsl`, `st/mesa`, i965, nouveau.
- Risks/study notes: includes threading/locking (`builtin_builder singleton`) and memory/resource cleanup fixes; prior race and lifetime bugs are a major theme.

### `sources/graphics/mesa/docs/relnotes/10.0.5.rst`
- Purpose/integration: concentrated stabilization for HyperZ-related hangs/artifacts plus memory-safety fixes.
- Key symbols/config: `git log mesa-10.0.4..mesa-10.0.5`, MD5 checksums, pivotal change `radeon: reverse DBG_NO_HYPERZ logic`.
- Risks/study notes: many game-specific HyperZ failures suggest risky optimization toggles; performance vs stability tradeoffs likely branch-critical.

### `sources/graphics/mesa/docs/relnotes/10.0.rst`
- Purpose/integration: 10.0 development release baseline; introduces new GL extensions and explicitly warns stability users to wait for 10.0.1.
- Key symbols/config: new feature list (e.g., `GL_KHR_debug`, `GLX_MESA_query_renderer`), removal list (X.Org state tracker, some video-accel targets), MD5 checksums.
- Risks/study notes: large bug list + feature rollout across selective drivers indicates heterogeneous capability and high regression potential at branch start.

### `sources/graphics/mesa/docs/relnotes/10.1.1.rst`
- Purpose/integration: first 10.1 stable bugfix rollup, including UBO binding semantics, DRI3 gating, and sampler/view lifetime fixes.
- Key symbols/config: MD5 checksums; recurring 10.0.5-era fixes are backported into 10.1 line.
- Risks/study notes: substantial linker/GLSL binding work plus platform/config changes (libudev/DRI3) can affect ABI/runtime behavior.

### `sources/graphics/mesa/docs/relnotes/10.1.2.rst`
- Purpose/integration: API validation-heavy bugfix release (error generation, format rules, shader qualifier/link checks) plus sizable r600g/i965 maintenance.
- Key symbols/config: many `_mesa_*` and GLSL semantic fixes, MD5 checksums.
- Risks/study notes: high density of spec conformance fixes implies previous edge-case mismatches; verify behavior against CTS/piglit expectations.

### `sources/graphics/mesa/docs/relnotes/10.1.3.rst`
- Purpose/integration: expedited point release to fix a severe vmware swapbuffers performance regression.
- Key symbols/config: very small change set; key fix is `st/xa` regression from render-target caching.
- Risks/study notes: emergency cadence suggests high-impact regression slipped into prior stable; watch XA-related perf paths.

### `sources/graphics/mesa/docs/relnotes/10.1.4.rst`
- Purpose/integration: minor stable update for configure correctness, dispatch table safety, radeonsi filtering correctness, and NV50 IR fixes.
- Key symbols/config: MD5 checksums; `configure: error out if building GBM without dri`.
- Risks/study notes: mixed build/runtime fixes in a small release can hide distro-packaging breakage if configure assumptions differ.

### `sources/graphics/mesa/docs/relnotes/10.1.5.rst`
- Purpose/integration: stability patch for GLSL use-after-free and several correctness leaks/crashes (glapi, llvmpipe, i965 reset status).
- Key symbols/config: checksum format shifts to SHA256 in this file; includes `glsl` AST lifetime fix.
- Risks/study notes: memory-safety bug in compiler path is high severity; ensure shader compile/link stress coverage.

### `sources/graphics/mesa/docs/relnotes/10.1.6.rst`
- Purpose/integration: bugfix release with Android/megadriver build integration and GLX swap-event correctness.
- Key symbols/config: SHA256 checksums; `configure: error out when building opencl without LLVM`.
- Risks/study notes: Android build-system touches are extensive for a stable release; cross-platform CI variance risk is high.

### `sources/graphics/mesa/docs/relnotes/10.1.rst`
- Purpose/integration: 10.1 development baseline adding GL 3.3 support on more Gallium drivers and selected ARB features.
- Key symbols/config: feature list (e.g., `GL_ARB_draw_indirect`, `GL_ARB_viewport_array` on i965), removal of `GL_MESA_texture_array`.
- Risks/study notes: “Bug fixes: TBD” means this note is feature-centric and not a reliability ledger; pair with later point releases for practical stability view.

### `sources/graphics/mesa/docs/relnotes/10.2.1.rst`
- Purpose/integration: targeted hotfix release for a radeonsi build conflict in 10.2.
- Key symbols/config: minimal change set; `radeonsi: Fix build error introduced in 5ab9a9c`.
- Risks/study notes: indicates cherry-pick conflict risk in stable management; low runtime scope but high packaging importance.

### `sources/graphics/mesa/docs/relnotes/10.2.2.rst`
- Purpose/integration: broad bugfix rollup spanning GLX events, BDW/i965 issues, OpenCL logging, VP2/UVD, and Android megadriver integration.
- Key symbols/config: SHA256 checksums; large multi-driver contributor spread.
- Risks/study notes: heterogeneous fixes (build, runtime, compiler, video) imply wide retest matrix requirement.

### `sources/graphics/mesa/docs/relnotes/10.2.3.rst`
- Purpose/integration: incremental maintenance with notable freedreno and nouveau/nv50 stability fixes.
- Key symbols/config: SHA256 checksums; includes explicit flush/barrier handling for persistent buffers.
- Risks/study notes: several bug entries lack descriptions; rely on commit subjects for actual risk assessment.

### `sources/graphics/mesa/docs/relnotes/10.2.4.rst`
- Purpose/integration: strong Broadwell i965 focus (CMS/MCS bring-up), plus shader leak fixes and radeon/nouveau correctness.
- Key symbols/config: SHA256 checksums; many `i965/fs/vec4` and auxiliary-surface plumbing commits.
- Risks/study notes: enabling compressed multisample on new hardware generation is performance-critical but regression-prone.

### `sources/graphics/mesa/docs/relnotes/10.2.5.rst`
- Purpose/integration: roll-forward release carrying 10.2.4 work plus additional Hawaii/radeonsi fixes and profile-query constraints.
- Key symbols/config: SHA256 checksums; repeated commit families indicate branch catch-up/backporting.
- Risks/study notes: release notes include prior-version bookkeeping commits; history can look noisy, so map by bug/driver not by commit count.

### `sources/graphics/mesa/docs/relnotes/10.2.6.rst`
- Purpose/integration: API validation/spec-alignment update (TexStorage/CopyTex rules), plus radeon/r600 hang fixes.
- Key symbols/config: SHA256 checksums; numerous new helper predicates (`_mesa_is_enum_format_*`).
- Risks/study notes: aggressive validation tightening can break previously accepted invalid app behavior.

### `sources/graphics/mesa/docs/relnotes/10.2.7.rst`
- Purpose/integration: significant stable maintenance across Android build path, drawbuffers null-deref fix, nouveau state correctness, compute/OpenCL fixes.
- Key symbols/config: SHA256 checksums; switch from `md5sums` to `sha256sums` in build tooling is documented.
- Risks/study notes: very large patchset for stable point release; potential for integration regressions is elevated.

### `sources/graphics/mesa/docs/relnotes/10.2.8.rst`
- Purpose/integration: LLVM 3.5 compatibility and gallivm robustness release, with additional nouveau/r600 query-path fixes.
- Key symbols/config: SHA256 checksums; several gallivm backend portability patches.
- Risks/study notes: compiler-backend compatibility fixes can alter generated code behavior; verify old-CPU and new-LLVM combinations.

### `sources/graphics/mesa/docs/relnotes/10.2.9.rst`
- Purpose/integration: final planned 10.2 branch release; closes with idiv crash fixes and cleanup in radeonsi lifecycle/state.
- Key symbols/config: SHA256 checksums; explicit “final planned release for 10.2 branch”.
- Risks/study notes: end-of-branch status implies unresolved issues will move to newer branches only.

### `sources/graphics/mesa/docs/relnotes/10.2.rst`
- Purpose/integration: 10.2 development baseline introducing ARB_buffer_storage/multi_bind/SSO and build-system changes.
- Key symbols/config: configure option rename `--enable-llvm-shared-libs`; xatracker split to standalone loadable design.
- Risks/study notes: interface between `libxatracker.so` and gallium pipe drivers is explicitly unstable.

### `sources/graphics/mesa/docs/relnotes/10.3.1.rst`
- Purpose/integration: first 10.3 bugfix release with UBO layout correctness, compiler robustness, and multi-driver carryovers.
- Key symbols/config: SHA256 checksums; major GLSL struct padding/row_major fixes from linker/IR work.
- Risks/study notes: UBO layout fixes are correctness-critical and can silently change application outputs.

### `sources/graphics/mesa/docs/relnotes/10.3.2.rst`
- Purpose/integration: bugfix set spanning GLX/wgl quirks, r600/radeonsi stability, and BDW i965 state fixes.
- Key symbols/config: SHA256 checksums; includes `wglGetProcAddress`/`GL_INVALID_OPERATION` correction.
- Risks/study notes: mixed Windows/Linux surface makes platform-specific regressions likely if not tested per frontend.

### `sources/graphics/mesa/docs/relnotes/10.3.3.rst`
- Purpose/integration: major freedreno/ir3 functionality and robustness backports plus uniform-location and MSVC fixes.
- Key symbols/config: SHA256 checksums; very large freedreno commit volume.
- Risks/study notes: dense driver feature enablement in stable branch increases risk despite “bugfix” label.

### `sources/graphics/mesa/docs/relnotes/10.3.4.rst`
- Purpose/integration: focused fixes for WebGL/SNB issues, radeonsi DMA hang avoidance, and llvmpipe unload deadlock.
- Key symbols/config: SHA256 checksums; `radeonsi: Disable asynchronous DMA except for PIPE_BUFFER`.
- Risks/study notes: disabling optimizations for safety indicates unresolved deeper synchronization issues.

### `sources/graphics/mesa/docs/relnotes/10.3.5.rst`
- Purpose/integration: narrower release for NV min/max negation correctness and several GL core arithmetic/query fixes.
- Key symbols/config: SHA256 checksums; includes compressed pixelstore arithmetic correction.
- Risks/study notes: doc line says “Add sha256 sums for 10.3.5 release” inside same release notes (likely bookkeeping typo).

### `sources/graphics/mesa/docs/relnotes/10.3.6.rst`
- Purpose/integration: fixes geometry-shader linking/locations, glx/dri3 behavior, and primconvert correctness.
- Key symbols/config: SHA256 checksums; notable revert of a DRI3 swapinterval-zero present behavior before re-adding variants.
- Risks/study notes: presence of revert/reapply around DRI3 indicates fragile timing semantics.

### `sources/graphics/mesa/docs/relnotes/10.3.7.rst`
- Purpose/integration: late-branch stabilization on i965 dirty-state tracking and nouveau texture offset handling.
- Key symbols/config: SHA256 checksums; fixes include missing `BRW_NEW_*_PROG_DATA` dependencies.
- Risks/study notes: state invalidation bugs are intermittent by nature; hard to reproduce without targeted workloads.

### `sources/graphics/mesa/docs/relnotes/10.3.rst`
- Purpose/integration: 10.3 development baseline with major extension growth (ES3 compatibility, explicit uniform locations, texture/bptc features).
- Key symbols/config: extensive bug list and notable additions like `kms_swrast_dri.so`; SHA256 checksums.
- Risks/study notes: very long bug inventory shows high turbulence; use as roadmap for where branch fragility concentrated (i965 BDW, GLSL, r600, nouveau).

### `sources/graphics/mesa/docs/relnotes/10.4.1.rst`
- Purpose/integration: first 10.4 stable fix set; carries forward key linker/GLX DRI3 and i965 color/blit correctness fixes.
- Key symbols/config: SHA256 checksums; includes DRI3 swap timing rework series.
- Risks/study notes: multiple DRI3 timing patches signal unresolved synchronization corner cases.

### `sources/graphics/mesa/docs/relnotes/10.4.2.rst`
- Purpose/integration: stabilizes 10.4 with r600 shader-backend regression fixes and CPU feature detection hardening.
- Key symbols/config: SHA256 checksums; includes cacheline-size zero guard for VMs.
- Risks/study notes: repeated reverts/alternate fixes in r600 SB path imply branch sensitivity to compiler optimizations.

### `sources/graphics/mesa/docs/relnotes/10.4.3.rst`
- Purpose/integration: unusually large `st/nine` compatibility burst plus i965 Gen4 hang mitigations and build fixes.
- Key symbols/config: SHA256 checksums; Nine/D3D9 state tracker is dominant subsystem.
- Risks/study notes: size and scope of nine changes in stable release increase risk for Windows-on-Wine style workloads.

### `sources/graphics/mesa/docs/relnotes/10.4.4.rst`
- Purpose/integration: small safety/build release (display-list alignment, osmesa texture indexing, LLVM link targeting).
- Key symbols/config: SHA256 checksums; `st/osmesa` attachment indexing corrected.
- Risks/study notes: alignment and indexing bugs are architecture-sensitive; especially relevant on strict-alignment CPUs.

### `sources/graphics/mesa/docs/relnotes/10.4.5.rst`
- Purpose/integration: targeted quality fixes for ARB_fragment_program path, i965 integer border color, and radeon streamout/state.
- Key symbols/config: SHA256 checksums; explicit revert of Mesa IR optimizer use for ARB_fp.
- Risks/study notes: optimizer revert indicates correctness regressions outweighed performance gains.

### `sources/graphics/mesa/docs/relnotes/10.4.6.rst`
- Purpose/integration: bugfixes around GLSL saturate transforms, ProgramBinary spec behavior, and multiple render/state tracker issues.
- Key symbols/config: SHA256 checksums; includes ProgramBinary error-path conformance trio.
- Risks/study notes: mix of revert/cherry-pick in same area suggests unstable patch sequencing.

### `sources/graphics/mesa/docs/relnotes/10.4.7.rst`
- Purpose/integration: final 10.4 bugfix wave emphasizing sampler/view correctness, r300 texture formats, and build portability.
- Key symbols/config: SHA256 checksums; `format_info.c` rename and loader stat-header fix for non-sysfs builds.
- Risks/study notes: format and sampler fixes can visibly alter rendering; verify sRGB/RGTC paths.

### `sources/graphics/mesa/docs/relnotes/10.4.rst`
- Purpose/integration: 10.4 development release with clip-control and context flush control expansion; broad bug inventory.
- Key symbols/config: SHA256 checksums; explicit note that `GALLIUM_MSAA` env var is removed.
- Risks/study notes: branch has many cross-component fixes (GLSL, drivers, build, video); risk profile is wide and non-uniform.

### `sources/graphics/mesa/docs/relnotes/10.5.0.rst`
- Purpose/integration: 10.5 development baseline; includes freedreno extension growth and updated source tar naming (`mesa-10.5.0.tar.*`).
- Key symbols/config: SHA256 checksums; policy change “Removed support for GCC < 4.2.0”.
- Risks/study notes: very long bug list includes many build-toolchain and compiler-integration issues; branch entry point is high churn.

### `sources/graphics/mesa/docs/relnotes/10.5.1.rst`
- Purpose/integration: first 10.5 stable patch set, with strong i965 shader-time and blit correctness fixes plus GLSL/target checks.
- Key symbols/config: SHA256 checksums; includes reverted SHA1 additions and several path corrections.
- Risks/study notes: many regressions marked “bisected” indicate recent changes had high blast radius.

### `sources/graphics/mesa/docs/relnotes/10.5.2.rst`
- Purpose/integration: release engineering/build fix update (tarball contents, Python/Mako wiring) plus linker/conformance corrections.
- Key symbols/config: SHA256 checksums; `loader: include <sys/stat.h>` repeated portability fix.
- Risks/study notes: packaging/tarball integrity issues can break downstream reproducibility even when runtime is unaffected.

### `sources/graphics/mesa/docs/relnotes/10.5.3.rst`
- Purpose/integration: targeted bugfixes for TGSI copy-prop constraints, WebGL conformance, and freedreno/nv50 correctness.
- Key symbols/config: SHA256 checksums; configure now errors when python/mako is required but missing.
- Risks/study notes: enabling stricter build requirements can fail previously permissive distro builds.

### `sources/graphics/mesa/docs/relnotes/10.5.4.rst`
- Purpose/integration: fixes around constant/uniform bounds, cube map array subimage path, and Android build plumbing.
- Key symbols/config: SHA256 checksums; adds drirc quirk for Second Life mid-shader extension directives.
- Risks/study notes: app-specific drirc workaround documents intentional spec-behavior relaxation for compatibility.

### `sources/graphics/mesa/docs/relnotes/10.5.5.rst`
- Purpose/integration: comparatively small release for i965 blit alignment restrictions, primitive ID correctness, and denorm handling.
- Key symbols/config: SHA256 checksums; notable `draw: fix prim ids when there's no gs`.
- Risks/study notes: small change count but touches fundamental raster/blit assumptions.

### `sources/graphics/mesa/docs/relnotes/10.5.6.rst`
- Purpose/integration: fixes EGL/Wayland cleanup, clover threading/deadlock issues, and multiple GL API error-condition completions.
- Key symbols/config: SHA256 checksums; includes `EGL_KHR_get_all_proc_addresses` fix.
- Risks/study notes: concurrency fixes in clover/event queue are typically high-risk and hard to test exhaustively.

### `sources/graphics/mesa/docs/relnotes/10.5.7.rst`
- Purpose/integration: state-correctness release with many nv30/nv50 lifetime/leak fixes and i965 ordering fix for multisample state.
- Key symbols/config: SHA256 checksums; large nouveau cleanup set.
- Risks/study notes: leak/stale-pointer cleanup implies previous long-session instability potential.

### `sources/graphics/mesa/docs/relnotes/10.5.8.rst`
- Purpose/integration: build-system cleanup (`subdir-objects` transition), i965 EOT compaction guard, and nvc0 texbar spill correctness.
- Key symbols/config: SHA256 checksums; `mesa: build xmlconfig to a separate static library`.
- Risks/study notes: build refactors can trigger linkage/ODR problems across toolchains.

### `sources/graphics/mesa/docs/relnotes/10.5.9.rst`
- Purpose/integration: late 10.5 stabilization for SKL push-constant workaround, sampler indexing policy, and BO/VA conflict handling.
- Key symbols/config: SHA256 checksums; configure now rejects backend-less `libEGL` and non-shared-glapi combinations.
- Risks/study notes: stronger configure constraints may surface distro config debt; shader sampler indexing rules changed for ES<3.

### `sources/graphics/mesa/docs/relnotes/10.6.0.rst`
- Purpose/integration: 10.6 development baseline with major API/extension growth (DSA, program interface query, sync extensions, fp64 on select drivers).
- Key symbols/config: huge bug list + large “Removed” section (classic Windows swrast, egl_gallium, gbm_gallium, OpenVG, galahad/identity drivers).
- Risks/study notes: simultaneous feature expansion and component removals make migration risk substantial for legacy build/runtime setups.

### `sources/graphics/mesa/docs/relnotes/10.6.1.rst`
- Purpose/integration: first 10.6 bugfix release, mostly rolling forward known 10.5.9/10.6.0 fixes plus luminance conversion safety.
- Key symbols/config: SHA256 checksums; includes globalizing `need_rgb_to_luminance_conversion()`.
- Risks/study notes: small bug list but nontrivial patch count; evaluate by commits, not bug section size.

### `sources/graphics/mesa/docs/relnotes/10.6.2.rst`
- Purpose/integration: broad compatibility update (sampler indexing policy, r600/radeonsi hangs, SNB fog, context/blit correctness).
- Key symbols/config: SHA256 checksums; includes selective reverts around GLSL/NIR linkage handling.
- Risks/study notes: revert pairs indicate active disagreement on architecture direction (NIR transition timing).

### `sources/graphics/mesa/docs/relnotes/10.6.3.rst`
- Purpose/integration: focused fixes for OSMesa symbol typo, VPDAU mixer/video cleanup, and nvc0 txq handling.
- Key symbols/config: SHA256 checksums; important build metadata fix for `git_sha1.h.tmp` generation.
- Risks/study notes: small release with typo-level fixes still matters for API discoverability (`OSMesaGetProcAddress` path).

### `sources/graphics/mesa/docs/relnotes/10.6.4.rst`
- Purpose/integration: readpixels/meta transfer correctness wave plus radeon descriptor update rework and egl/wayland dependency checks.
- Key symbols/config: SHA256 checksums; adds helper `_mesa_need_luminance_to_rgb_conversion()`.
- Risks/study notes: transfer/conversion path changes can silently alter pixel readback semantics.

### `sources/graphics/mesa/docs/relnotes/10.6.5.rst`
- Purpose/integration: bugfixes for compiler void-operator segfault, nv multi-layer blits, endian/format swap handling, and PCI-id/raster config maintenance.
- Key symbols/config: SHA256 checksums; one raster-config commit is reverted in same release.
- Risks/study notes: same-release revert suggests incomplete validation of hardware-specific setup.

### `sources/graphics/mesa/docs/relnotes/10.6.6.rst`
- Purpose/integration: large corrective release for polygon mode/divisor regressions, readpixels stride checks, resource list/link ordering, and r600 SB asserts.
- Key symbols/config: SHA256 checksums; temporary support toggles (`ARB_texture_stencil8`) plus immediate revert in next release.
- Risks/study notes: many fixes cluster around state tracking and pipeline setup; high potential for scenario-dependent regressions.

### `sources/graphics/mesa/docs/relnotes/10.6.7.rst`
- Purpose/integration: micro release to correct stencil-texture extension gating and attribute alias limit handling.
- Key symbols/config: SHA256 checksums; reverts prior temporary i965 stencil8 blit advertisement.
- Risks/study notes: quick revert cycle indicates conservative rollback strategy when speculative compatibility patches misbehave.

### `sources/graphics/mesa/docs/relnotes/10.6.8.rst`
- Purpose/integration: fixes NIR/vec4 typing and saturation behavior, buffer-size overflow protections, and nv30 scanout/MSAA handling.
- Key symbols/config: SHA256 checksums; includes big-endian texture compression correction.
- Risks/study notes: mixed architecture fixes (x86 LLVM, big-endian, old NV30) imply non-mainstream targets were actively fragile.

### `sources/graphics/mesa/docs/relnotes/10.6.9.rst`
- Purpose/integration: late 10.6 stabilization for i915/i965, mangling build support, front-buffer regression repair, and immutable compressed mipmap generation.
- Key symbols/config: SHA256 checksums; notable typo in title date (“Octover 03, 2015”).
- Risks/study notes: branch still receiving both build-system and runtime correctness fixes near end, indicating long tail of integration debt.
