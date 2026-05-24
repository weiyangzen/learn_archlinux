# Research: sources/graphics/mesa/.gitlab-ci/conditional-build-image-tags.yml

Source group: `group-020552-884320fdb093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-020552-884320fdb093

### `sources/graphics/mesa/.gitlab-ci/.flake8`
- **Purpose:** Central flake8 policy for CI Python linting.
- **Important config:** `max-line-length=159`, `exclude=.venv*`, broad `ignore` list (`E121/E126/E128/E203/E226/E231/E302/E303/F401/F541/F841/W503/W504`).
- **Dependencies:** Used by `.gitlab-ci/run-pytest.sh` flake8 stage.
- **Integration role:** Defines Mesa CI script style tolerance; intentionally looser than strict PEP8.
- **Risks:** Large ignore set can hide real issues (unused vars/imports, formatting mistakes).
- **Study notes:** Track whether ignored codes are historical debt vs still required.

### `sources/graphics/mesa/.gitlab-ci/all-flakes.txt`
- **Purpose:** Global known flaky test list.
- **Important symbols/config:** Two Vulkan WSI retired swapchain timing tests.
- **Dependencies:** Consumed by deqp-related runners as `--flakes`.
- **Integration role:** Prevents flaky tests from failing CI while preserving visibility.
- **Risks:** Flakes can become permanent blind spots.
- **Study notes:** Comment ties flake to swapchain handoff/atomic commit race in `wsi_common_display.c`.

### `sources/graphics/mesa/.gitlab-ci/all-single-thread.txt`
- **Purpose:** Tests that must run in isolation/single-thread context.
- **Important config:** DRM-master-requiring WSI tests; extreme memory consumers; large vkd3d stress tests.
- **Dependencies:** Passed via `--single-thread` in deqp-runner workflow.
- **Integration role:** Stabilizes CI by preventing contention/OOM from parallel scheduling.
- **Risks:** Longer wall-clock time; list drift as test behavior changes.
- **Study notes:** Comments provide concrete memory footprints, useful for capacity planning.

### `sources/graphics/mesa/.gitlab-ci/all-skips.txt`
- **Purpose:** Global skip regex list for unstable/irrelevant tests.
- **Important config:** Regex semantics warning; skips conformance version checks, extension-list checks, CPU timing-sensitive tests, platform-incompatible tests, known flaky cases, and huge-memory tests.
- **Dependencies:** Used by deqp/android runners (`--skips`).
- **Integration role:** Reduces false failures and unproductive coverage.
- **Risks:** Over-skipping can hide regressions; regex can unintentionally overmatch.
- **Study notes:** Strong distinction between CI practicality and conformance submission requirements.

### `sources/graphics/mesa/.gitlab-ci/all-slow-skips.txt`
- **Purpose:** Skip very slow tests in non-full pipelines.
- **Important config:** `dEQP-VK.memory.mapping.dedicated_alloc.*.implicit_unmap.*`.
- **Dependencies:** Added by deqp-runner unless job name contains `full`.
- **Integration role:** Keeps pre-merge cycle fast.
- **Risks:** Reduced pre-merge coverage for heavy memory-mapping paths.
- **Study notes:** Targets 32GB alloc/map/readback cases (high runtime, low incremental signal).

### `sources/graphics/mesa/.gitlab-ci/android-cts-runner.sh`
- **Purpose:** Execute Android CTS modules on device and validate completion/fail count.
- **Important symbols/config:** `ANDROID_CTS_TAG` check, include/skip filter file handling, optional `ANDROID_CTS_PREPARE_COMMAND`, summary parsing from `invocation_summary.txt`.
- **Dependencies:** `setup-test-env.sh`, `adb`, CTS toolchain/JDK, include/skip files in `install`.
- **Integration role:** Android validation path alternative to dEQP (`ANDROID_CTS_TAG` gated).
- **Risks:** Uses `eval` for filter/prepare command; brittle parsing if CTS summary format changes.
- **Study notes:** Explicitly fails if include file missing to avoid accidentally running full CTS.

### `sources/graphics/mesa/.gitlab-ci/android-deqp-runner.sh`
- **Purpose:** Push dEQP stack to Android device and run `deqp-runner suite`.
- **Important symbols/config:** Pushes binaries/mustpass/skips/fails/flakes; builds `BASELINE`; uses fractional execution and concurrency envs.
- **Dependencies:** `adb`, deqp payloads, suite TOML, artifacts staging tools.
- **Integration role:** Main Android dEQP executor under cuttlefish/device CI.
- **Risks:** Dynamic shell string execution and many runtime assumptions about pushed files/layout.
- **Study notes:** Artifact size control via XML pruning and JUnit synthesis mirrors host deqp pipeline.

### `sources/graphics/mesa/.gitlab-ci/android-runner.sh`
- **Purpose:** Prepare Android system image, inject Mesa/ANGLE libs, verify runtime versions, then dispatch CTS or dEQP.
- **Important symbols/config:** Overlay remount logic, `CUTTLEFISH_GPU_MODE`, `VK_DRIVER`, `ANGLE_TAG`, SurfaceFlinger PID restart validation.
- **Dependencies:** `adb root`, overlayfs support, eglinfo/vulkaninfo tools, install libs, optional ANGLE payload.
- **Integration role:** Core Android library-deployment and smoke-verification shim before tests.
- **Risks:** SELinux set permissive (`setenforce 0`), heavy system mutation, environment/version checks can be brittle.
- **Study notes:** Strong guardrails: refuses run if expected Mesa/ANGLE version hashes are not observed.

### `sources/graphics/mesa/.gitlab-ci/android-skips.txt`
- **Purpose:** Android-specific dEQP skips for fractional runs.
- **Important config:** Skip AHB external memory and all Vulkan WSI tests.
- **Dependencies:** Included by android-deqp-runner.
- **Integration role:** Avoids running cases expected in separate non-fractional jobs.
- **Risks:** Coverage gaps if separate jobs are missing/misconfigured.
- **Study notes:** Comments document intended split of responsibility across job types.

### `sources/graphics/mesa/.gitlab-ci/angle-skips.txt`
- **Purpose:** Skip tests unsupported by ANGLE waiver policy.
- **Important config:** Transform feedback array-element and related program interface query cases.
- **Dependencies:** Added when `ANGLE_TAG` is set.
- **Integration role:** Aligns CI expectations with ANGLE conformance waiver scope.
- **Risks:** Could mask new ANGLE support if list not revisited.
- **Study notes:** Directly tied to CTS waiver docs (`waivers.xml`, `gles3-waivers.txt`).

### `sources/graphics/mesa/.gitlab-ci/conditional-build-image-tags.yml`
- **Purpose:** Declared hashes for structured tag validation of conditional components.
- **Important config:** `CONDITIONAL_BUILD_*_TAG` variables (CTS, ANGLE, crosvm, fluster, piglit, vkd3d-proton, wine).
- **Dependencies:** Checked by `ci_tag_test_time_check` in runners.
- **Integration role:** Ensures runtime artifacts match declared build inputs.
- **Risks:** Tag drift causes hard failures; must be updated with component changes.
- **Study notes:** Works as CI integrity contract between image build and test phases.

### `sources/graphics/mesa/.gitlab-ci/create-llvm-meson-wrap-file.sh`
- **Purpose:** Generate a Meson subproject wrapper for a prebuilt Android LLVM artifact.
- **Important symbols/config:** Requires `ANDROID_LLVM_ARTIFACT_NAME`; writes `subprojects/llvm/meson.build`; enumerates many LLVM libs; extracts `LLVM_VERSION_STRING`.
- **Dependencies:** Existing LLVM install tree and headers/libraries.
- **Integration role:** Bridges external LLVM build into Meson dependency model.
- **Risks:** Hardcoded lib list can go stale across LLVM versions; shell interpolation inside heredoc is fragile.
- **Study notes:** Good candidate for automation from `llvm-config` outputs.

### `sources/graphics/mesa/.gitlab-ci/cross-xfail-ppc64el`
- **Purpose:** Cross-arch expected failure marker list for ppc64el.
- **Important config:** `lp_test_arit`.
- **Dependencies:** Consumed by CI test selection/expectation logic.
- **Integration role:** Prevents known arch-specific failure from gating merges.
- **Risks:** Single-line static list may miss evolving failures or improvements.
- **Study notes:** Keep in sync with architecture test health reviews.

### `sources/graphics/mesa/.gitlab-ci/cross-xfail-s390x`
- **Purpose:** Cross-arch expected failure marker list for s390x.
- **Important config:** `lp_test_format`.
- **Dependencies:** CI expectation layer.
- **Integration role:** Same role as ppc64el xfail file.
- **Risks:** Stale xfails can hide regressions or miss fixed tests.
- **Study notes:** Minimal content suggests targeted failure tracking.

### `sources/graphics/mesa/.gitlab-ci/crosvm-init.sh`
- **Purpose:** Guest init script inside crosvm VM to run test script and forward output.
- **Important symbols/config:** mounts proc/sys/devpts/tmpfs; sources env/setup scripts; FIFO for stderr via `dmesg`; vsock relay with `socat`; writes guest exit code.
- **Dependencies:** Guest kernel/userspace support, `socat`, shared temp dir with host.
- **Integration role:** Entrypoint for VM-contained CI execution.
- **Risks:** Failure handling around background processes and shutdown race conditions.
- **Study notes:** Separate vsock channels for stdout/stderr improves host-side logging clarity.

### `sources/graphics/mesa/.gitlab-ci/crosvm-runner.sh`
- **Purpose:** Host-side orchestration for launching crosvm test VM and collecting results.
- **Important symbols/config:** `CROSVM_TAG` check; optional `PARALLELISE_VIA_LP_THREADS`; unique VSOCK CID from `CI_JOB_ID` + thread; environment filtering; kernel download; crosvm run args.
- **Dependencies:** `setup-test-env.sh`, `crosvm`, `socat`, iptables, kernel artifacts, virgl render server.
- **Integration role:** Virtualized execution path for deqp/piglit-like jobs.
- **Risks:** Network/iptables side effects, `--disable-sandbox` usage, CID/socket collisions if assumptions fail.
- **Study notes:** Returns guest script status (not raw crosvm status), which is important for pipeline correctness.

### `sources/graphics/mesa/.gitlab-ci/cuttlefish-runner.sh`
- **Purpose:** Launch Android Cuttlefish VM, fetch Android Mesa artifact, run Android test flow.
- **Important symbols/config:** optional `ANGLE_TAG` validation; `launch_cvd` params (`gpu_mode`, CPUs, memory, security flags); exit trap collecting logcat/kernel/launcher logs.
- **Dependencies:** cuttlefish toolchain, `/dev/kvm`, artifact download infra, `android-runner.sh`.
- **Integration role:** Android-in-VM harness connecting Linux CI to Android test scripts.
- **Risks:** Runs with `-guest_enforce_security=false`; startup timeout/infra flakiness.
- **Study notes:** Uses deterministic vsock CID derivation from `CI_JOB_ID`.

### `sources/graphics/mesa/.gitlab-ci/deqp-runner.sh`
- **Purpose:** Primary host-side dEQP executor with baseline/flake/skip/single-thread aggregation and postprocessing.
- **Important symbols/config:** requires `GPU_VERSION`; builds `FILE_ARGS` from `all/driver/gpu` prefixes; optional `ANGLE/FLUSTER/PIGLIT/VKD3D_PROTON` tag checks; shader-cache tmpfs setup; fractioning and max-fails support.
- **Dependencies:** `deqp-runner`, install artifacts, optional virgl server, `report-flakes.py`, `zstd`.
- **Integration role:** Core graphics conformance/regression gate across many jobs.
- **Risks:** Complex env-dependent behavior; file naming conventions tightly coupled across repo.
- **Study notes:** Strong artifact-size hygiene (keep first 50 logs/XML/caselists).

### `sources/graphics/mesa/.gitlab-ci/download-git-cache.sh`
- **Purpose:** Fast-path repository bootstrap via cached tarball from S3-like storage.
- **Important symbols/config:** skips if `.git` exists; downloads `${CI_PROJECT_NAME}.tar.gz`; extracts into `CI_PROJECT_DIR`.
- **Dependencies:** `curl`, `tar`, `S3_*` and repo variables.
- **Integration role:** Reduces clone/setup time in CI contexts.
- **Risks:** Cache staleness, integrity assumptions, permissive `chmod a+w`.
- **Study notes:** Starts permissive (`set +e`) then switches strict mode after successful download.

### `sources/graphics/mesa/.gitlab-ci/farm-rules.yml`
- **Purpose:** Centralized GitLab rules controlling CI job execution per hardware farm enable/disable state.
- **Important symbols/config:** many `.<farm>-rules` and manual variants; `.disable-farm-rules`; uses `.ci-farms-disabled/*` and schedule-source guards.
- **Dependencies:** GitLab CI `rules` semantics, farm disable marker files.
- **Integration role:** Prevents accidental job execution on disabled infra, supports re-enable workflows.
- **Risks:** Rule complexity and ordering sensitivity can cause unexpected job inclusion/exclusion.
- **Study notes:** Rich inline documentation explains intent and edge cases, including Marge behavior.

### `sources/graphics/mesa/.gitlab-ci/fossilize-runner.sh`
- **Purpose:** Run Fossilize replay tests against built Vulkan driver.
- **Important symbols/config:** requires `VK_DRIVER`; sets `LD_LIBRARY_PATH` and `VK_DRIVER_FILES`; runs `install/fossils/fossils.sh`.
- **Dependencies:** installed fossils scripts, Vulkan ICD JSON, fossils config.
- **Integration role:** Detects Vulkan pipeline cache/replay regressions.
- **Risks:** Hardcoded x86_64 ICD filename; limited cross-arch flexibility.
- **Study notes:** Writes results under local `results/` for CI artifact capture.

### `sources/graphics/mesa/.gitlab-ci/fossils.yml`
- **Purpose:** Declares Fossilize database source and selected `.foz` traces.
- **Important config:** `fossils-db` repo URL + pinned commit; list of trace paths.
- **Dependencies:** consumed by fossils tooling/scripts.
- **Integration role:** Reproducible trace corpus selection.
- **Risks:** External repo availability and pinned commit longevity.
- **Study notes:** Mixes sascha-willems and parallel-rdp trace sets.

### `sources/graphics/mesa/.gitlab-ci/gpu-trace-replay.sh`
- **Purpose:** Run trace replay/image validation and optionally performance path with gpu-trace-perf.
- **Important symbols/config:** cache proxy selection; merge-bot stricter snapshot requirement; optional Wine and ANGLE trace package setup; Mesa runtime sanity check; `gpu-trace-perf replay` invocation.
- **Dependencies:** `setup-test-env.sh`, replay tools (`apitrace`, `gfxreconstruct`), trace DB/config artifacts, JWT access for private artifacts.
- **Integration role:** Image-regression detection against reference snapshots.
- **Risks:** Many infra dependencies (network/S3/auth); environment drift can create false negatives.
- **Study notes:** Failure path gives explicit checksum-update workflow for contributors.

### `sources/graphics/mesa/.gitlab-ci/image-tags.yml`
- **Purpose:** Canonical CI image/component tag manifest.
- **Important config:** build/test tags for Debian/Alpine/Fedora/Windows, kernel/firmware/pkg rev; includes conditional tag file.
- **Dependencies:** used by CI job definitions and structured tag checks.
- **Integration role:** Version pinning for reproducible build/test containers and artifacts.
- **Risks:** Tag length constraints and update coordination errors can break image references.
- **Study notes:** Comments explain naming strategy to avoid same-day collision.

### `sources/graphics/mesa/.gitlab-ci/prepare-artifacts.sh`
- **Purpose:** Prune and package install artifacts for downstream test jobs and optional S3 upload.
- **Important symbols/config:** removes nonessential binaries/includes/static libs; strips debug symbols (unless `ARTIFACTS_DEBUG_SYMBOLS`); writes `install/VERSION` with git SHA; copies CI helper scripts/txt/toml/yml; duplicate filename guard for `src/**/ci/*`.
- **Dependencies:** `setup-test-env.sh`, `strip`, `zstd`, `ci-fairy s3cp`.
- **Integration role:** Produces lean, self-contained test artifact bundle.
- **Risks:** Aggressive stripping/pruning may remove needed runtime bits if assumptions change.
- **Study notes:** Duplicate-name check prevents config-file clobber in flattened install directory.

### `sources/graphics/mesa/.gitlab-ci/report-flakes.py`
- **Purpose:** Parse result CSV and report flaky tests to IRC channel.
- **Important symbols/config:** `Connection` socket wrapper; `read_flakes()` for `Flake` status rows; known-flake regex matching; unique nick generation from runner + job id.
- **Dependencies:** Python stdlib only (`socket`, `re`, `argparse`, etc.), accessible IRC server.
- **Integration role:** Operational monitoring/visibility for flaky tests without failing CI.
- **Risks:** CSV regex parsing is simplistic; nonblocking recv handling likely brittle; IRC protocol assumptions.
- **Study notes:** Reports “NEW” prefix for flakes not matching known patterns.

### `sources/graphics/mesa/.gitlab-ci/run-pytest.sh`
- **Purpose:** Run CI tooling tests (`pytest`) and Python lint (`flake8`).
- **Important symbols/config:** `PYTHON_BIN=python3.13`; optional `USE_VENV`; pytest marker excludes `slow`; emits JUnit XML; uses `.gitlab-ci/.flake8`.
- **Dependencies:** `setup-test-env.sh`, Python packages from `bin/ci/test/requirements.txt`.
- **Integration role:** Validates Mesa CI helper scripts quality.
- **Risks:** Hardcoded Python version may break on environments lacking 3.13.
- **Study notes:** Supports local dev execution outside container by creating `.venv-pytest`.

### `sources/graphics/mesa/.gitlab-ci/run-shader-db.sh`
- **Purpose:** Batch-run shader-db across multiple drivers/platform emulations using DRM shim preload.
- **Important symbols/config:** loops over freedreno/lima/v3d/vc4, Intel platforms, nouveau chipsets, r300, radeonsi; outputs per-target reports.
- **Dependencies:** `setup-test-env.sh`, shader-db checkout at `/usr/local/shader-db`, shim libs in `install/lib`.
- **Integration role:** Shader compilation/statistics regression tracking across broad GPU matrix.
- **Risks:** Long runtime and heavy dependency on shim fidelity.
- **Study notes:** Uses env-based hardware identity injection (`INTEL_STUB_GPU_PLATFORM`, `NOUVEAU_CHIPSET`, `RADEON_GPU_ID`).

### `sources/graphics/mesa/.gitlab-ci/run-shellcheck.sh`
- **Purpose:** Run shellcheck over shell scripts in `.gitlab-ci`.
- **Important symbols/config:** `is_bash()` heuristics by extension/path/mime type; iterates `find ... -print0`.
- **Dependencies:** `shellcheck`, `file`.
- **Integration role:** Static quality gate for bash scripts.
- **Risks:** `read -d $''` looks suspicious/nonstandard; may be shell/implementation-sensitive.
- **Study notes:** Aggregates failures via `anyfailed` instead of fail-fast.

### `sources/graphics/mesa/.gitlab-ci/run-yamllint.sh`
- **Purpose:** Lint trace-related YAML files.
- **Important config:** finds `*traces*yml`; custom yamllint with large line-length max (`1000`).
- **Dependencies:** `yamllint`.
- **Integration role:** Syntax/style guard for trace configuration files.
- **Risks:** Scope excludes non-trace YAML; potential blind spots.
- **Study notes:** Intentionally lenient line-length suggests generated/long URL content tolerance.

### `sources/graphics/mesa/.gitlab-ci/setup-test-env.sh`
- **Purpose:** Shared CI shell library for logging sections, error handling, structured tag validation, env filtering, retry helpers.
- **Important symbols/config:** section helpers (`section_start/switch/end`), `trap_err`, structured tagging (`ci_tag_build_time_check`, `ci_tag_test_time_check`), `filter_env_vars`, `curl-with-retry`, runtime dir/results setup.
- **Dependencies:** bash features (`aliases`, `declare -n`, exported funcs), CI env vars, md5sum/curl/findmnt.
- **Integration role:** Foundational runtime contract sourced by most runner scripts.
- **Risks:** High coupling; small behavior changes can impact many jobs; heavy reliance on global env and aliases.
- **Study notes:** Includes BusyBox/GNU `date` compatibility and robust secret filtering before passing env to DUT/VM.

### `sources/graphics/mesa/.gitlab-ci/test-source-dep.yml`
- **Purpose:** CI ruleset mapping source changes to which jobs should run/manual/skip.
- **Important symbols/config:** scheduled vs non-scheduled rules, no-auto-retry profile, restricted trace access rules, core/gallium/gl/vulkan path lists, performance-job behavior, lint-specific rules.
- **Dependencies:** GitLab rules engine and pipeline variables (`CI_PIPELINE_SOURCE`, `GITLAB_USER_LOGIN`, etc.).
- **Integration role:** Major cost-control and signal-routing mechanism for Mesa CI.
- **Risks:** Complex rule precedence can lead to unexpected job omissions; path lists require continuous maintenance.
- **Study notes:** Distinguishes pre-merge strictness (especially Marge) from post-merge advisory/manual runs.

### `sources/graphics/mesa/.gitlab-ci/vkd3d-runner.sh`
- **Purpose:** Execute vkd3d-proton D3D12 tests, compare against expected fails/flakes, and gate on unexpected results.
- **Important symbols/config:** requires `VK_DRIVER` + `VKD3D_PROTON_TAG`; builds `VKD3D_TEST_EXCLUDE` from skip list; runtime Mesa sanity check via `vulkaninfo`; validates no duplicate flakes and no overlap with baseline; computes result statuses (`Crash/Fail/Unknown/UnexpectedImprovement`).
- **Dependencies:** `setup-test-env.sh`, vkd3d test suite, install config files, log directories.
- **Integration role:** Dedicated Direct3D-over-Vulkan regression gate.
- **Risks:** Parsing log text formats is brittle; status heuristics may misclassify edge failures.
- **Study notes:** Strong hygiene checks before run catch baseline/flake list inconsistencies early.

