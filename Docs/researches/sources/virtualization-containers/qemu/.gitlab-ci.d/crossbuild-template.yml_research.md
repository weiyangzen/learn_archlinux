# Research: sources/virtualization-containers/qemu/.gitlab-ci.d/crossbuild-template.yml

Source group: `group-036053-a82f6793a39b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/.gitlab-ci.d/base.yml`
- **Purpose**: Defines global CI defaults and the core `.base_job_template` rule engine used by almost all jobs.
- **Important symbols/config**:
  - `QEMU_CI_CONTAINER_TAG` default `latest`, overridden on staging branches.
  - `QEMU_CI_UPSTREAM` namespace gate (`qemu-project` by default).
  - Template vars: `FF_SCRIPT_SECTIONS`, `GIT_FETCH_EXTRA_FLAGS`, `DOCKER_V`.
  - Rule flags consumed by jobs: `QEMU_JOB_OPTIONAL`, `QEMU_JOB_SKIPPED`, `QEMU_JOB_FUNCTIONAL`, `QEMU_JOB_PUBLISH`, `QEMU_JOB_ONLY_FORKS`, `QEMU_CI`.
- **Dependencies**: GitLab rule evaluation semantics (“first match wins”); branch/tag naming conventions (`staging-X.Y`, `stable-*`).
- **Integration role**: Central policy layer controlling whether downstream container/build/test jobs auto-run, run manual, or never run.
- **Risks**:
  - Rule ordering is fragile; small reorder can silently invert behavior.
  - Regex-dependent branch policy can fail if naming conventions drift.
  - Fork behavior is easy to misconfigure (`QEMU_CI` values).
- **Study notes**: Read this first before analyzing any job file; downstream job behavior is mostly inherited from here.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/buildtest-template.yml`
- **Purpose**: Reusable templates for native and wasm build/test workflows plus artifact/test-log handling.
- **Important symbols/config**:
  - `.native_build_job_template`: configure/build/test with ccache and optional `LD_JOBS`, `TARGETS`, `CONFIGURE_ARGS`, `MAKE_CHECK_ARGS`.
  - `.native_build_artifact_template`: preserves `build` output while excluding bulky intermediates.
  - `.common_test_job_template`: reuses build artifacts, touches files to avoid rebuild churn, runs tests with `NINJA=":"`.
  - `.functional_test_job_template`: functional-test cache via `QEMU_TEST_CACHE_DIR`, sets `QEMU_JOB_FUNCTIONAL=1`.
  - `.wasm_build_job_template`: uses `emconfigure`/`emmake`.
- **Dependencies**: `scripts/ci/gitlab-ci-section`, Meson, Make, ccache, container images with expected toolchain.
- **Integration role**: Backbone templates extended by `buildtest.yml` jobs.
- **Risks**:
  - Artifact exclusion may miss needed objects in edge cases.
  - The no-rebuild trick (`NINJA=":"` + touch) can hide stale-state issues.
  - Functional cache can mask nondeterminism/flaky test behavior.
- **Study notes**: Understand these templates to interpret every concrete build/test job variant.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/buildtest.yml`
- **Purpose**: Concrete build/test matrix across distros, toolchains, targets, sanitizers, migration compatibility, docs/pages, fuzz, coverage, and wasm.
- **Important symbols/config**:
  - `needs` links build artifacts to check/functional jobs.
  - Heavy use of `IMAGE`, `TARGETS`, `CONFIGURE_ARGS`, `MAKE_CHECK_ARGS`.
  - Special control flags: `QEMU_JOB_OPTIONAL`, `QEMU_JOB_SKIPPED`, `QEMU_JOB_PUBLISH`.
  - Special jobs: `build-previous-qemu`, `migration-compat-*`, `pages`, `coverity`, `gcov`, CFI/TSAN, `build-tcg-disabled`, `build-tci`.
- **Dependencies**: Container jobs from `containers.yml`; templates from `buildtest-template.yml`; external tools (Coverity, gcovr, clang sanitizers, emsdk).
- **Integration role**: Main functional CI workload for Linux/shared-runner pipelines.
- **Risks**:
  - Very large matrix increases runtime/cost and maintenance complexity.
  - Many allow-failure/optional/skipped paths can hide regressions.
  - `build-previous-qemu` depends on tag availability and release timing window.
  - Memory-sensitive jobs (CFI/LTO) are known flaky/OOM.
