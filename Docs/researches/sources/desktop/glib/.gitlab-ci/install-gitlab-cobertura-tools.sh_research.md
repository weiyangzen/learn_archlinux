# Research: sources/desktop/glib/.gitlab-ci/install-gitlab-cobertura-tools.sh

Source group: `group-009731-6ee3347ded08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/.gitlab-ci/README.md`
- **Purpose:** Maintainer playbook for rebuilding and publishing GLib CI container images.
- **Key config/symbols:** `.gitlab-ci/*.Dockerfile`, `run-docker.sh build/push`, `--base`, `--base-version`, `COVERITY_SCAN_PROJECT_NAME`, `COVERITY_SCAN_TOKEN`.
- **Dependencies:** GNOME GitLab container registry auth (PAT with `read_registry`/`write_registry`), optional Coverity Scan access.
- **Integration role:** Documents the manual workflow that keeps `.gitlab-ci.yml` image tags in sync with freshly built images.
- **Risks:** Version bump/manual tag update can be missed; auth/token setup is error-prone.

### `sources/desktop/glib/.gitlab-ci/alpine.Dockerfile`
- **Purpose:** Alpine-based CI image for GLib builds/tests.
- **Key config/symbols:** Installs build + doc + introspection deps, sets UTF-8 locale env, pins `meson==1.4.2` and `python-gitlab==6.5.0`, creates non-root `user`, pre-caches Meson subprojects.
- **Dependencies:** `apk`, `pip3`, `cache-subprojects.sh`, network access to GNOME GitLab.
- **Integration role:** Reproducible lightweight CI runtime with pre-fetched subprojects to reduce job latency.
- **Risks:** Pinned tool versions can age; `--break-system-packages` may conflict with distro Python policy.

### `sources/desktop/glib/.gitlab-ci/android-ndk.sh`
- **Purpose:** Installs a fixed Android NDK for cross builds.
- **Key config/symbols:** `ANDROID_NDK_VERSION=r23b`, hardcoded SHA-512 verification, install path `/opt/android-ndk`.
- **Dependencies:** `wget`, `sha512sum`, `unzip`.
- **Integration role:** Supplies deterministic Android toolchain used by Meson cross files/jobs.
- **Risks:** Version freeze may lag security/compatibility updates; URL or checksum drift breaks builds.

### `sources/desktop/glib/.gitlab-ci/cache-subprojects.sh`
- **Purpose:** Warm Meson subproject cache inside CI images.
- **Key config/symbols:** Shallow clone of GLib, `git submodule update --init`, `meson subprojects download`, deletes `.wrap` files, moves `subprojects/` out.
- **Dependencies:** `git`, `meson`, network.
- **Integration role:** Avoids subproject downloads during jobs, improving repeatability and speed.
- **Risks:** Depends on current upstream repo layout; removing wraps assumes cached tarballs are sufficient.

### `sources/desktop/glib/.gitlab-ci/check-gir-diff.py`
- **Purpose:** Compare generated GIR files to baseline and post/update MR comment with diff summary.
- **Key config/symbols:** `run_diff()` ignores line-number-only changes; `diffstat()` builds git-like summary; env vars (`CI_SERVER_URL`, `CI_PROJECT_PATH`, `CI_JOB_ID`, `GIR_CHECK_TOKEN_FILE`); args `--mr`, `--job`, `--sha`, `--comment-stamp`.
- **Dependencies:** `diff` tool, `python-gitlab`, GitLab API token file.
- **Integration role:** CI guardrail for ABI/introspection drift visibility in merge requests.
- **Risks:** Assumes exactly one MR from `iids`; parsing `+++` path with tab split is format-sensitive; comments can become large on huge diffs.

### `sources/desktop/glib/.gitlab-ci/check-todos.py`
- **Purpose:** Fail CI if branch introduces WIP markers in commits or added lines.
- **Key config/symbols:** `BANNED_KEYWORDS = TODO/XXX/WIP` (obfuscated in source), scans `git log` and `git diff -U0`.
- **Dependencies:** `git`, Python `re`/`subprocess`.
- **Integration role:** Enforces merge hygiene by blocking obvious unfinished markers.
- **Risks:** Diff filter uses `line.startswith("+ ")`, which may miss typical added lines (`+text` without space).

### `sources/desktop/glib/.gitlab-ci/clang-format-diff.py`
- **Purpose:** Reformat only changed lines from unified diff input (LLVM helper script).
- **Key config/symbols:** `-i`, `-p`, `-regex`/`-iregex`, `-sort-includes`, `-style`, `-binary`; maps hunk ranges to `clang-format -lines`.
- **Dependencies:** `clang-format` binary, diff on stdin, Python stdlib.
- **Integration role:** Powers style-check-diff CI signal with minimal formatting scope.
- **Risks:** Regex/path-strip mismatch can silently skip files; non-zero exit on formatting deltas may require explicit allow-failure policy.

