# Research: sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv410-gles2-extensions.txt

Source group: `group-021099-eb7b8ac3e891`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv410-fails.txt`

- **Purpose:** Baseline failure allowlist for CI on the `r300` Gallium driver targeting RV410; marks tests expected to fail so regressions are tracked against a known-bad set.
- **Important symbols/config:** CSV-like entries `test-name,Fail` and `test-name,Timeout`; grouped by suite (`dEQP-GLES2`, `KHR-GLES2`, Piglit `spec@...`, `shaders@...`, `glx@...`), with inline rationale comments and issue links (for example Mesa issue `8618`).
- **Dependencies:** dEQP GLES2/EGL, KHR CTS, Piglit, GLX/EGL test runners; semantics depend on the CI harness parsing these exact names/status values.
- **Integration role:** Acts as the expectation source for RV410 CI jobs; broad failure domains include NPOT/cubemap and 3D texture filtering, depth/float internalformats, shader precision/control-flow, uniform API, GLX/EGL context/multithread behavior.
- **Risks:** Very large static list can mask new regressions if stale; broad thematic failures suggest systemic backend/compiler limits, so single fixes may invalidate many expectations at once.
- **Study notes:** Prioritize clusters with comments (CI-only non-reproducibles, depth texture sampling white-vs-red, integer-divide precision lowered via reciprocal, loop-iteration HW caps) because they encode root-cause hints.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv410-flakes.txt`

- **Purpose:** Tracks non-deterministic RV410 failures separately from hard fails.
- **Important symbols/config:** Plain test IDs (no status suffix), plus one parameterized case `shaders@glsl-max-varyings >max_varying_components`; references Mesa issue `12047` for FS uninitialized reads.
- **Dependencies:** Same Piglit/GLX ecosystems as fail list; runner must treat these as flaky expectations.
- **Integration role:** Prevents intermittent CI noise from blocking while keeping flaky tests visible.
- **Risks:** Flake lists tend to grow and hide real regressions if not regularly revalidated; some entries overlap with fail domains (GLX visuals, tex3d-maxsize).
- **Study notes:** Validate whether issue `12047` resolution allows demotion from flake to pass/fail; watch duplicated `glsl-max-varyings` signals.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv410-gles2-extensions.txt`

- **Purpose:** Declares expected GLES2 extension string set for RV410 CI.
- **Important symbols/config:** One extension per line; includes `GL_OES_texture_3D`, `GL_EXT_texture_storage`, `GL_KHR_debug`, ASTC-related KHR extensions, but **does not include** `GL_OES_standard_derivatives`.
- **Dependencies:** Driver extension advertisement path and CTS/piglit capability gating based on exposed extension strings.
- **Integration role:** Guards extension regressions (unexpected add/remove) and test selection behavior.
- **Risks:** Mis-advertised extensions can cause either false failures (tests run for unsupported features) or hidden conformance gaps (features exposed but broken).
- **Study notes:** Compare against RV530 extension file; missing derivatives extension on RV410 is a key compatibility distinction.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv410-skips.txt`

- **Purpose:** Explicit skip patterns for RV410 CI where tests are too slow or missing.
- **Important symbols/config:** Wildcard skips for `KHR-GLES2.texture_3d...*linear_mipmap_linear` and `shaders@glsl-predication-on-large-array`; documented missing test in `deqp-runner` issue `44`.
- **Dependencies:** Test harness glob-matching behavior and suite naming stability.
- **Integration role:** Hard filter before pass/fail accounting to keep CI runtime bounded.
- **Risks:** Over-broad globs can suppress meaningful signal; if upstream test names change, skips may silently stop applying.
- **Study notes:** Recheck timeout classes periodically; some skipped areas overlap with known fail clusters and may now be diagnosable.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv530-fails.txt`

- **Purpose:** RV530-specific CI failure baseline for the same driver family.
- **Important symbols/config:** `test,Fail` entries with focused comments on FBO completeness mismatch, NPOT cube sampling/stride behavior, GLSL precision/idiv issues, HW loop limit (SM3 256 iters), missing `gl_ClipVertex` support, and known issue links (`8618`, `10557`).
- **Dependencies:** dEQP/KHR/Piglit/GLX/EGL suites; parser expectations identical to RV410 format.
- **Integration role:** Encodes RV530 behavior envelope; similar failure families as RV410 but with different breadth and some distinct shader/feature outcomes.
- **Risks:** High concentration in texture/filtering and framebuffer tests indicates cross-cutting backend constraints; fixing core sampler or precision paths can invalidate large portions of this list abruptly.
- **Study notes:** Compare against RV410 to isolate chip-specific vs shared r300 pipeline issues; this file is smaller/more curated in some domains but still heavily clustered around 3D texture filtering and legacy GL behavior.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv530-flakes.txt`

- **Purpose:** Minimal flaky-test list for RV530.
- **Important symbols/config:** Three GLX entries: `glx-buffer-age`, `glx-multithread-clearbuffer`, `glx-visuals-stencil`.
- **Dependencies:** GLX test stability in CI environment (windowing/thread scheduling sensitive).
- **Integration role:** Keeps intermittent GLX failures from destabilizing CI verdicts.
- **Risks:** Small flake list can still hide real threading/context regressions in GLX paths.
- **Study notes:** Because list is short, it is a good candidate for periodic strict reruns to retire flakes.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv530-gles2-extensions.txt`

- **Purpose:** RV530 GLES2 extension expectation list.
- **Important symbols/config:** Largely matches RV410 but **includes** `GL_OES_standard_derivatives`; otherwise similar OES/EXT/KHR/NV surface.
- **Dependencies:** Extension exposure logic in driver and test harness capability detection.
- **Integration role:** Acts as a contract for advertised GLES2 feature set on RV530.
- **Risks:** Any divergence from actual implementation quality can trigger large CTS fallout (especially derivative/shader paths).
- **Study notes:** The `GL_OES_standard_derivatives` delta vs RV410 is a key architectural/testing difference and may explain test-set differences.

## `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv530-skips.txt`

- **Purpose:** RV530 skip list for known timeout/missing-test cases.
- **Important symbols/config:** Same skip globs and same `deqp-runner` missing-test reference (`arb_internalformat_query2` samples count check) as RV410.
- **Dependencies:** CI runner glob semantics and upstream test naming continuity.
- **Integration role:** Normalizes runtime and avoids known invalid/absent test cases.
- **Risks:** Shared skip policy across chips may hide RV530-specific improvements if not periodically challenged.
- **Study notes:** Since RV530 and RV410 skips are identical, review whether per-chip skip granularity would recover useful signal.

