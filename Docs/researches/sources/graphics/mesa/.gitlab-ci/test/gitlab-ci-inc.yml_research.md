# Research: sources/graphics/mesa/.gitlab-ci/test/gitlab-ci-inc.yml

Source group: `group-020567-408ac47ae19f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/.gitlab-ci/test/gitlab-ci-inc.yml`

**Purpose**
- Defines hidden/reusable GitLab CI templates for Mesa test jobs (`.test-*`, `.deqp-test`, `.fossilize-test`, `.download_s3`, etc.).
- Centralizes common test behavior: artifact handling, S3 download flow, runner setup, and per-test-family variables.

**Important symbols / configuration**
- `.test`:
  - `interruptible: true` (cancel outdated branch jobs).
  - `GIT_STRATEGY: none` by default (test jobs consume prebuilt artifacts, not source builds).
  - Shared `before_script` includes `.download_s3` and `ldd` validation over `install/lib/*.so`.
  - Always uploads `results/`.
- `.formatting-check`:
  - Uses `GIT_STRATEGY: fetch` and fails on any diff via `git diff --exit-code`.
- Test families:
  - `.test-gl`, `.test-vk`, `.test-cl`, `.test-android` set `needs` and artifact identifiers (`S3_ARTIFACT_NAME`, `S3_ANDROID_ARTIFACT_NAME`).
  - `.test-android` sets `VK_DRIVER=lvp`, runs `install/cuttlefish-runner.sh`, and mixes host/guest artifact strategies.
- Trace/replay configs:
  - `.traces-test` and `.piglit-traces-test` define `HWCI_TEST_SCRIPT`, cache dirs, CI Tron proxy/download URL rewrites, JUnit/report artifacts.
- Scripted runners:
  - `.deqp-test` runs `install/deqp-runner.sh` with stale-results cleanup when `GIT_STRATEGY=none`.
  - `.fossilize-test` runs `install/fossilize-runner.sh`.
- `.download_s3`:
  - Pulls tarball artifacts from `${PIPELINE_ARTIFACTS_BASE}` using curl+tar.zstd.
  - Explicitly removes `install/` when workspace may be dirty.

**Dependencies**
- Heavy use of `extends`/`!reference` into definitions outside this file (`default`, `.common-rules`, `.never-post-merge-rules`, `.use-debian/*`).
- Relies on scripts under `install/` and runtime env vars (`PIPELINE_ARTIFACTS_BASE`, auth/proxy vars, S3 bucket/tag vars).
- Network dependency on `s3.freedesktop.org` and related backend endpoint.

**Integration role**
- Acts as the test-template library consumed by `.gitlab-ci/test/gitlab-ci.yml` and likely other CI files.
- Provides consistent contract for hardware/VM/trace tests across GL/VK/Android/Piglit/DEQP/Fossilize.

**Risks**
- `GIT_STRATEGY: none` can leak stale state if cleanup paths are incomplete.
- Optional `needs` can hide missing upstream jobs unless downstream scripts validate prerequisites.
- External artifact/network endpoints are availability and integrity bottlenecks.
- Broad artifact upload (`results/`) can increase storage usage and hide signal if not curated.

**Study notes**
- To understand a concrete job, resolve `extends` chain in order and merge variables/scripts/rules.
- Pay special attention to `HWCI_TEST_SCRIPT` overrides and `CI_TRON_*` proxy variables; they drive trace/test I/O behavior.

---

### FILE: `sources/graphics/mesa/.gitlab-ci/test/gitlab-ci.yml`

**Purpose**
- Top-level test-pipeline definition for this subtree.
- Includes the template file above, then declares concrete validation/sanity jobs (`mr-label-maker-test`, `rustfmt`, `shader-db`, `yaml-toml-shell-py-test`).

**Important symbols / configuration**
- `include: .gitlab-ci/test/gitlab-ci-inc.yml` imports reusable templates.
- `mr-label-maker-test`:
  - Runs in `sanity`, creates venv, installs `mr-label-maker` from GitLab, executes dry-run against MR IID.
- `rustfmt`:
  - Extends `.formatting-check` + rust-specific rules.
  - Uses `globstar`, loads Cargo env, runs `rustfmt --verbose src/**/*.rs`.
- `shader-db`:
  - `code-validation` stage job using x86_64 build image.
  - Trigger rules include multiple driver-related rule refs plus changes in job/script files.
  - Needs `debian-build-x86_64`, downloads S3 artifact, runs `.gitlab-ci/run-shader-db.sh`, stores `shader-db/`.
- `yaml-toml-shell-py-test`:
  - ARM64 build runner, no auto-retry.
  - Runs TOML lint, YAML lint, shellcheck, and pytest via repo scripts.
  - Rule matrix handles merge bot, direct pushes to default/staging branches, otherwise manual on matching file changes.
  - Uses `lint_files` anchor for shared `changes` set.

**Dependencies**
- Internal templates/rules from included CI files (`.use-debian/*`, `.lint-rustfmt-rules`, `.no-auto-retry`, many `*.rules` anchors).
- Repo scripts: `bin/toml_lint.py`, `.gitlab-ci/run-*.sh`.
- External package source for `mr-label-maker` (`git+https://gitlab.freedesktop.org/...`).

**Integration role**
- Implements quality gates before/alongside heavier build/test lanes:
  - MR metadata sanity check.
  - Formatting enforcement.
  - Shader performance/regression dataset generation.
  - Multi-language lint/test hygiene checks.

**Risks**
- Installing tool directly from Git URL can introduce reproducibility drift if upstream changes.
- Rule complexity may make job triggering non-obvious; manual fallback can reduce automatic coverage.
- `shader-db` driver/rule sync comment indicates maintenance burden; drift can silently miss intended coverage.
- `globstar` rustfmt scope depends on shell behavior and repo layout; unexpected files may be included/excluded.

**Study notes**
- Start with the `rules` and `changes` logic to understand when jobs run; this file is trigger-heavy.
- Cross-check `lint_files` anchor and “keep in sync” comments: these are likely hotspots for future CI regressions.

