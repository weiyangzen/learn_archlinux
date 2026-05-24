# Research: sources/graphics/mesa/src/amd/ci/radeonsi-raven-fluster-flakes.txt

Source group: `group-020692-ab5772898e22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/ci/.gitattributes`
- Purpose: Git attributes override for CI text artifacts.
- Important symbols/config: `vkd3d-*.txt eol=crlf` forces CRLF line endings for matching files.
- Dependencies: Git checkout/commit behavior.
- Integration role: Keeps vkd3d baseline/xfail files in expected Windows-friendly format.
- Risks/study notes: Mixed-EOL repos can cause noisy diffs if contributors edit with strict LF defaults.

### `sources/graphics/mesa/src/amd/ci/amd-raven-fails.txt`
- Purpose: Known-fail allowlist for `amd-raven` test jobs.
- Important symbols/config: Single failing case `SRGBReadWritePixels,Fail` with context comments from skqp.
- Dependencies: skqp result parser that consumes `test,status` lines.
- Integration role: Prevents one known skqp regression from failing CI.
- Risks/study notes: Very narrow file; if skqp behavior changes this can become stale quickly.

### `sources/graphics/mesa/src/amd/ci/angle-radv-stoney-fails.txt`
- Purpose: Expected-fail list for ANGLE-on-RADV stoney runs.
- Important symbols/config: Large groups for geometry-shader rendering mismatches, depth/depth-stencil texture spec failures, massive ASTC/copy_image failures, and explicit `Crash` cases; includes `multisample-` prefixed tests matching multisample suites.
- Dependencies: ANGLE+GLES dEQP/CTS outputs, CI faillist matcher.
- Integration role: Stabilizes CI by quarantining long-standing and newly introduced ANGLE regressions.
- Risks/study notes: Comments indicate order-dependent behavior and flakiness; some entries are “currently failing in fractional run” rather than deterministic defects.

### `sources/graphics/mesa/src/amd/ci/angle-radv-stoney-flakes.txt`
- Purpose: Flaky-test catalog for ANGLE/RADV stoney.
- Important symbols/config: Broad pattern entries (e.g., `dEQP-GLES3.functional.fbo.*blit.*`, `multisample-dEQP-GLES31.functional.blend_equation_advanced.*`) plus specific known flakes and context-lost signatures.
- Dependencies: Test harness support for pattern matching in flake lists.
- Integration role: Separates intermittents from hard failures to reduce false CI red.
- Risks/study notes: Broad patterns can mask new regressions in the same namespace.

### `sources/graphics/mesa/src/amd/ci/deqp-amd-raven-skqp.toml`
- Purpose: skqp job definition for `amd-raven`.
- Important symbols/config: `[[skqp]]`, `skqp="/skqp/skqp"`, `skqp_assets="/skqp/assets"`.
- Dependencies: skqp binary and asset bundle in CI container.
- Integration role: Minimal config binding suite name to executable paths.
- Risks/study notes: No guard rails (version/renderer checks), so correctness depends on outer job setup.

### `sources/graphics/mesa/src/amd/ci/deqp-radeonsi-mendocino.toml`
- Purpose: Main GL/GLES/CTS + piglit matrix for radeonsi on Mendocino.
- Important symbols/config: Multiple `[[deqp]]` blocks for GLES2/3/31, GLES KHR CTS, GL46 CTS; common hidden 256x256 pbuffer config `rgba8888d24s8ms0`; `renderer_check="mendocino"` on GL block; piglit `profile="gpu"` with GBM env.
- Dependencies: `/deqp-gles`, `/deqp-gl`, `/piglit` paths and GBM-capable runtime.
- Integration role: Comprehensive conformance coverage for this GPU family.
- Risks/study notes: Large suite surface area increases maintenance burden for fail/flake/skip files.

### `sources/graphics/mesa/src/amd/ci/deqp-radeonsi-raven-cdna.toml`
- Purpose: Piglit config variant emulating CDNA-like behavior on raven.
- Important symbols/config: `AMD_IMAGE_OPCODES="0"` in piglit env; `profile="gpu"`, GBM/no-window settings.
- Dependencies: piglit + radeonsi runtime honoring `AMD_IMAGE_OPCODES`.
- Integration role: Regression guard for lower-image-opcode paths without separate CDNA hardware.
- Risks/study notes: Emulation may diverge from real CDNA behavior; failures may be proxy signals.