- **Study notes**: Best approached by job families (distro matrix, sanitizer matrix, compatibility matrix, publishing/static-analysis extras).

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/check-dco.py`
- **Purpose**: Enforces DCO sign-off presence/quality on commits in branch delta vs upstream `master`.
- **Important symbols/config**:
  - Optional namespace arg (default `qemu-project`).
  - Adds temporary remote `check-dco`, computes merge-base with `HEAD`, scans commit messages for `Signed-off-by:`.
  - Rejects obvious bad signoff email containing `localhost`.
- **Dependencies**: Local git checkout with network access to GitLab; Python stdlib `subprocess`.
- **Integration role**: Used by `check-dco` CI job in `static_checks.yml`.
- **Risks**:
  - Hardcoded `master` base branch may mismatch if default branch changes.
  - Email validation is minimal heuristic.
  - Temporary remote name collision possible if already present.
- **Study notes**: Logic is branch-relative, not full-history; good target for robustness improvements around remote handling.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/check-patch.py`
- **Purpose**: Runs `scripts/checkpatch.pl` over commits since merge-base with upstream `master`.
- **Important symbols/config**:
  - Same namespace override pattern and temporary remote workflow as `check-dco.py`.
  - If no commits since ancestor, exits cleanly.
  - Executes `scripts/checkpatch.pl --terse <range>`.
- **Dependencies**: Git, Perl/checkpatch script availability, network access to upstream repo.
- **Integration role**: Lightweight style/static hygiene check (fork-focused in job config).
- **Risks**:
  - Same `master` assumption and temp-remote fragility.
  - Marked allow-failure in CI job, so policy is advisory by default.
- **Study notes**: Complements DCO check; together they form commit hygiene gates rather than hard merge blockers.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/check-units.py`
- **Purpose**: Analyzes `compile_commands.json` to report total compile units and repeated rebuild hotspots.
- **Important symbols/config**:
  - `extract_build_units()` counts occurrences of each `file`.
  - `analyse_units()` prints totals and top/least rebuilt units.
  - CLI: positional `cc_path`, optional `-n` top count (default 20).
- **Dependencies**: Valid/readable compile database generated by configure/build tooling.
- **Integration role**: Diagnostic signal for build duplication in `check-build-units` job.
- **Risks**:
  - Typo in docstring (“counds”); minor quality issue.
  - “Least rebuilt units” fixed to 10, not configurable.
  - Uses global `units` in `analyse_units` (`sum(units.values())`) rather than parameter name; works in current call path but is brittle.
- **Study notes**: Useful performance-maintenance aid; candidate for small refactor to remove implicit global dependency.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/cirrus.yml`
- **Purpose**: Offloads non-Linux builds/tests (FreeBSD, macOS) to Cirrus CI via GitLab jobs.
- **Important symbols/config**:
  - `.cirrus_build_job` uses `cirrus-run`, generates per-target YAML from template/vars.
  - Sets `QEMU_JOB_CIRRUS=1`; base rules prevent run without Cirrus credentials.
  - Target vars define VM type/image/resources, package commands, configure args, test targets.
- **Dependencies**: Cirrus credentials (`CIRRUS_GITHUB_REPO`, `CIRRUS_API_TOKEN`), cirrus template files under `.gitlab-ci.d/cirrus/`.
- **Integration role**: Extends platform coverage beyond shared Linux runners.
- **Risks**:
  - Two-CI-system integration increases failure modes (queue delays, auth drift).
  - Variable/template mismatch can generate invalid Cirrus config at runtime.