### `sources/desktop/glib/.gitlab-ci/coverage-docker.sh`
- **Purpose:** Normalize/trim lcov data, convert to Cobertura, generate HTML coverage artifacts.
- **Key config/symbols:** Runs `fixup-cov-paths.py`; `lcov -r/-e` filters build/system/fuzz/subproject paths; `lcov_cobertura`; `cobertura-split-by-package.py`; `genhtml`.
- **Dependencies:** `lcov`, `genhtml`, `lcov-cobertura`, split script, Python.
- **Integration role:** Produces GitLab-consumable coverage reports plus browsable HTML output.
- **Risks:** Path filters can accidentally exclude useful coverage; toolchain mismatch can corrupt report generation.

### `sources/desktop/glib/.gitlab-ci/coverity-model.c`
- **Purpose:** Custom Coverity modeling file to reduce false positives and encode GLib-specific semantics.
- **Key config/symbols:** Sanitizer models (`g_stat`, `g_path_skip_root`, `g_action_name_is_valid`), panic/assert models (`g_log`, `g_return_if_fail_warning`), leak/taint handling, macro overrides (`G_LIKELY`, valgrind/dtrace toggles).
- **Dependencies:** Coverity special intrinsics (`__coverity_*`), manual upload to Coverity project settings.
- **Integration role:** Improves static-analysis signal quality across GLib/GIO scans.
- **Risks:** Divergence from real code semantics can hide defects or introduce misleading results; requires manual sync with Coverity UI config.

### `sources/desktop/glib/.gitlab-ci/coverity.Dockerfile`
- **Purpose:** Build image layer containing Coverity analysis toolkit.
- **Key config/symbols:** Extends `registry.gitlab.gnome.org/gnome/glib/fedora:v18`; downloads tool archive using form fields from `COVERITY_SCAN_PROJECT_NAME`/`COVERITY_SCAN_TOKEN`.
- **Dependencies:** `curl`, `tar`, valid Coverity credentials.
- **Integration role:** Enables Coverity jobs without bundling proprietary tool in repo.
- **Risks:** Base image version skew (`v18`) vs other images; secret handling depends on CI variable hygiene.

### `sources/desktop/glib/.gitlab-ci/cross_file_android_arm64_31.txt`
- **Purpose:** Meson cross file for Android ARM64 API level 31.
- **Key config/symbols:** NDK constants (`ndk_path`, `toolchain`), host machine `aarch64`, sysroot, binaries (`aarch64-linux-android31-clang` etc.), linker `gold`.
- **Dependencies:** NDK at `/opt/android-ndk`.
- **Integration role:** Standardized Android cross-compilation config used by CI/tooling.
- **Risks:** Hardcoded API/toolchain path; `gold` availability assumptions.

### `sources/desktop/glib/.gitlab-ci/cross_file_ios_example.txt`
- **Purpose:** Example Meson cross file for iOS arm64 builds.
- **Key config/symbols:** Explicit `-arch`, `-isysroot`, min iOS version flags across C/C++/ObjC, `growing_stack=true`.
- **Dependencies:** Local Xcode SDK path.
- **Integration role:** Reference template for developers; not a portable CI file as-is.
- **Risks:** SDK path/version are hardcoded and likely stale; must be adapted per machine/Xcode.

### `sources/desktop/glib/.gitlab-ci/cross_file_mingw64.txt`
- **Purpose:** Meson cross file for Windows x86_64 via MinGW.
- **Key config/symbols:** `host_machine` windows/x86_64, `c_link_args=['-fstack-protector']`, prefixed mingw tool binaries including `pkgconfig` and `windres`.
- **Dependencies:** Fedora/host MinGW toolchain packages.
- **Integration role:** Shared config for MinGW CI image/jobs.
- **Risks:** Tool prefix assumptions; stack-protector linkage detail is distro-specific.

### `sources/desktop/glib/.gitlab-ci/debian-stable.Dockerfile`
- **Purpose:** Debian Bookworm CI image with broad build/test/lint/doc tooling.
- **Key config/symbols:** Large apt dependency set, locale generation (C + many test locales), meson pinned to `1.4.2`, passwordless sudo for `sudo` group, non-root user creation, subproject caching.
- **Dependencies:** Debian repos, pip, `cache-subprojects.sh`.
- **Integration role:** Primary stable baseline image for many CI jobs (plus i386 variant via `ARCHITECTURE_PREFIX`).
- **Risks:** Heavy image maintenance burden; pinned Meson may conflict with project/tool evolution.