### `sources/graphics/mesa/src/amd/ci/deqp-radeonsi-raven.toml`
- Purpose: Fast piglit coverage for radeonsi raven, including OpenCL.
- Important symbols/config: `quick_gl`, `quick_shader` (`fraction=3`), and `cl` profile with `RUSTICL_ENABLE="radeonsi"`; `PIGLIT_PLATFORM="mixed_glx_egl"` for GL profiles.
- Dependencies: piglit with Rusticl-enabled build.
- Integration role: Lightweight per-MR validation plus CL smoke coverage.
- Risks/study notes: Fractional shader run trades runtime for reduced bug-detection breadth.

### `sources/graphics/mesa/src/amd/ci/deqp-radeonsi-stoney.toml`
- Purpose: dEQP/CTS + piglit job config for radeonsi stoney.
- Important symbols/config: GLES main lists via `glcts` binary, `version_check="GL ES 3.2.*git"`, `renderer_check="stoney"`, piglit `timeout=180.0`.
- Dependencies: glcts module, piglit, matching renderer string.
- Integration role: Ensures stoney lane validates reported GLES version and device identity.
- Risks/study notes: Using glcts for GLES lists is intentional but non-obvious for newcomers.

### `sources/graphics/mesa/src/amd/ci/deqp-radeonsi-vangogh.toml`
- Purpose: Full radeonsi Vangogh conformance layout (GLES + GL + piglit).
- Important symbols/config: Same multi-block structure as Mendocino; `renderer_check="vangogh"` on GL CTS; GBM piglit env.
- Dependencies: deqp/cts binaries and piglit container content.
- Integration role: Standardized per-GPU suite definition reused by CI jobs/fractions.
- Risks/study notes: Duplicate structure across GPU TOMLs suggests template refactor opportunity.

### `sources/graphics/mesa/src/amd/ci/deqp-radv-fluster.toml`
- Purpose: RADV video decode compliance via Fluster.
- Important symbols/config: `[[fluster]]` with GStreamer Vulkan decoders for H.264/H.265; AV1/VP9 decoders commented pending gstreamer `>=1.28`.
- Dependencies: fluster script + GStreamer Vulkan decoder plugins.
- Integration role: Non-graphics-path validation for Vulkan video decode stack.
- Risks/study notes: Commented decoders are latent coverage gaps tied to container/toolchain versions.

### `sources/graphics/mesa/src/amd/ci/deqp-radv-nightly.toml`
- Purpose: Nightly full-ish Vulkan CTS lane.
- Important symbols/config: `caselists=[".../vk-main.txt"]`, `timeout=120`, `tests_per_group=5000`, `renderer_check="RADV"`.
- Dependencies: Vulkan CTS tree and stable RADV renderer string.
- Integration role: Higher-depth periodic validation beyond per-MR fractions.
- Risks/study notes: Large group size can amplify failure blast radius if a shard crashes.

### `sources/graphics/mesa/src/amd/ci/deqp-radv-stoney-angle-full.toml`
- Purpose: Full ANGLE-on-RADV stoney GLES coverage, including multisample suites.
- Important symbols/config: GLES2/3/31 + KHR lists; multisample blocks use `rgba8888d24s8ms4` and `prefix="multisample-"`; renderer/version checks on first block.
- Dependencies: ANGLE-enabled test runtime and dEQP GLES modules.
- Integration role: Manual/deeper follow-up lane to reproduce or validate ANGLE regressions.
- Risks/study notes: Explicit comment notes unsupported config (`565-no-depth-no-stencil`) ambiguity on X11.

### `sources/graphics/mesa/src/amd/ci/deqp-radv-stoney-angle.toml`
- Purpose: Fractional (faster) variant of stoney ANGLE suite.
- Important symbols/config: Adds `fraction=4`/`12` to main GLES blocks; same multisample prefixed blocks as full suite.
- Dependencies: Same as full suite plus test-splitting infrastructure.
- Integration role: Per-MR signal lane; full suite is manual/periodic counterpart.
- Risks/study notes: Fractions + order-sensitive failures can cause perceived instability across shards.

### `sources/graphics/mesa/src/amd/ci/deqp-radv.toml`
- Purpose: Baseline RADV Vulkan CTS definition.
- Important symbols/config: `skips=["./install/radv-slow-skips.txt"]`, `tests_per_group=5000`, `renderer_check="RADV"`.
- Dependencies: Vulkan CTS + skip file in install tree.
- Integration role: Core Vulkan conformance gate for RADV jobs.
- Risks/study notes: External skip file path means changes outside `src/amd/ci` can alter effective coverage.

