# Research: sources/base-system/curl/.github/workflows/configure-vs-cmake.yml

Source group: `group-001310-40b07df6fa25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/.github/workflows/appveyor-status.yml`
- **Purpose:** Converts one AppVeyor status event into per-job GitHub commit statuses.
- **Important symbols/config:** Trigger is `on: status`; only runs for `github.event.sender.login == 'appveyor[bot]'`; `concurrency` keys on workflow + SHA + target URL; maps AppVeyor job states (`queued/starting/running/...`) to GitHub status states via `jq`.
- **Dependencies:** `curl`, `sed`, `jq`, `parallel`, `gh` CLI, `GITHUB_TOKEN` with `statuses: write`.
- **Integration role:** Bridges external AppVeyor job granularity into native GitHub status contexts (`AppVeyor / ...`) so branch protection can reason over each sub-job.
- **Risks:** Relies on AppVeyor API payload shape (`.build.jobs[]`), URL transform correctness, and bot identity check; status mapping or API drift can silently misreport CI state.
- **Study notes:** Tight permission scope is good; uncommon `status` event is easy to overlook when debugging missing runs.

## `sources/base-system/curl/.github/workflows/checkdocs.yml`
- **Purpose:** Runs documentation-only quality checks for prose, spelling, synopsis, and examples.
- **Important symbols/config:** Path-filtered on docs/markdown/script changes; split jobs (`proselint`, `pyspelling`, `synopsis-man-examples`) because some checks mutate files; custom `.proselintrc` generated inline.
- **Dependencies:** Python venv, `proselint`, `pyspelling`, `aspell`, perl helper scripts (`trimmarkdownheader.pl`, `verify-synopsis.pl`, etc.).
- **Integration role:** Fast docs gate that avoids running full source CI for documentation edits.
- **Risks:** Tooling and apt mirror setup can be flaky; exception lists may hide real doc issues; trimming scripts modify worktree state within job.
- **Study notes:** Two separate prose profiles exist (normal vs “special prose” files with aggressive punctuation needs).

## `sources/base-system/curl/.github/workflows/checksrc.yml`
- **Purpose:** Source-level static checks and hygiene checks independent of platform build matrices.
- **Important symbols/config:** Jobs cover `checksrc`, linters/REUSE, complexity (`pmccabe`), `xmllint`, and misc CI checks (`zizmor`, `actionlint`, `shellcheck`, `yamlcheck`, `badwords`).
- **Dependencies:** Perl/Python scripts, `reuse`, `codespell`, `typos`, `pytype`, `ruff`, `cmakelint`, `pmccabe`, `libxml2-utils`, Homebrew-installed CI linters.
- **Integration role:** Early quality gate catching style, licensing, workflow lint, and complexity regressions before heavier builds/tests.
- **Risks:** Many external package installs increase flake risk; tight timeouts in some jobs; mixed `ubuntu-slim`/ARM runners may diverge in behavior.
- **Study notes:** `permissions: {}` globally with per-job/tool token use is a deliberate hardening pattern.

## `sources/base-system/curl/.github/workflows/checkurls.yml`
- **Purpose:** Verifies URLs in repository documentation/content.
- **Important symbols/config:** Runs on push/PR and daily cron; scheduled runs restricted to upstream owner (`curl`) via job-level `if`.
- **Dependencies:** `scripts/mdlinkcheck` and repository checkout.
- **Integration role:** Prevents link rot while keeping fork schedules from wasting resources.
- **Risks:** External site instability can cause noisy failures; dry-run mode on PR/push may miss issues only detectable in full check.
- **Study notes:** Separation of dry-run vs scheduled full run balances signal and CI cost.

## `sources/base-system/curl/.github/workflows/codeql.yml`
- **Purpose:** Security scanning for GitHub Actions/Python and C code via CodeQL.
- **Important symbols/config:** Path ignores reduce noise; weekly cron plus push/PR; `security-events: write`; C analysis matrix on Linux + Windows with manual builds and multiple TLS/HTTP3 configurations.
- **Dependencies:** `github/codeql-action` init/analyze, build toolchains, many SSL/HTTP deps via apt/brew.
- **Integration role:** Feeds GitHub security alerts with code-property analysis under realistic build configurations.
- **Risks:** Manual multi-config build logic is complex and fragile; dependency install failures can block analysis; deleting test `.c` files changes scan scope intentionally.
- **Study notes:** `trap-caching: false` and `build-mode: manual` indicate deliberate control over capture fidelity.

