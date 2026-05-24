# Research: sources/graphics/mesa/.gitlab-ci/build/gitlab-ci-inc.yml

Source group: `group-020554-4dd00bdffb03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/.gitlab-ci/build/gitlab-ci-inc.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/.gitlab-ci/build/gitlab-ci-inc.yml)

- **Purpose**
  - Defines reusable CI job templates for Mesa build stages (`build-for-tests`, `build-only`) and shared Linux/Windows build behavior.
  - Centralizes common timeout, artifacts, ccache usage, and job inheritance patterns to reduce duplication in the main pipeline file.

- **Important symbols/config**
  - `.meson-build-for-tests` and `.meson-build-only` are core templates; `*meson-build` anchor reuses the same Meson build command.
  - `.build-common` sets baseline behavior: `interruptible: true`, `BUILD_JOB_TIMEOUT`, `RUN_MESON_TESTS`, default artifact collection, and no artifact dependencies.
  - `.build-run-long` raises timeout for known-slow jobs.
  - `.build-linux` adds ccache env (`CCACHE_DIR`, `CCACHE_BASEDIR`, PATH shim) plus before/after stats reporting.
  - `.build-windows` switches cache strategy to `subprojects/packagecache`.
  - `.ci-deqp-artifacts` standardizes artifact paths for deqp-related jobs.

- **Dependencies**
  - Relies on external templates not shown here: `.build-rules`, `.build-only-delayed-rules`, `.windows-docker-tags`, `default.before_script`.
  - Calls repo scripts: `.gitlab-ci/meson/build.sh`, `.gitlab-ci/prepare-artifacts.sh`.
  - Assumes availability of `timeout`, `bash --login`, `ccache`, and GitLab CI artifact/report semantics.

- **Integration role**
  - Acts as the foundation layer included by `build/gitlab-ci.yml`; most concrete jobs inherit from these templates.
  - Encodes cross-platform policy (timeouts/artifacts) and platform-specific behavior (Linux ccache vs Windows cache path).

- **Risks**
  - Timeout mismatch (`BUILD_JOB_TIMEOUT` vs job `timeout`) can hide where failures are enforced.
  - ccache behavior depends on runner image contents (`/usr/bin/ccache`, `/usr/lib/ccache`) and may vary silently.
  - Artifact path assumptions are tightly coupled to build directory layout (`_build/...`, `artifacts`).

- **Study notes**
  - Hidden jobs (dot-prefixed) are templates only; trace effective config by following `extends` chains.
  - The YAML anchor `&meson-build` is a key reuse point across build stages.
  - Compare this file first when a concrete job’s behavior seems surprising; many defaults originate here.

---

### [sources/graphics/mesa/.gitlab-ci/build/gitlab-ci.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/.gitlab-ci/build/gitlab-ci.yml)

- **Purpose**
  - Declares the concrete Mesa build matrix across distro/toolchain/architecture/sanitizer/platform targets.
  - Uses shared templates to produce validation coverage for Linux, Windows, Android, cross-arch, debug/release, and sanitizer builds.

- **Important symbols/config**
  - `include` imports `gitlab-ci-inc.yml`, so this file is mostly specialization via `extends` + per-job variables.
  - `make-git-archive` creates and uploads a source tarball, including a pinned `perfetto` subproject snapshot.
  - Core build-tuning variables repeated per job: `DRI_LOADERS`, `GALLIUM_ST`, `GALLIUM_DRIVERS`, `VULKAN_DRIVERS`, `EXTRA_OPTION`, `BUILDTYPE`, `RUN_MESON_TESTS`, `HOST_BUILD_OPTIONS`.
  - Sanitizer variants (`asan`, `msan`, `ubsan`) narrow driver sets and disable tests when runtime cost is high.
  - Cross/arch templates (`.meson-cross`, `.meson-arm`) are reused by arm32/arm64/x86_32/riscv64/s390x/ppc64el jobs.
  - Some release jobs append conditional artifact preparation under `MESA_CI_PERFORMANCE_ENABLED`.

- **Dependencies**
  - Heavy dependence on external hidden templates not shown (`.use-debian/*`, `.use-fedora/*`, `.use-alpine/*`, `.android-variables`, `.windows-build-rules`, etc.).
  - Depends on Meson options supported by Mesa build system and on helper scripts like `.gitlab-ci/create-llvm-meson-wrap-file.sh`.
  - Uses S3 upload tooling (`ci-fairy s3cp`) and CI-provided env vars/tags.

- **Integration role**
  - This is the operational CI matrix that transforms shared template policy into specific coverage lanes.
  - Encodes compatibility strategy: broad driver enablement in baseline jobs, constrained lanes for sanitizer/cross builds, and separate release/warning-guard jobs.

- **Risks**
  - Large, manually maintained matrix increases drift risk (inconsistent flags across similar jobs).
  - Many jobs disable or reduce tests for speed; regressions may slip outside tested suites.
  - Host-build workaround complexity (`mesa-clc`/`precomp-compiler`) can mask toolchain-specific failures.
  - Duplicate or repeated options (e.g., repeated `imagination-srv=true` in one job) hint at maintenance debt.
  - `git clean -dxf .` in Android dual-build flow is destructive inside job workspace by design; safe in CI, but sensitive to script assumptions.

- **Study notes**
  - Read by inheritance layers: template -> family template (`.meson-cross`, `.meson-arm`) -> concrete job overrides.
  - Track performance-sensitive lanes via `.build-run-long`, explicit `timeout`, and `RUN_MESON_TESTS` toggles.
  - For debugging a lane, first diff its variables against its parent job/template rather than reading it in isolation.