### `sources/graphics/mesa/src/amd/ci/deqp-vaapi.toml`
- Purpose: Video API validation suite definition.
- Important symbols/config: `[[gtest]] bin="/va/bin/test_va_api"` and `[[fluster]]` with VAAPI VP9/H.264/H.265 decoders.
- Dependencies: VA test binary, fluster, GStreamer VAAPI plugins.
- Integration role: Couples functional VA-API tests with codec-stream compliance tests.
- Risks/study notes: Failures can stem from userspace codecs, driver, or firmware; triage requires cross-layer inspection.

### `sources/graphics/mesa/src/amd/ci/gitlab-ci-inc.yml`
- Purpose: Shared AMD CI rule templates, hardware variable blocks, and reusable job fragments.
- Important symbols/config: Rule anchors (`amd_common_file_list`, `radeonsi_file_list`, `radv_file_list`, `radeon_vcn_file_list`), staged rule families (`.radv-*`, `.radeonsi-*`), LAVA device templates, and CI-tron GPU-class templates with env toggles (`RADV_EXPERIMENTAL`, kernel cmdline workarounds, etc.).
- Dependencies: Top-level Mesa CI templates referenced via `!reference` and extend chains.
- Integration role: Central dispatch logic controlling when/where AMD jobs run and with what hardware/kernel knobs.
- Risks/study notes: Complex inheritance can hide effective behavior; typo-level mistakes in anchors/variables can silently drop coverage.

### `sources/graphics/mesa/src/amd/ci/gitlab-ci.yml`
- Purpose: Concrete AMD job definitions composing the shared templates.
- Important symbols/config: Job-level `extends`, `parallel`, `DEQP_SUITE`, `DEQP_FRACTION`, `GPU_VERSION`, restricted/manual lanes, long matrix across LAVA and CI-tron for vkcts/glcts/piglit/fluster/vkd3d/fossilize.
- Dependencies: `gitlab-ci-inc.yml` templates and all referenced suite/fail/flake/skip files.
- Integration role: Entry-point pipeline graph for AMD testing in Mesa CI.
- Risks/study notes: Many per-GPU overrides (timeouts, experimental flags) increase drift risk between lanes.

### `sources/graphics/mesa/src/amd/ci/radeonsi-mendocino-fails.txt`
- Purpose: Expected-fail list for Mendocino GL/GLES/piglit runs.
- Important symbols/config: Dominated by `KHR-GL46.sparse_texture2_*` and clamp/uncommitted-region families, plus selected GLX/EGL/piglit failures and a crash in `ext_external_objects`.
- Dependencies: Matching test names from KHR GL46 CTS and piglit.
- Integration role: Keeps known sparse-texture-heavy instability from failing routine CI.
- Risks/study notes: Very broad sparse-texture coverage failures suggest systemic feature gap rather than isolated bugs.

### `sources/graphics/mesa/src/amd/ci/radeonsi-mendocino-flakes.txt`
- Purpose: Mendocino intermittent failures list.
- Important symbols/config: Mix of individual KHR-GL46/Piglit flakes plus wildcard `KHR-Single-GL46.subgroups.*`; date-tagged comment for newly flaky image-load-store tests.
- Dependencies: Flake matcher supporting wildcard patterns.
- Integration role: Absorbs nondeterministic results while preserving signal on deterministic regressions.
- Risks/study notes: Entire subgroup wildcard can conceal real regressions in that namespace.