## `sources/base-system/curl/.github/workflows/configure-vs-cmake.yml`
- **Purpose:** Ensures Autotools and CMake generate equivalent configuration artifacts.
- **Important symbols/config:** Triggered only on build-system-related file changes; runs Linux/macOS/Windows triplets; compares `curl_config.h`, `libcurl.pc`, and `curl-config`.
- **Dependencies:** `autoreconf`, `configure`, `cmake`, MinGW cross compiler, compare scripts (`cmp-config.pl`, `cmp-pkg-config.sh`).
- **Integration role:** Guards parity between two supported build systems and catches feature-detection drift.
- **Risks:** Platform-specific detection differences can create noisy diffs; brew install instability on macOS handled with retry loop but still brittle.
- **Study notes:** Logs and grouped dumps are intentionally verbose to debug mismatches quickly.

## `sources/base-system/curl/.github/workflows/curl-for-win.yml`
- **Purpose:** Runs curl-for-win downstream build scenarios against current curl revision.
- **Important symbols/config:** Multiple job variants (glibc/musl/mac/win); clones `curl-for-win`, sets `CW_*` env controls, executes containerized scripts via `podman`.
- **Dependencies:** External repo `curl/curl-for-win`, podman images/scripts, host build tools.
- **Integration role:** Validates compatibility with a major downstream packaging ecosystem and non-default toolchain combinations.
- **Risks:** Uses moving external repo tip (`git clone --depth 1`) and container images, so reproducibility may drift; network-heavy steps can be flaky.
- **Study notes:** `CW_REVISION="${GITHUB_SHA}"` ties downstream build to exact source under test.

## `sources/base-system/curl/.github/workflows/distcheck.yml`
- **Purpose:** Verifies release tarball correctness, installability, reproducibility, and packaging completeness.
- **Important symbols/config:** Creates test tarballs (`maketgz`, `dmaketgz`), re-builds in/out-of-tree across Autotools/CMake (including no-Perl cases), runs `distfiles.sh`, and CMake integration tests including old CMake.
- **Dependencies:** Build toolchains, test infra, artifact upload/download actions, scripts like `verify-release`, `installcheck.sh`.
- **Integration role:** Release-readiness gate ensuring distributed source artifacts are self-contained and reproducible.
- **Risks:** High orchestration complexity; artificial versions (`99.98.97`, `9.10.11`) require careful script assumptions; many downstream-style install paths/env tweaks.
- **Study notes:** Fixed `SOURCE_DATE_EPOCH` is central to reproducibility checks.

## `sources/base-system/curl/.github/workflows/fuzz.yml`
- **Purpose:** Delegates fuzz CI to dedicated `curl-fuzzer` reusable workflow.
- **Important symbols/config:** Uses `uses: curl/curl-fuzzer/.github/workflows/ci.yml@master`; custom concurrency group `curl-fuzz-*` to avoid collisions.
- **Dependencies:** External repository workflow.
- **Integration role:** Keeps fuzzing logic centralized while integrating results into main CI.
- **Risks:** Unpinned `@master` introduces supply-chain/behavior drift risk; upstream workflow changes can break this repo unexpectedly.
- **Study notes:** Path ignores exclude CMake/docs/testdata to keep fuzz trigger focused on code-impactful changes.

## `sources/base-system/curl/.github/workflows/http3-linux.yml`
- **Purpose:** Deep Linux CI for HTTP/3 + multi-SSL + QUIC ecosystem compatibility.
- **Important symbols/config:** Two-phase design: `build-cache` compiles/caches third-party stacks; `linux` matrix tests Autotools/CMake combinations across awslc/boringssl/gnutls/libressl/openssl/quiche/wolfssl with valgrind and pytest.
- **Dependencies:** Large external dependency graph (openssl variants, ngtcp2/nghttp3/nghttp2, quiche, wolfssl, gnutls/nettle, etc.), apt/brew, cache action.
- **Integration role:** High-signal coverage for protocol frontier and backend permutations that typical CI misses.
- **Risks:** Very high runtime and flake surface; cache-key correctness is critical; mixed hash-verification practices and many external downloads/clones increase fragility.
- **Study notes:** Renovate-managed version envs make dependency updates explicit and auditable.

## `sources/base-system/curl/.github/workflows/label.yml`
- **Purpose:** Auto-labels PRs based on changed paths.
- **Important symbols/config:** Trigger is `pull_request_target`; uses `actions/labeler`; minimal job permissions (`contents: read`, `pull-requests: write`).
- **Dependencies:** `.github/labeler.yml`, GitHub token.
- **Integration role:** Triage automation for reviewer routing and workflow filtering.
- **Risks:** `pull_request_target` has elevated security sensitivity; safe here because it does not checkout/execute PR code.
- **Study notes:** Comment already flags dangerous-trigger concern and documents intended scope.

