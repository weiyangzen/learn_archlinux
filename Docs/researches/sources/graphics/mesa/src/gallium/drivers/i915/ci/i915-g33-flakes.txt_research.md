# Research: sources/graphics/mesa/src/gallium/drivers/i915/ci/i915-g33-flakes.txt

Source group: `group-021047-fb45aa2cea15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/deqp-i915g.toml`
- **Purpose**: Defines CI test suites for the `i915g` Gallium driver using `deqp` (GLES2 + Khronos GLES2 CTS subset) and `piglit`.
- **Important symbols/config**:
  - Two `[[deqp]]` entries:
    - GLES2 runner binary: `/deqp-gles/modules/gles2/deqp-gles2`, caselist `gles2-main.txt`.
    - CTS runner binary: `/deqp-gles/external/openglcts/modules/glcts`, caselist `gles2-khr-main.txt`.
  - Shared `deqp_args`: fixed 256x256 pbuffer, `rgba8888d24s8ms0`, hidden visibility.
  - `version_check = "GL ES 2.0.*git"` and `renderer_check = "i915"` enforce expected runtime identity (first block).
  - `[[piglit]]`: `profile = "gpu"` (explicitly skips `glslparser`), `process_isolation = true`.
- **Dependencies**: deqp binaries/caselists mounted at fixed paths, piglit checkout at `/piglit`, CI harness that consumes this TOML schema.
- **Integration role**: Core test manifest used by i915 CI jobs to gate correctness and regressions.
- **Risks**:
  - First deqp block validates renderer/version; second does not, so mixed-runtime mistakes may be less detectable there.
  - pbuffer-only hidden runs can miss window-system/interactive path issues.
- **Study notes**: Compare with skip/fail/flakes files to understand expected instability and what is considered actionable.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/gitlab-ci-inc.yml`
- **Purpose**: Declares reusable GitLab CI template for manual G33 testing on a specific farm.
- **Important symbols/config**:
  - Hidden job template `.ondracka-g33-test`.
  - Extends `.ci-tron-x86_64-test-gl-manual` and `.i915g-manual-rules`.
  - Variables:
    - `FDO_CI_CONCURRENT: 2`
    - `GPU_VERSION: i915-g33`
    - `RUNNER_FARM_LOCATION: ondracka`
    - Kernel URL pinned to `boot2container v0.9.12.3`.
    - `CI_TRON_DUT_SETUP_TAGS: intelgpu:codename:G33`.
- **Dependencies**: Upstream templates/rules from included CI files, CI-TRON infra, DUT tagging conventions, kernel artifact availability.
- **Integration role**: Hardware-target binding layer for i915 G33 manual test execution.
- **Risks**:
  - Pinned external kernel URL may break if artifact removed/changed.
  - Farm/tag coupling can cause silent scheduling failures if infra labels drift.
- **Study notes**: Verify where `.i915g-manual-rules` is defined to understand trigger conditions.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/gitlab-ci.yml`
- **Purpose**: Wires i915 CI includes and instantiates concrete `i915-g33` job.
- **Important symbols/config**:
  - Includes:
    - `src/intel/ci/gitlab-ci-inc.yml`
    - `src/gallium/drivers/i915/ci/gitlab-ci-inc.yml`
  - Job `i915-g33` extends `.ondracka-g33-test` and `.test-piglit`.
  - Variables: `DEQP_SUITE: i915g`, `PIGLIT_PLATFORM: gbm`.
- **Dependencies**: Included YAMLs for base jobs and `.test-piglit` behavior.
- **Integration role**: Connects hardware template + test runner template into runnable pipeline job for this driver.
- **Risks**:
  - Multi-extends behavior depends on merge precedence; variable collisions can alter runtime unexpectedly.
