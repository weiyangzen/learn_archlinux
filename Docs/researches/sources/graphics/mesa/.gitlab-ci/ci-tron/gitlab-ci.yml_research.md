# Research: sources/graphics/mesa/.gitlab-ci/ci-tron/gitlab-ci.yml

Source group: `group-020555-f450d541c50f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/.gitlab-ci/ci-tron/gitlab-ci.yml`

**Purpose**
Defines reusable GitLab CI templates for running Mesa HW tests on a CI-tron farm via boot2container (B2C), with architecture-specific variants (`x86_64`, `arm64`, `arm32`) and test-family variants (`vk`, `gl`, `video`, sanitizer/manual flavors).

**Important symbols / configuration**
- Base template: `.ci-tron-test` extends `.ci-tron-b2c-job-v1`.
- Execution model:
  - `GIT_STRATEGY: none` (job does not fetch repo at runtime).
  - Remote artifact fetch + unpack in DUT shell via `CI_TRON__B2C_EXEC_CMD` (`curl ... | tar ...`, then `install/common/init-stage2.sh`).
- Success/session parsing:
  - `CI_TRON_PATTERN__JOB_SUCCESS__REGEX: hwci: mesa: exit_code: 0\r$`
  - `CI_TRON_PATTERN__SESSION_END__REGEX: ... safe to turn off your computer\r$`
- Timeouts:
  - First console activity: `2` min, `3` retries.
  - Ongoing console activity: `5` min.
- Artifact/cache paths:
  - Shader/test caches in `/cache`.
  - Install artifact URL built from `PIPELINE_ARTIFACTS_BASE` + `S3_ARTIFACT_NAME`.
  - Collects `results/**/junit.xml` and full `results/` as job artifacts.
- Safety/validation:
  - `before_script` evaluates JWT setup script, enforces non-empty `CI_TRON_DUT_SETUP_TAGS`, opens a CI section marker.
- Matrix shaping:
  - Per-arch kernel/initramfs URLs from B2C release.
  - `S3_ARTIFACT_NAME` selects matching build artifact.
  - ASAN/UBSAN variants set sanitizer artifact names and `DEQP_FORCE_ASAN` where needed.
  - `needs` ties each test template to upstream Debian build jobs.

**Dependencies**
- External CI templates: `.ci-tron-b2c-job-v1`, `.use-debian/*`.
- Upstream jobs: `debian-*`, `debian/*_test-*`, sanitizer build jobs.
- Remote infra/services:
  - `gitlab.freedesktop.org/gfx-ci/boot2container` release assets.
  - Artifact hosting at `https://$PIPELINE_ARTIFACTS_BASE/...`.
  - CI-tron farm tags and DUT registration command (`setup --tags ...`).

**Integration role**
Acts as the hardware-test bridge between Mesa build artifacts and CI-tron DUT execution. It standardizes boot/runtime behavior once in `.ci-tron-test`, then composes per-arch/per-suite jobs via `extends` and `needs`, minimizing duplication while preserving variant-specific artifact selection.

**Risks**
- `curl | tar` install path has no explicit checksum/signature validation in this file.
- Regexes include `\r` end-of-line assumptions; log format drift can cause false negatives.
- Fixed `B2C_VERSION` may drift from expected kernel/userspace compatibility.
- Tight console timeouts may cause flaky failures on slow/contended farm nodes.
- Heavy reliance on environment variables (`CI_TRON_DUT_SETUP_TAGS`, artifact URL vars, JWT script); misconfiguration fails early.

**Study notes**
- Read this file as a template hierarchy:
  1. `.ci-tron-test` = common HWCI contract.
  2. `.ci-tron-<arch>-test` = boot image + default artifact per architecture.
  3. `.ci-tron-<arch>-test-<suite>` = suite binding + upstream `needs`.
- The key control point for “what gets tested” is `S3_ARTIFACT_NAME` + upstream `needs`; the key control point for “how DUT runs it” is `CI_TRON__B2C_EXEC_CMD` and `HWCI_TEST_SCRIPT`.