## `sources/base-system/curl/.github/workflows/linux-old.yml`
- **Purpose:** Validates curl build/test behavior on very old Linux baseline (Debian stretch + old CMake).
- **Important symbols/config:** Containerized stretch image, Freexian ELTS bootstrap, manual libc/libstdc++ upgrades for checkout compatibility, CMake 3.18 download, both CMake and Autotools flows.
- **Dependencies:** Archived Debian/Freexian repos, `httrack`, old toolchains, autotools/cmake.
- **Integration role:** Protects backwards-compatibility claims for legacy environments.
- **Risks:** Aging repositories/keys can break setup; security/update state of old distros is inherently fragile; bespoke bootstrap logic is maintenance-heavy.
- **Study notes:** Inline comments document expected breakpoints (e.g., Debian key expiry) and mitigation intent.

## `sources/base-system/curl/.github/workflows/linux.yml`
- **Purpose:** Main Linux CI matrix for broad functional, toolchain, backend, sanitizer, and protocol coverage.
- **Important symbols/config:** Large `matrix.build` spanning many SSL stacks, compilers, sanitizers, architectures, containers (Slackware/Alpine), torture tests, and optional steps (`pytest`, `randcurl`, etc.).
- **Dependencies:** Extensive apt/brew plus cached/source-built third-party libs (awslc/boringssl/mbedtls/wolfssl/rustls/openldap/fil-c, etc.).
- **Integration role:** Core regression net for Linux behavior, feature combinatorics, and build-system parity.
- **Risks:** Complexity and conditional logic are high; known flaky tests are selectively skipped; external dependency drift can affect determinism and cycle time.
- **Study notes:** Step flags (`install_steps`, `skipall`, `skiprun`, `pytest`, etc.) form an internal DSL worth mapping before edits.

## `sources/base-system/curl/.github/workflows/macos.yml`
- **Purpose:** Comprehensive Apple-platform CI: iOS cross-compile, macOS feature matrices, and compiler/Xcode/runner compatibility combinations.
- **Important symbols/config:** Separate `ios`, `macos`, and `combinations` jobs; heavy use of sysroot/deployment target handling, Apple IDN/SecTrust toggles, optional prefill consistency checks.
- **Dependencies:** Homebrew packages, Xcode toolchains, autotools/cmake, optional TLS libs and test services.
- **Integration role:** Ensures portability and behavior across Apple SDK/runtime/toolchain diversity.
- **Risks:** Brew instability, runner image/Xcode churn, and large matrix maintenance burden; many conditionals around compiler selection and sysroot.
- **Study notes:** Comments contain valuable historical mapping from macOS API availability to minimum deployment targets.

## `sources/base-system/curl/.github/workflows/non-native.yml`
- **Purpose:** CI for non-native targets and OSes (BSD variants, Android, MS-DOS).
- **Important symbols/config:** `cross` job via `cross-platform-actions` VM with `cpa.sh` shell; separate Android NDK matrix; MS-DOS builds with downloaded djgpp toolchain.
- **Dependencies:** Cross-platform action, platform package managers (`pkg`, `mport`, `pkgin`, `pkg_add`), Android NDK, djgpp binaries.
- **Integration role:** Expands confidence beyond first-class host OSes and catches portability regressions early.
- **Risks:** Emulation slowness leads to test/build skips; external VM/action reliability and legacy toolchain URL availability are critical.
- **Study notes:** Architecture-based test gating (`x86_64` only) is intentional performance control, not accidental coverage loss.

## `sources/base-system/curl/.github/workflows/windows.yml`
- **Purpose:** Full Windows CI stack across Cygwin, MSYS2/MinGW, standalone MinGW toolchains, Linux cross-MinGW, and MSVC/UWP/ARM.
- **Important symbols/config:** Shared cache stage for stunnel; large matrices with build/test skip flags, OpenSSH variants, UWP-specific flags, compiler/toolchain permutations, and known-flake test suppressions.
- **Dependencies:** MSYS2/Cygwin ecosystems, vcpkg, standalone toolchain downloads, OpenSSH packages, stunnel cache, cmake/autotools.
- **Integration role:** Primary Windows compatibility gate covering multiple runtime/ABI ecosystems used by downstream users.
- **Risks:** Highest complexity in the set; PATH/toolchain switching and conditional skips are easy to regress; many external downloads and platform-specific flakes.
- **Study notes:** Security/compat comments (e.g., libssh warning, checksum checks) are important maintenance anchors and should be preserved during refactors.