- **Study notes**: Validate by inspecting generated `.gitlab-ci.d/cirrus/$NAME.yml` in logs when debugging.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/container-core.yml`
- **Purpose**: Defines a minimal set of core Linux container image build jobs.
- **Important symbols/config**: `amd64-centos9-container`, `amd64-fedora-container` each set `NAME` and extend `.container_job_template`.
- **Dependencies**: `container-template.yml` include.
- **Integration role**: Produces baseline images consumed by many build jobs.
- **Risks**: If these fail, a large portion of downstream matrix blocks.
- **Study notes**: Small file but high blast radius.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/container-cross.yml`
- **Purpose**: Defines container build jobs for cross-toolchain environments (arm64, ppc64el, riscv64, s390x, tricore, xtensa, win64, wasm, etc.).
- **Important symbols/config**: One job per cross image, mostly `stage: containers`, each sets `NAME`.
- **Dependencies**: `.container_job_template`, matching Dockerfiles under `tests/docker/dockerfiles/`.
- **Integration role**: Supplies images for `crossbuilds.yml` and specialized build jobs.
- **Risks**: Missing/invalid image cascades into skipped or failed architecture coverage.
- **Study notes**: Mapping `NAME` to Dockerfile/toolchain is key for debugging cross failures.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/container-template.yml`
- **Purpose**: Common Docker-in-Docker logic to build/push CI container images with cache reuse.
- **Important symbols/config**:
  - Uses `docker:dind`, logs into GitLab registry.
  - `TAG` per project/branch tag and `COMMON_TAG` pinned to upstream `latest` for cache seed.
  - Rule override explicitly enables scheduled upstream runs, then references base rules.
- **Dependencies**: Docker daemon service, registry auth vars, dockerfiles path convention.
- **Integration role**: Foundational template for all container image pipeline jobs.
- **Risks**:
  - DIND instability/network/registry auth can break whole pipeline.
  - Cache strategy depends on upstream image availability.
- **Study notes**: Rule composition (`schedule` + `!reference`) is subtle and worth preserving carefully.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/containers.yml`
- **Purpose**: Aggregates core/cross container jobs and defines additional distro/python/nightly images plus weekly verification.
- **Important symbols/config**:
  - Includes `container-core.yml` and `container-cross.yml`.
  - Defines distro-specific container jobs and `python-container`.
  - `weekly-container-builds` depends on all container jobs; scheduled-only; runs `make docker-verify`.
- **Dependencies**: All container jobs, `docker-verify` make target, `skopeo`.
- **Integration role**: Entry point for container build subsystem and periodic integrity sweep.
- **Risks**:
  - Large fan-in dependency means one broken image can impact weekly validation.
  - Scheduled-only verifier may leave issues undetected between runs.
- **Study notes**: Useful place to assess total container surface area.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/crossbuild-template.yml`
- **Purpose**: Reusable templates for cross-system, cross-user, and accel-specific builds/tests plus optional test artifacts.
- **Important symbols/config**:
  - `.cross_system_build_job`: system-only build with broad target exclusions and optional installer build for Windows.
  - `.cross_accel_build_job`: isolates specific accel (`ACCEL`, default kvm) with optional extra configure opts.
  - `.cross_user_build_job`: user-mode build with excluded targets.
  - ccache setup and sectioned logs across templates.
- **Dependencies**: Cross container images/toolchains, QEMU configure options, possible `.exe` installer path.
- **Integration role**: Shared engine for jobs declared in `crossbuilds.yml`.
- **Risks**:
  - Large exclusion lists can become stale as targets evolve.
  - Installer logic guarded by `EXESUF=.exe`; fragile if build metadata changes.
- **Study notes**: Compare with native template to understand cross-specific policy differences.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/crossbuilds.yml`
- **Purpose**: Concrete cross-build job matrix wiring templates to architecture-specific container images and options.
- **Important symbols/config**:
  - Per-arch `system`, `user`, and selected `kvm-only`/`xen-only` variants.
  - Win64 job sets `CROSS_SKIP_TARGETS` and emits installer artifacts.
  - Uses `EXTRA_CONFIGURE_OPTS` for feature toggles (disable TCG, tracing backend, etc.).
- **Dependencies**: Cross containers from `container-cross.yml`; templates from `crossbuild-template.yml`.
- **Integration role**: Ensures non-native architecture/toolchain coverage in CI.
- **Risks**:
  - Option permutations are complex; subtle misconfig may still “build” but reduce meaningful coverage.
  - Per-arch exceptions can drift from intended support policy.