### `sources/desktop/glib/.gitlab-ci/fedora.Dockerfile`
- **Purpose:** Fedora-based CI image with broader dependency coverage (including analysis/cross tooling).
- **Key config/symbols:** DNF installs runtime/dev/test deps, pins Meson via pip, enforces `gi-docgen>=2026.1` fallback install, installs cobertura helper tools, sets machine-id, enables wheel sudo, installs Android NDK and subproject cache.
- **Dependencies:** Fedora repos, pip, `install-gitlab-cobertura-tools.sh`, `android-ndk.sh`, `cache-subprojects.sh`.
- **Integration role:** Rich CI environment for advanced jobs (docs, coverage, Android, diagnostics).
- **Risks:** Mixed package-manager + pip install paths; large dependency surface increases breakage probability.

### `sources/desktop/glib/.gitlab-ci/fixup-cov-paths.py`
- **Purpose:** Rewrite Windows-style paths in `.lcov` files to current CI workspace layout.
- **Key config/symbols:** Slash normalization, regex extract of old root `:(.*?)/glib/`, replacement with parent of cwd.
- **Dependencies:** Python stdlib only.
- **Integration role:** Preprocessing step before lcov filtering/aggregation.
- **Risks:** Regex `.group(1)` will crash if expected path pattern is absent; global string replacement may over-replace.

### `sources/desktop/glib/.gitlab-ci/gitlab-wait-for-mr-job.py`
- **Purpose:** Locate MR-related pipeline job, optionally wait for success, and emit job IDs for downstream steps.
- **Key config/symbols:** GitLab API helpers (`has_self_mr_note`, `get_latest_job_for_mr_parent`), args for MR/job/sha/output files/skip-marker text, polling loop with success/pending/canceled handling, exit `77` for skip conditions.
- **Dependencies:** `python-gitlab`, CI env/token file, GitLab API reachability.
- **Integration role:** Synchronization glue between jobs that consume artifacts/comments from other MR jobs.
- **Risks:** Assumes uniqueness for pipeline/job selection; time-based artifact expiry check can race; typo in expiry message (`exipred`) minor but indicates limited validation.

### `sources/desktop/glib/.gitlab-ci/install-gitlab-cobertura-tools.sh`
- **Purpose:** Install coverage conversion tooling not natively provided as desired.
- **Key config/symbols:** `pip3 install lcov-cobertura==2.0.2`; downloads `cobertura-split-by-package.py`, verifies SHA-512, rewrites shebang to Python 3.
- **Dependencies:** pip, wget, sha512sum, network.
- **Integration role:** Bootstraps coverage report compatibility for GitLab’s `coverage_report`.
- **Risks:** External script URL availability/trust boundary; pinned versions can become incompatible.

### `sources/desktop/glib/.gitlab-ci/mingw.Dockerfile`
- **Purpose:** CI image extension adding MinGW cross-compiler stack.
- **Key config/symbols:** Base `registry.../fedora:v41.3`, installs `mingw64-*` packages, copies cross file to `/opt`.
- **Dependencies:** Fedora package repos, prebuilt GLib Fedora image.
- **Integration role:** Dedicated environment for Windows cross-build jobs.
- **Risks:** Depends on exact base tag availability; limited package set may lag feature needs.

### `sources/desktop/glib/.gitlab-ci/run-check-todos.sh`
- **Purpose:** Wrapper to run TODO/WIP keyword check against MR diff range.
- **Key config/symbols:** Sources `search-common-ancestor.sh`; calls `check-todos.py` with `newest_common_ancestor_sha`.
- **Dependencies:** Git ancestry helper + Python checker script.
- **Integration role:** Ensures banned-keyword scan targets only relevant branch delta.
- **Risks:** Any ancestor-detection failure blocks this check.

### `sources/desktop/glib/.gitlab-ci/run-docker.sh`
- **Purpose:** Local maintainer utility to list/build/run/push CI Docker images.
- **Key config/symbols:** Backend selection (`podman`/`docker`/`sudo docker`), `read_arg` parser, commands `build/run/push/list`, special-case `debian-stable-i386`, tag convention `registry.gitlab.gnome.org/gnome/glib/<base>:<version>`.
- **Dependencies:** Container engine, registry login, matching Dockerfile.
- **Integration role:** Standardizes image lifecycle operations referenced by README.
- **Risks:** Shell parsing complexity can mis-handle unusual args; privileged docker usage differences across hosts.

