# Research: sources/base-system/util-linux/.github/workflows/differential-shellcheck.yml

Source group: `group-009222-274f25c405ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/.github/workflows/cibuild-setup-ubuntu.sh`
- **Purpose:** Prepares Ubuntu CI hosts with build/test dependencies for util-linux across compiler, coverage, sanitizer, manpage-translation, and cross-target scenarios.
- **Important symbols/configuration:** `PACKAGES`, `PACKAGES_OPTIONAL`, `QEMU_USER` gate for `linux-modules-extra-$(uname -r)`, `TRANSLATE_MANPAGES=yes` adds `po4a`, `COMPILER`/`COMPILER_VERSION` decide toolchain repos and package names, `vm.mmap_rnd_bits=28` for ASAN stability.
- **Dependencies:** `apt-get`, `apt-cache`, `lsb_release`, `add-apt-repository`, `wget`, Ubuntu archive + optional LLVM apt repo + Ubuntu toolchain PPA.
- **Integration role:** Shared bootstrap script used by multiple workflows (`cibuild.yml`, `codeql.yml`, `coverity.yml`) before calling `cibuild.sh`.
- **Risks:** Uses deprecated `apt-key`; appends `deb-src` directly to `/etc/apt/sources.list` (side effects on runner image); optional package install masked by `|| true`; references `fatal` but function is not defined in-file.
- **Study notes:** Script assumes root/sudo context and noninteractive apt; behavior changes materially with env vars (`QEMU_USER`, `TRANSLATE_MANPAGES`, compiler inputs).

### `sources/base-system/util-linux/.github/workflows/cibuild.sh`
- **Purpose:** Central CI orchestration script with phase-driven execution (`CONFIGURE`, `MAKE`, `CHECK`, `DISTCHECK`, `COVERITY`, Meson phases, etc.).
- **Important symbols/configuration:** `PHASES`, compiler selection (`CC`/`CXX` from `COMPILER[_VERSION]`), build flags (`CFLAGS`, `CXXFLAGS`, `LDFLAGS`), sanitizer/coverage toggles (`SANITIZE`, `COVERAGE`), cross settings (`HOST_TRIPLET`, `DYNAMIC_LINKER`).
- **Dependencies:** Autotools path (`autogen.sh`, `./configure`, `make`), Meson/Ninja path, test harness (`./tests/run.sh`), coverage tooling (`lcov`, `setfacl`), Coverity CLI + network upload (`wget`, `curl`).
- **Integration role:** Execution engine invoked by almost every workflow job; provides consistent phase semantics across native, container, qemu-user, OpenWrt SDK, and macOS runs.
- **Risks:** `git clean -xdf` can remove generated/untracked artifacts aggressively; sanitizer runtime handling is complex and privilege-sensitive (`ldconfig`, `/etc/ld.so.conf.d` writes); Coverity token masking relies on `set +x` discipline.
- **Study notes:** `CONFIGUREFAST` falls through to `CONFIGURE`; `MAKE` enforces cleanliness via untracked-file check; `CHECK` contains key environment surgery for ASAN and coverage permissions.

### `sources/base-system/util-linux/.github/workflows/cibuild.yml`
- **Purpose:** Main CI matrix/workflow definition for build, test, coverage reporting, meson, distcheck, compatibility, architecture emulation, OpenWrt cross-build, and macOS.
- **Important symbols/configuration:** Multi-job strategy with per-job `env`; compiler/sanitizer matrix (`gcc/clang`, versions 15/20); repository scoping (`if: github.repository == 'util-linux/util-linux'` for some jobs); `concurrency` groups prevent stale duplicate runs.
- **Dependencies:** `actions/checkout`, `actions/cache`, `coverallsapp/github-action`, `uraimo/run-on-arch-action`, OpenWrt CDN SDK tarballs, Homebrew packages on macOS.
- **Integration role:** Top-level CI coordinator; delegates build logic to `cibuild-setup-ubuntu.sh`, `cibuild.sh`, and `openwrt-sdk-env.sh`.
- **Risks:** Uses some floating refs (`@master`) and mixed checkout versions (`v1` in compat job); external artifact/source availability (OpenWrt SDK URLs) can create flaky runs; privileged container/qemu execution expands attack surface.
- **Study notes:** `distcheck` depends on `build`; OpenWrt `CHECK` only on `x86` target; path filters skip doc-only changes for main build workflow.

