# Research: sources/graphics/mesa/src/gallium/drivers/virgl/ci/deqp-android-virgl.toml

Source group: `group-021161-cfb3fea0be49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/deqp-android-virgl.toml`
- **Purpose:** Defines Android dEQP EGL run configuration for virgl CI.
- **Important symbols/configuration:** Single `[[deqp]]`; runner binary `/data/deqp/deqp-egl-android`; caselist `/data/deqp/egl-main.txt`; fixed pbuffer setup (`256x256`, `rgba8888d24s8ms0`, hidden visibility).
- **Dependencies:** Android test image containing dEQP binaries/caselists at `/data/deqp/*`.
- **Integration role:** Used by CI jobs selecting `DEQP_SUITE=android-virgl` to run EGL conformance in Android virgl mode.
- **Risks:** Hardcoded paths and exact config name are brittle across image/layout changes.
- **Study notes:** Minimal profile; useful as baseline for Android-only regressions vs host/crosvm-based suites.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/deqp-virgl-gl.toml`
- **Purpose:** dEQP/CTS suite definition for virgl-on-GL pipeline executed through crosvm wrapper.
- **Important symbols/configuration:** Four `[[deqp]]` blocks (GLES2/3/31 + GL32 CTS); `deqp=/install/crosvm-runner.sh`; `timeout=360.0`; first block asserts `version_check="GL ES 3.2.*git"` and `renderer_check="virgl.*LLVMPIPE"`; `INSIDE_DEQP_RUNNER=true`.
- **Dependencies:** Crosvm runner script, mounted CTS trees (`/deqp-gles`, `/deqp-gl`), virglrenderer backend with llvmpipe guest side.
- **Integration role:** Primary suite for `DEQP_SUITE=virgl-gl`; validates virgl stack under GL host API mode.
- **Risks:** Long startup/parallelism sensitivity (comment notes 8 crosvm instances); regex checks can fail on benign renderer/version string changes.
- **Study notes:** Effectively same structure as `deqp-virgl-gles.toml`; differences may be selected by CI env (not in file body).

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/deqp-virgl-gles.toml`
- **Purpose:** dEQP/CTS suite for virgl with GLES host API mode.
- **Important symbols/configuration:** Same four `[[deqp]]` blocks and arguments as virgl-gl file; same 360s timeout; same env guard and initial version/renderer checks.
- **Dependencies:** Same crosvm/deqp filesystem layout as virgl-gl profile.
- **Integration role:** Selected by `DEQP_SUITE=virgl-gles` with CI-side `VIRGL_HOST_API=GLES` and adjusted crosvm GPU args.
- **Risks:** Near-duplicate with virgl-gl increases drift risk if only one file is updated.
- **Study notes:** Behavior split is mostly externalized to CI variables rather than this TOML.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/deqp-virpipe-gl.toml`
- **Purpose:** Test definition for `virpipe` software path (no crosvm wrapper) including dEQP and piglit quick profile.
- **Important symbols/configuration:** Direct dEQP executables; GLES2/3/31 plus GL43+KHR single caselists; `tests_per_group=1` for GL4.3 due to virglrenderer instability; piglit block with `process_isolation=true`; version/renderer checks on first block.
- **Dependencies:** Local dEQP and piglit installs (`/deqp-*`, `/piglit`), X11/EGL runtime from CI job template.
- **Integration role:** Suite behind `DEQP_SUITE=virpipe-gl` and combined piglit execution.
- **Risks:** Known instability encoded as scheduling workaround (`tests_per_group=1`), so runtime can be long; first-block-only checks may miss later-context mismatches.
- **Study notes:** Distinct from virgl suites because it validates Gallium virpipe path directly.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared CI templates/rules for virgl-related jobs.
- **Important symbols/configuration:** `.virgl-rules` change filter (`src/gallium/drivers/virgl/**/*`, `src/gallium/winsys/virgl/**/*`); manual/performance rule variants; `.virpipe-test` and `.virgl-test` env presets; `.virgl-iris-test` LAVA/crosvm piglit-traces setup.
- **Dependencies:** Global templates referenced via `!reference` (`.test-gl`, `.test-crosvm`, `.lava-*`, etc.), scripts under `install/common` and `install/*`.
- **Integration role:** Provides reusable job behavior consumed by `gitlab-ci.yml`.
- **Risks:** Many inherited rules make trigger behavior non-local; misordered rule references can silently change job scheduling.
- **Study notes:** Key runtime knobs: `GALLIUM_DRIVER`, `CROSVM_GALLIUM_DRIVER`, `CROSVM_GPU_ARGS`, `GALLIVM_PERF`, flake channel tagging.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/gitlab-ci.yml`
- **Purpose:** Declares concrete virgl CI jobs using included templates.
- **Important symbols/configuration:** `virpipe-on-gl`, `virgl-on-gl`, `virgl-on-gles`, `virgl-traces`, manual/perf iris trace variants, `.android-virgl-llvmpipe`; `parallel: 3` for `virgl-on-gl`; `DEQP_FRACTION: 4` for virpipe.
- **Dependencies:** `gitlab-ci-inc.yml` include and higher-level CI templates (`.deqp-test`, `.test-piglit`, `.piglit-traces-test`, `.test-android`).
- **Integration role:** Entry point tying suites (`DEQP_SUITE`) to actual runners/tags and runtime overrides.
- **Risks:** Parallel crosvm load can amplify flakiness/timeouts; custom `script` in `virgl-traces` bypasses some shared wrapper behavior.
- **Study notes:** `virgl-on-gles` inherits `virgl-on-gl` and overrides host API/CROSVM args only.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/traces-virgl-iris.yml`
- **Purpose:** Trace replay manifest for virgl with iris guest in crosvm/lava flows.
- **Important symbols/configuration:** `traces-db.download-url`; per-trace `gl-virgl` expected checksum or labels (`skip`, `slow`, `crash`, `flakes`, `no-perf`) with rationale text in some entries.
- **Dependencies:** Public trace store on `s3.freedesktop.org`, piglit-traces tooling consuming YAML schema.
- **Integration role:** Input for `PIGLIT_TRACES_FILE=traces-virgl-iris.yml` jobs.
- **Risks:** Checksum churn causes frequent maintenance; labeled crashes can mask regressions if not periodically revalidated.
- **Study notes:** Contains explicit assertions around known VAO assertion crashes in some paraview/ror traces.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/traces-virgl.yml`
- **Purpose:** Main virgl trace replay expectation set (non-iris variant).
- **Important symbols/configuration:** Same schema as iris file; many checksum values differ; some label differences (`counterstrike` vs `counterstrike-source` flake/skip handling).
- **Dependencies:** Same public trace DB and replay harness.
- **Integration role:** Used by `virgl-traces` via `PIGLIT_TRACES_FILE=traces-virgl.yml`.
- **Risks:** Divergence from iris manifest may hide environment-specific regressions or accidental inconsistencies.
- **Study notes:** Compare with iris file when triaging replay-only failures; differing checksums are expected across stacks.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virgl-gl-fails.txt`
- **Purpose:** Expected-failure baseline for virgl GL suite.
- **Important symbols/configuration:** CSV-like `test,status`; includes Fail/Crash entries; comments annotate provenance (e.g., “New failures with ES CTS 3.2.12.0”, MR marker `!41329`).
- **Dependencies:** deqp-runner/piglit expectation ingestion that suppresses known failures.
- **Integration role:** Stabilizes CI signal by classifying persistent failures.
- **Risks:** Very large static list can accumulate stale entries; duplication with GLES fail file suggests copy-forward maintenance burden.
- **Study notes:** Dominant clusters: `copy_image` matrix, transform feedback crashes, clipping wide point/line, multisample/sample-mask issues.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virgl-gl-flakes.txt`
- **Purpose:** Flaky-test quarantine list for virgl GL runs.
- **Important symbols/configuration:** Plain test IDs; includes issue reference for transform feedback instability.
- **Dependencies:** Test harness behavior that retries/marks flakes separately from hard fails.
- **Integration role:** Keeps intermittent tests from destabilizing merge gating.
- **Risks:** Overuse can hide real regressions; needs periodic “de-flake” audits.
- **Study notes:** Heavily overlaps clipping-point failures and GL30 constructor corner cases.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virgl-gl-skips.txt`
- **Purpose:** Regex-based skip filter for virgl GL CI.
- **Important symbols/configuration:** Warning header: non-comment lines are regex deletions; contains slow-test skips and `KHR-GL.*.texture_swizzle.smoke`.
- **Dependencies:** Runner skip-list parser using regex semantics.
- **Integration role:** Removes timeout-prone/crashy cases before execution.
- **Risks:** Regex patterns can overmatch; duplicated line (`nested_structs_arrays_instance_arrays.22`) indicates drift.
- **Study notes:** This file is preventative (pre-run removal) versus fail/flakes post-run expectation handling.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virgl-gles-fails.txt`
- **Purpose:** Expected-failure baseline for virgl GLES-hosted suite.
- **Important symbols/configuration:** Same format and major clusters as virgl-gl fails; includes extra GL32 packed depth/stencil failures (`!40444` section).
- **Dependencies:** Same expectation ingestion path as other fail lists.
- **Integration role:** Suite-specific known-fail tracking for `DEQP_SUITE=virgl-gles`.
- **Risks:** Massive overlap with virgl-gl list invites inconsistent edits; long-term noise floor may reduce sensitivity.
- **Study notes:** Transform feedback random crashes and `copy_image` combinatorial failures dominate triage volume.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virgl-gles-flakes.txt`
- **Purpose:** Flake suppressions for virgl GLES suite.
- **Important symbols/configuration:** Similar set to virgl-gl flakes minus some draw_buffers_indexed entries.
- **Dependencies:** Harness flake handling path.
- **Integration role:** Isolates intermittent failures specific to GLES host mode.
- **Risks:** Similarity to GL list suggests possible candidate for shared source generation to avoid divergence.
- **Study notes:** Includes the same issue-linked `KHR-GL31.transform_feedback.capture_special_interleaved_test`.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virgl-gles-skips.txt`
- **Purpose:** Regex skip list for virgl GLES suite.
- **Important symbols/configuration:** Skips `KHR-GL32.packed_pixels.varied_rectangle.depth.*`, two known-slow SSBO layout cases, and crashy compute basic empty.
- **Dependencies:** Same skip parser semantics as other `*-skips.txt`.
- **Integration role:** Pre-filters flaky/slow tests in GLES-hosted virgl pipeline.
- **Risks:** Regex broadness may drop more coverage than intended.
- **Study notes:** Shorter than GL skip list; likely tuned for GLES-specific timeout profile.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virpipe-gl-fails.txt`
- **Purpose:** Expected failures for virpipe GL path (dEQP + large piglit surface).
- **Important symbols/configuration:** Extensive Fail/Crash list spanning dEQP, KHR CTS, GLX, legacy GL specs, many extension conformance buckets; includes issue/MR comments and CTS uprev deltas.
- **Dependencies:** Piglit/deqp test naming stability; runner expectation parser.
- **Integration role:** Defines accepted failure envelope for `virpipe-on-gl`.
- **Risks:** Extremely broad baseline can normalize severe regressions; legacy-format test names with spaces/symbols raise parsing fragility.
- **Study notes:** Major hotspots: texture bordercolor format sweeps, shader image/load-store, transform feedback, multisample/depthstencil behavior, GLX stability.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virpipe-gl-flakes.txt`
- **Purpose:** Flaky tests catalog for virpipe GL runs.
- **Important symbols/configuration:** Mixed dEQP/KHR/piglit IDs; includes comments with runtime error signatures and CTS uprev notes.
- **Dependencies:** Flake-management behavior in CI harness.
- **Integration role:** Shields intermittently failing virpipe tests while preserving visibility.
- **Risks:** Contains semantically serious tests (queries, image load/store, timer/query paths); prolonged flake status can hide regressions.
- **Study notes:** Useful triage seeds include explicit comment on illegal command buffer in `ati_fragment_shader` cases.

## `sources/graphics/mesa/src/gallium/drivers/virgl/ci/virpipe-gl-skips.txt`
- **Purpose:** Skip regex list for virpipe GL.
- **Important symbols/configuration:** Slow/crashy entries with runtime annotations (155s/68s/41s); skips broad expensive CTS groups (`texture_swizzle.*`, `copy_image.functional`) and timeout regressions tied to LLVM upgrade; piglit uprev note.
- **Dependencies:** Regex skip ingestion in runner.
- **Integration role:** Enforces CI runtime budget and stability for virpipe suite.
- **Risks:** Broad skips reduce coverage in exactly the areas already weak (copy_image/swizzle); historical comments can become outdated.
- **Study notes:** Distinguish this from fail list when improving coverage: skipped tests are currently unexecuted, not just tolerated failures.