### `sources/desktop/glib/.gitlab-ci/run-style-check-diff.sh`
- **Purpose:** Run advisory clang-format diff check on branch changes.
- **Key config/symbols:** Uses common ancestor, pipes `git diff -U0` into `clang-format-diff.py` with `clang-format-14`, captures exit status but prints advisory caveat.
- **Dependencies:** Git, clang-format script/binary, ancestor helper.
- **Integration role:** Soft style signal while deferring to GLib documented coding style.
- **Risks:** Tooling mismatch with project style causes noisy output.

### `sources/desktop/glib/.gitlab-ci/run-tests.sh`
- **Purpose:** Canonical Meson test runner for CI Linux jobs.
- **Key config/symbols:** First run strict tests; second run `--setup=unstable_tests --suite=failing --suite=flaky || true`.
- **Dependencies:** Meson build directory `_build`, `MESON_TEST_TIMEOUT_MULTIPLIER`.
- **Integration role:** Separates mandatory failures from flaky telemetry.
- **Risks:** Flaky suite regressions can accumulate because they do not fail pipeline.

### `sources/desktop/glib/.gitlab-ci/scan-build.sh`
- **Purpose:** Thin wrapper to execute `scan-build` with CI-provided flags.
- **Key config/symbols:** `exec scan-build ${SCAN_BUILD_FLAGS:-} "$@"`.
- **Dependencies:** `scan-build` in PATH.
- **Integration role:** Normalizes static-analysis invocation from `.gitlab-ci.yml`/Meson targets.
- **Risks:** Unset/misconfigured flags can silently reduce analysis coverage.

### `sources/desktop/glib/.gitlab-ci/search-common-ancestor.sh`
- **Purpose:** Compute newest merge base between source branch and upstream target branch.
- **Key config/symbols:** `ancestor_horizon=28` days; adds `safe.directory`; ensures `upstream` remote; shallow fetch by date; branch resolution via CI MR vars fallback to default/commit branch.
- **Dependencies:** Git remote/network access, CI branch env vars.
- **Integration role:** Shared primitive for diff-scoped checks (style, TODO, etc.).
- **Risks:** Horizon too short can fail merge-base discovery for old branches, forcing rebase/update.

### `sources/desktop/glib/.gitlab-ci/show-execution-environment.sh`
- **Purpose:** Emit detailed runtime diagnostics for CI troubleshooting.
- **Key config/symbols:** Dumps identity, capabilities, env, privileges, ulimits, proc status/mounts, machine-id files; each command guarded with `|| :`.
- **Dependencies:** Linux procfs/tools (`capsh`, `setpriv`, etc.).
- **Integration role:** Debug aid for container/runner environment drift.
- **Risks:** May expose sensitive env values if logs are widely visible.

### `sources/desktop/glib/.gitlab-ci/test-msvc.bat`
- **Purpose:** Build/test GLib with MSVC (including optional ARM64 cross setup) on Windows CI.
- **Key config/symbols:** Parses `--plat`, calls VS2019 `vcvarsall.bat`, writes temporary Meson cross file for `x64_arm64`, installs `meson==1.9.2`, runs compile/tests, cleans temporary cross file.
- **Dependencies:** Visual Studio Build Tools 2019, Python/pip, Meson.
- **Integration role:** Maintains native MSVC coverage separate from Unix-like shells.
- **Risks:** VS2019-specific SDK constraint is technical debt; second flaky test run is non-gating and may hide instability.

### `sources/desktop/glib/.gitlab-ci/test-msys2.sh`
- **Purpose:** Full MSYS2/MinGW CI build, test, optional coverage, and Windows docs artifact export.
- **Key config/symbols:** `pacman` dependency install, ccache setup, conditional local build of newer `gobject-introspection`, conditional `gi-docgen` subproject download, Meson setup with coverage toggle, baseline+final lcov capture, flaky test run tolerated, moves win32 docs to `_reference/`.
- **Dependencies:** MSYS2 ecosystem (`pacman`, `vercmp`), Meson, lcov, network.
- **Integration role:** Windows GNU toolchain validation plus coverage/docs outputs for downstream publishing.
- **Risks:** Version-comparison/install logic is complex and network-sensitive; comments note Meson option compatibility constraints.

### `sources/desktop/glib/.gitlab-ci/thorough-test-wrapper.sh`
- **Purpose:** Conditionally append `-m thorough` to test invocations.
- **Key config/symbols:** Skips thorough mode for Python-driven tests and `xmllint`; otherwise adds GTest thorough mode.
- **Dependencies:** Bash, test command arguments.
- **Integration role:** Centralizes “thorough mode where safe” behavior for CI test execution.
- **Risks:** String-match heuristics on `$1` may misclassify edge-case commands.