### `sources/base-system/util-linux/.github/workflows/cifuzz.yml`
- **Purpose:** Runs OSS-Fuzz CIFuzz build+run pipeline on PRs and master pushes for util-linux fuzz targets.
- **Important symbols/configuration:** Matrix over sanitizers (`address`, `undefined`, `memory`) and architectures (`x86_64` plus `i386` for address); `fuzz-seconds: 180`; upload artifacts only on failure after successful build step.
- **Dependencies:** `google/oss-fuzz/infra/cifuzz/actions/build_fuzzers@master`, `.../run_fuzzers@master`, `actions/upload-artifact`.
- **Integration role:** Separate security-testing lane focusing on fuzz regressions, complementary to normal unit/integration CI.
- **Risks:** Uses `@master` action refs (supply-chain drift risk); short fuzz duration may miss deeper bugs; workflow gated to canonical repo only.
- **Study notes:** `allowed-broken-targets-percentage: 0` enforces strict fuzz target build health.

### `sources/base-system/util-linux/.github/workflows/codeql.yml`
- **Purpose:** Static analysis workflow using GitHub CodeQL for C/C++ and Python on master PRs/pushes.
- **Important symbols/configuration:** Language matrix (`cpp`, `python`), query suites (`security-extended`, `security-and-quality`), explicit query exclusions for three C++ checks.
- **Dependencies:** `github/codeql-action/init@v4`, `github/codeql-action/analyze@v4`, setup script for dependencies, Meson/Ninja for C++ build extraction.
- **Integration role:** Security SAST lane; reuses Ubuntu dependency bootstrap from `cibuild-setup-ubuntu.sh`.
- **Risks:** Excluded queries reduce noise but can hide true positives in those categories; only C++ path does explicit build, so extraction quality depends on language mode.
- **Study notes:** Runs on `ubuntu-22.04` (pinned image), unlike several other jobs using `ubuntu-latest`.

### `sources/base-system/util-linux/.github/workflows/coverity.yml`
- **Purpose:** Scheduled daily Coverity submission job.
- **Important symbols/configuration:** Cron `0 0 * * *`; env includes `COVERITY_SCAN_TOKEN` secret and `COMPILER=gcc`; phases are `CONFIGURE` then `COVERITY`.
- **Dependencies:** `actions/checkout@v6`, setup script, `cibuild.sh` Coverity functions, Coverity cloud endpoint.
- **Integration role:** Dedicated long-interval static analysis feed distinct from per-PR CI.
- **Risks:** Only runs in upstream repo and relies on secret + external service uptime; scheduled-only cadence delays detection compared to PR-time checks.
- **Study notes:** Coverity project name mapping is handled inside `cibuild.sh` (`karelzak/util-linux`).

### `sources/base-system/util-linux/.github/workflows/differential-shellcheck.yml`
- **Purpose:** Lints only shell-script diffs in PRs against master.
- **Important symbols/configuration:** `fetch-depth: 0` for full diff context; `severity: warning`; token from `GITHUB_TOKEN`.
- **Dependencies:** `redhat-plumbers-in-action/differential-shellcheck@v5`, checkout action.
- **Integration role:** Lightweight shell quality gate reducing noise vs full-repo shell linting.
- **Risks:** Warning-level output may not block problematic patterns depending on action behavior/policy; scope limited to changed lines.
- **Study notes:** PR-only trigger; no push/scheduled execution.

### `sources/base-system/util-linux/.github/workflows/labeler.yml`
- **Purpose:** Automatically applies labels to pull requests.
- **Important symbols/configuration:** Trigger is `pull_request_target`; permissions include `pull-requests: write`; action `actions/labeler@v6`.
- **Dependencies:** GitHub labeler action and repo labeler config (not shown here).
- **Integration role:** Maintainer triage automation, not a build/test control.
- **Risks:** `pull_request_target` runs in base-repo security context; safe config is critical to avoid untrusted-code interaction.
- **Study notes:** Minimal workflow; behavior is primarily defined by external labeler configuration files.

### `sources/base-system/util-linux/.github/workflows/openwrt-sdk-env.sh`
- **Purpose:** Exports OpenWrt SDK toolchain environment so util-linux can be configured/built against OpenWrt targets in CI.
- **Important symbols/configuration:** Resolves SDK path, derives `STAGING_DIR`, sources `info.mk`, exports toolchain vars (`CC`, `HOST_TRIPLET`, `DYNAMIC_LINKER`, `BISON_PKGDATADIR`, `M4`, `LD_LIBRARY_PATH`, `PATH`).
- **Dependencies:** OpenWrt SDK directory structure (`staging_dir/...`, `info.mk`), `realpath`, shell glob expansion.
- **Integration role:** Sourced by OpenWrt job steps in `cibuild.yml` before invoking `cibuild.sh` phases.
- **Risks:** Assumes exactly one matching `toolchain-*` and musl loader glob; fragile if SDK layout changes or multiple matches occur.
- **Study notes:** Explicitly sets cross-linker path and host triplet, enabling `cibuild.sh` cross options (`HOST_TRIPLET`, `DYNAMIC_LINKER`) to take effect.