### `sources/graphics/mesa/src/amd/ci/radeonsi-mendocino-skips.txt`
- Purpose: Hard-skip list for tests that timeout or destabilize system.
- Important symbols/config: Specific geometry/tessellation timeout cases, full `meshShader.*` skip due to GPU resets, subgroup framebuffer timeout pattern.
- Dependencies: Skip-file ingestion by CTS/piglit harness.
- Integration role: Protects CI reliability by avoiding known hang/reset triggers.
- Risks/study notes: Skipped areas are true conformance blind spots until driver/kernel fixes land.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-cdna-fails.txt`
- Purpose: Known crashes for raven-cdna emulation lane.
- Important symbols/config: Three `arb_spirv_extensions` post-depth-coverage crash cases.
- Dependencies: Piglit SPIR-V extension tests.
- Integration role: Documents current crash surface for CDNA-emulation path.
- Risks/study notes: Concentrated in one feature family, good candidate for targeted debugging.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-cdna-skips.txt`
- Purpose: Extensive skip policy for raven-cdna emulation.
- Important symbols/config: Starts with TODO compute/copy-image/image-load-store groups, then very broad namespace skips (`shaders@`, `glx@`, `wgl@`, many `spec@...` families).
- Dependencies: Piglit test namespace matching.
- Integration role: Constrains lane to a small survivable subset while emulation remains incomplete.
- Risks/study notes: Coverage is heavily reduced; this lane is more “non-regression smoke” than conformance.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-fails.txt`
- Purpose: Expected-fail list for radeonsi raven piglit/GL/EGL/CL.
- Important symbols/config: GLX + legacy raster/adjacency issues, ASTC and dma-buf samples, EGL sync-control failures, Rusticl/OpenCL API/program failures, and external-objects crashes after piglit uprev.
- Dependencies: Piglit GL + Rusticl CL profiles used in raven suite.
- Integration role: Stabilizes mixed graphics+compute quick lanes.
- Risks/study notes: OpenCL failures are numerous and likely represent substantial Rusticl readiness gaps on raven.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-flakes.txt`
- Purpose: Raven flaky-test definitions.
- Important symbols/config: Specific piglit flakes, two xfails-that-sometimes-pass, kernel-uprev-related flaky cluster, and GLX/EGL intermittents.
- Dependencies: Piglit job collator and flake matching.
- Integration role: Prevents transient noise from blocking MRs while preserving deterministic fail tracking.
- Risks/study notes: Kernel-version-sensitive flakes imply infra drift can change failure profile without Mesa code changes.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-fluster-flakes.txt`
- Purpose: Intermittent VAAPI fluster cases for raven video lane.
- Important symbols/config: Small set of H.264/H.265 stream identifiers.
- Dependencies: Fluster naming conventions for decoder vectors.
- Integration role: Keeps known unstable streams from creating false negatives.
- Risks/study notes: Narrow list suggests most video issues are deterministic fails/crashes elsewhere.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-skips.txt`
- Purpose: Raven hard-skip list for problematic piglit tests.
- Important symbols/config: Legacy max-size tests, compute timeout (`local-id-explosion`), large-limit tests (UBO/SSBO/image), many external-object API/error-path tests.
- Dependencies: Piglit skip matching.
- Integration role: Removes pathological runtime/hang-prone cases from routine runs.
- Risks/study notes: Several skips target resource-limit semantics, reducing stress coverage on boundary conditions.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-slow-skips.txt`
- Purpose: Additional skips for non-full (time-budgeted) jobs.
- Important symbols/config: Three slow GLX/EGL cases; comment clarifies full jobs are unaffected.
- Dependencies: CI mode that distinguishes normal vs full suite behavior.
- Integration role: Keeps quick lanes within wall-time budgets.
- Risks/study notes: Fast-lane pass does not imply these tests are healthy.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-va-fails.txt`
- Purpose: Deterministic fail/crash catalog for raven VAAPI fluster lane.
- Important symbols/config: Very large H.264/H.265/VP9 stream-ID list, mostly `Crash` with some `Fail`.
- Dependencies: Fluster stream corpus and VAAPI decoders.
- Integration role: Allows video lane to run despite major codec-vector instability.
- Risks/study notes: Crash-heavy profile indicates robustness issues in decode paths; triage should prioritize crash-to-fail transitions first.

### `sources/graphics/mesa/src/amd/ci/radeonsi-raven-va-skips.txt`
- Purpose: Safety skip list for raven VAAPI tests that hang GPU.
- Important symbols/config: Four H.265 vectors explicitly marked as hang triggers.
- Dependencies: Fluster skip ingestion.
- Integration role: Prevents node instability and cascading CI failures.
- Risks/study notes: GPU-hang cases are high severity even when skipped; they represent system-level reliability risk.

### `sources/graphics/mesa/src/amd/ci/radeonsi-stoney-fails.txt`
- Purpose: Expected-fail inventory for radeonsi stoney.
- Important symbols/config: Core GLX/EGL/ASTC issues plus very large `texwrap formats bordercolor-swizzled` families across many texture formats/extensions; includes dated comments for infra transitions and piglit/glcts updates; includes external-objects failures/crashes.
- Dependencies: Piglit + GLCTS naming consistency.
- Integration role: Encodes stoney-specific known gaps while keeping CI actionable.
- Risks/study notes: The repeated bordercolor-swizzled failures look like a broad sampler/format handling class issue; good candidate for grouped root-cause analysis rather than per-test fixes.