- **Study notes**: Trace each job’s `needs -> IMAGE -> template` chain for failure triage.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/custom-runners.yml`
- **Purpose**: Defines common policy for jobs on project-provided custom runners (non-shared environments), then includes per-platform job files.
- **Important symbols/config**:
  - `.custom_runner_template`: forces `GIT_STRATEGY: clone` for clean repos, custom fetch flags, junit/log artifacts.
  - Includes Ubuntu s390x/aarch64 and Debian ppc64le specific definitions.
- **Dependencies**: External runner fleet and included platform-specific YAML files.
- **Integration role**: Enables CI coverage where shared container runners are unsuitable/unavailable.
- **Risks**:
  - Depends on maintained runner infra and matching tags/OS state.
  - Clone strategy increases job time/network usage.
- **Study notes**: Good example of reliability tradeoff (fresh clone) vs performance.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/opensbi.yml`
- **Purpose**: Dedicated pipeline path for building/publishing OpenSBI cross-build image and OpenSBI firmware artifacts.
- **Important symbols/config**:
  - `.opensbi_job_rules`: custom trigger logic based on fork settings, file changes, branch name, commit message; blocks schedule on upstream.
  - `docker-opensbi`: builds/pushes image tags (`$CI_COMMIT_SHA` and stable `opensbi-cross-build`).
  - `build-opensbi`: uses built image, builds 32/64-bit generic firmware and captures stdout/stderr logs.
- **Dependencies**: Docker registry auth, `roms/opensbi` submodule, Make targets in `roms`.
- **Integration role**: Isolated sub-pipeline for firmware dependency maintenance.
- **Risks**:
  - Trigger conditions are intricate and may miss intended rebuilds.
  - Reusing mutable image tag can hide provenance if not paired with SHA tag usage.
- **Study notes**: Rule set intentionally diverges from base rules; treat as a special-case workflow.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/qemu-project.yml`
- **Purpose**: Top-level GitLab CI composition file for qemu-project pipelines.
- **Important symbols/config**:
  - `RUNNER_TAG` variable and default job `tags`.
  - Includes all subsystem YAMLs: base, stages, opensbi, containers, crossbuilds, buildtest, static checks, custom runners, cirrus, windows.
- **Dependencies**: Correct include paths and ordering.
- **Integration role**: Root assembly point; defines full pipeline graph by inclusion.
- **Risks**:
  - Include ordering can affect anchor/reference availability and behavior.
  - Centralized fan-in means merge conflicts likely in active CI development.
- **Study notes**: Start here for full CI map, then drill into included modules.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/stages.yml`
- **Purpose**: Declares pipeline stage order.
- **Important symbols/config**: `stages: [containers, build, test]`.
- **Dependencies**: Job `stage` fields across all included YAMLs.
- **Integration role**: Enforces broad dependency flow (image build before compile before tests unless `needs` short-circuits).
- **Risks**: Mis-staged jobs can delay execution or violate intended artifact availability.
- **Study notes**: Simple but foundational for scheduling semantics.

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/static_checks.yml`
- **Purpose**: Defines non-main build checks: patch style, DCO, Python min requirements/tox, Rust tooling, build-unit analysis.
- **Important symbols/config**:
  - `check-patch` (fork-only, allow_failure) and `check-dco`.
  - Python jobs depend on `python-container`.
  - `check-rust-tools-nightly` depends on `build-system-fedora-rust-nightly` artifacts; allow_failure.
  - `check-build-units` runs `.gitlab-ci.d/check-units.py` after configure.
- **Dependencies**: Scripts in `.gitlab-ci.d`, corresponding container images, prior build artifacts for rust check.
- **Integration role**: Quality signal layer separate from main functional matrix.
- **Risks**:
  - Several jobs are optional/allow_failure, reducing enforcement strength.
  - Tooling-version drift in container images can affect signal consistency.
- **Study notes**: Good place to see policy priorities (hard gate vs advisory check).

---

### `sources/virtualization-containers/qemu/.gitlab-ci.d/windows.yml`
- **Purpose**: Windows/MSYS2 build-and-test job on GitLab Windows runner.
- **Important symbols/config**:
  - Runner tag `saas-windows-medium-amd64`.
  - Extensive installer caching/validation (`msys2.exe` + `.sig`), dual `pacman -Syuu` updates.
  - Build env vars for ccache, symlink behavior, clang path for Rust bindgen.
  - Runs `../configure`, `make`, and `make check` via MSYS bash from PowerShell.
- **Dependencies**: Windows runner, network access to MSYS2 repos, PowerShell + Bash interop, package list availability.
- **Integration role**: Native Windows coverage not handled by Linux container jobs.
- **Risks**:
  - Long setup path and external mirrors increase flake potential.
  - Cache correctness logic is complex; subtle breakages can produce stale or broken environments.
  - Mixed shell contexts (PowerShell/MSYS bash) complicate debugging.
- **Study notes**: Time-stamped logging and cache-log artifact are critical for incident triage.