- **Study notes**: Track final resolved job in GitLab CI lint/output to confirm inherited scripts and artifact handling.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/i915-g33-fails.txt`
- **Purpose**: Known-failure expectation list for `i915-g33` across dEQP/KHR CTS and piglit; prevents known issues from failing CI.
- **Important symbols/config**:
  - Format: `testname,Fail`, with inline comments and linked issue IDs.
  - Major failure clusters:
    - Rasterization/clipping/wide lines/points.
    - Shader compiler/runtime limitations (loop unrolling, derivatives unsupported, varying packing/indexing, frontfacing, built-in math correctness).
    - Uniform API/query/value handling (large contiguous block).
    - Texture border color/wrap behavior across many formats/extensions.
    - Depth/stencil and FBO clear/blit/format behavior.
    - Shadow/depth-texture sampling and sampler-related failures.
    - GLX/X-server-dependent and legacy OpenGL conformance gaps.
- **Dependencies**: Consumed by CI test harness (deqp-runner/piglit integration) as expected-fail metadata.
- **Integration role**: Encodes current quality baseline; critical for regression triage signal/noise.
- **Risks**:
  - Very large list can mask new regressions if test names overlap broad weak areas.
  - Comments indicate longstanding architectural limits; some failures may be effectively “won’t fix” without major backend work.
  - Duplicated/new CTS-version failures suggest churn risk when updating CTS baselines.
- **Study notes**:
  - Prioritize by repeated themes (loop handling, bordercolor, uniform introspection) for highest leverage.
  - Cross-reference linked issue numbers for root-cause history before attempting reductions.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/i915-g33-flakes.txt`
- **Purpose**: Lists intermittently failing tests (non-deterministic) for `i915-g33`.
- **Important symbols/config**:
  - Plain test IDs (no `,Fail` suffix), focused on:
    - One GLSL frontfacing variant.
    - Multiple `ext_framebuffer_object` clear-format cases (`INTENSITY*`, `LUMINANCE*`).
- **Dependencies**: CI harness interpretation of “flake” list semantics.
- **Integration role**: Stabilizes CI by separating intermittent failures from hard failures.
- **Risks**:
  - Flake lists can become stale and hide regressions that have become deterministic.
  - Small list hints localized instability, likely around FBO clear-format paths.
- **Study notes**: Run repeated local/CI reproductions on these exact cases to classify timing vs precision vs state-leak causes.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/i915-g33-skips.txt`
- **Purpose**: Explicitly excludes tests from execution for timeout/environment reasons.
- **Important symbols/config**:
  - Wildcard skips for `KHR-GLES2.texture_3d.filtering.*` due to deqp-runner timeout behavior.
  - Timeout skips: `arb_internalformat_query2` pattern and `gl-1.0-blend-func`.
  - `glx.*` skipped because no X server in CI environment.
- **Dependencies**: Pattern-matching behavior of test runner; CI environment (headless/no X).
- **Integration role**: Keeps pipeline duration and reliability acceptable while preserving partial coverage via piglit.
- **Risks**:
  - Coverage blind spots in 3D texture filtering and GLX pathways.
  - Pattern skips may unintentionally catch additional tests if naming evolves.
- **Study notes**: If infrastructure changes (faster runner, Xvfb, improved deqp-runner), revisit these skips first for coverage gains.

### `sources/graphics/mesa/src/gallium/drivers/i915/ci/traces-i915.yml`
- **Purpose**: Trace replay expectation manifest (`tracie`-style) for `i915-g33`.
- **Important symbols/config**:
  - Global trace DB URL: `https://s3.freedesktop.org/mesa-tracie-public/`.
  - Per-trace expectations include `checksum`, optional `label`, and human notes.
  - Labels used: `[broken]`, `[fail]`, `[skip]`, `[unsupported]`.
  - Mixed status examples:
    - Passing checksummed traces (`glxgears`, `plot3d`, `neverball`, `counterstrike`).
    - Broken/fail with descriptive artifacts or shader compile failures.
    - Unsupported set for advanced Humus/ROR traces.
- **Dependencies**: Remote trace store availability, replay tooling, checksum validation pipeline.
- **Integration role**: Visual/regression coverage complementary to synthetic conformance tests.
- **Risks**:
  - External S3 dependency and checksum drift can break CI independently of driver changes.
  - Labeled unsupported/broken traces reduce effective rendered-scene coverage.
- **Study notes**: Use trace notes to map user-visible defects (aliasing/artifacts/shader compile limits) to likely driver subsystems.

