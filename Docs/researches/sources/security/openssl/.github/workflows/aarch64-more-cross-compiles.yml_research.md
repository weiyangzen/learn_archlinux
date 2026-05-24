# Research: sources/security/openssl/.github/workflows/aarch64-more-cross-compiles.yml

Source group: `group-026785-4585a6b3bffb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/.github/workflows/aarch64-more-cross-compiles.yml`
- **Purpose:** Targeted AArch64 extension CI that exercises specific ARMv8/ARMv9 crypto capability combinations beyond generic cross-compile coverage.
- **Important symbols/config:** Heavy matrix on `qemucpu`, `opensslcapsname=armcap`, `opensslcaps` bitmasks, and `capslabel`; conditional trigger logic tied to PR title/body tags (`aarch64`, `arm64`, `[aarch64 ci]`), push commit tags, schedule, and manual dispatch.
- **Dependencies:** Cross toolchains (`gcc-aarch64-linux-gnu`), arm64 libc cross headers, `qemu-user`, local `.github/workflows/make-test`, `util/opensslwrap.sh`.
- **Integration role:** Complements `cross-compiles.yml` by validating extension-specific dispatch paths (AES/PMULL/SHA3/SVE2) and artifacts named per capability label.
- **Risks:** Capability bitmask drift vs runtime detection semantics; QEMU feature-model mismatch; only EVP-focused tests on PRs may miss broader regressions.
- **Study notes:** The comments map each matrix row to source files/asm paths; this file is a practical index of AArch64 accelerated codepaths.

## `sources/security/openssl/.github/workflows/backport.yml`
- **Purpose:** Verifies that PRs labeled for release branches can be cherry-picked and built/tested on those branch lines.
- **Important symbols/config:** Matrix over `release.branch` + optional `cppflags` (`-ansi` for older branches); branch gating via label-name contains checks.
- **Dependencies:** Full git history (`fetch-depth: 0`), local release branches named `openssl-<branch>`, standard build/test toolchain.
- **Integration role:** Automates backport feasibility before merge decisions, reducing manual cherry-pick surprises.
- **Risks:** Label-based execution can silently skip checks if labels are missing/mistyped; `git cherry-pick` conflict handling is hard-fail.
- **Study notes:** Uses PR commit count to derive pick range (`REFSTART..REFEND`), so unusual history rewrites could affect range correctness.

## `sources/security/openssl/.github/workflows/check-news-changes.yml`
- **Purpose:** PR policy gate suggesting NEWS/CHANGES updates when changes appear user-visible/security-relevant.
- **Important symbols/config:** Env flags `NEED_NEWS_CHANGES`, `SKIP_NEWS_CHECK`, `FOUND_NEWS_CHANGES_ADDITION`; skip label `no_news_changes_needed`.
- **Dependencies:** GitHub CLI `gh`, git diff/log between base/head SHAs, `Configure --help` diff check.
- **Integration role:** Non-code governance control to improve release notes quality and API/change communication.
- **Risks:** Heuristic checks (branch name contains `feature`, `include/openssl` path match, commit log `CVE-`) can create false positives/negatives.
- **Study notes:** The final step intentionally fails (`exit 1`) to force human acknowledgment when suggested.

## `sources/security/openssl/.github/workflows/ci.yml`
- **Purpose:** Main broad CI matrix for PR/push covering correctness, portability, sanitizers, feature combinations, external integrations, and install modes.
- **Important symbols/config:** Global `OSSL_RUN_CI_TESTS=1`; many jobs toggle `enable/ no-*` configure flags; frequent use of `.github/workflows/make-test` and artifact upload.
- **Dependencies:** Extensive system deps (gcc/clang, podman, freebsd VM action, gems, rust toolchain, external test deps, BoringSSL/NSS sources).
- **Integration role:** Central confidence pipeline; other workflows are narrower (zoo, run-checker, fuzz, provider compatibility), while this is primary branch health signal.
- **Risks:** Very large matrix increases CI cost/time and intermittent failures; external ecosystem tests may fail for upstream/network reasons.
- **Study notes:** Out-of-readonly-source jobs are high-value for build-system robustness; external test jobs validate interoperability beyond unit tests.

## `sources/security/openssl/.github/workflows/compiler-zoo.yml`
- **Purpose:** Push-time compiler version sweep across multiple GCC and Clang generations.
- **Important symbols/config:** Matrix on compiler executable names; Clang path dynamically adds `apt.llvm.org` repo by version suffix parsing.
- **Dependencies:** Ubuntu package management, LLVM apt repo availability, fuzz corpora submodule, standard build/test toolchain.
- **Integration role:** Detects compiler-version-specific warnings, UB exposure, or build breaks not caught by default compilers.
- **Risks:** External apt repo availability and key/repo format changes can break setup; broad compiler span may surface noisy non-actionable warnings.
- **Study notes:** Clang job pins runner to Ubuntu 22.04 while GCC uses 24.04, so environment parity is intentionally not strict.

## `sources/security/openssl/.github/workflows/coveralls.yml`
- **Purpose:** Scheduled/manual code coverage generation and Coveralls upload for multiple maintained branches.
- **Important symbols/config:** Two-stage matrix generation (`define-matrix` then `fromJSON`), branch-specific `extra_config`, `--coverage` build.
- **Dependencies:** `lcov`, external-test prerequisites, Coveralls action token/check permissions, recursive submodules.
- **Integration role:** Tracks coverage trends across active release lines, not just master.
- **Risks:** Coverage comparability may vary across branch config differences; heavy external-test deps add instability.
- **Study notes:** Manual dispatch supports arbitrary branch and extra config, making this a flexible diagnostics workflow.

## `sources/security/openssl/.github/workflows/cross-compiles.yml`
- **Purpose:** General cross-architecture compile/test matrix across many non-native targets.
- **Important symbols/config:** Matrix fields (`arch/libs/target/fips/tests/qemucpu/opensslcaps/ppa`) and branch-event-dependent test scope.
- **Dependencies:** Cross GCC packages, optional PPA for DJGPP, `qemu-user`, make-test helper, fuzz corpus submodule.
- **Integration role:** Baseline architecture portability net; foundation that specialized AArch64/RISC-V workflows extend.
- **Risks:** QEMU runtime fidelity and per-target test skipping (`tests: none`) leave execution gaps; permissive apt flags may mask package hygiene issues.
- **Study notes:** Includes duplicate static/shared variants for some arches to increase code coverage despite runtime crashes.

## `sources/security/openssl/.github/workflows/ct-validation-daily.yml`
- **Purpose:** Daily constant-time validation for ML-KEM and ML-DSA tests via Valgrind secret-data tainting model.
- **Important symbols/config:** `enable-ct-validation`, `OSSL_VALGRIND_CT=yes`, targeted tests `test_internal_ml_kem test_internal_ml_dsa`.
- **Dependencies:** Valgrind on Ubuntu x86_64 and ARM64 runners, OpenSSL test harness wrappers (`util/wrap.pl`, `util/shlib_wrap.sh`).
- **Integration role:** Side-channel regression detection focused on post-quantum internals.
- **Risks:** Valgrind model catches dataflow-dependent branches/indexing but not all microarchitectural leaks; runner availability limits architecture scope.
- **Study notes:** Comments are unusually rich and effectively document threat model and mechanism.

## `sources/security/openssl/.github/workflows/deploy-docs-openssl-org.yml`
- **Purpose:** Triggers and monitors docs site deployment workflow in `openssl/openssl-docs` when manpage paths change on release/master branches.
- **Important symbols/config:** Branch/path filters; uses `gh workflow run` and `gh run watch` against external repo via `GH_REPO`.
- **Dependencies:** `gh` CLI, `OPENSSL_MACHINE_TOKEN` secret with cross-repo workflow permissions.
- **Integration role:** Couples code-doc updates to docs site publication pipeline.
- **Risks:** Cross-repo token or workflow-name drift breaks deployment; 3-second delay plus “latest run” query may race under concurrent triggers.
- **Study notes:** No checkout needed; it acts as a remote workflow orchestrator only.

## `sources/security/openssl/.github/workflows/fips-checksums.yml`
- **Purpose:** On PRs, compares FIPS checksum artifacts and ABI differences against base branch, then uploads status artifacts.
- **Important symbols/config:** Two jobs: `compute-checksums` and `compute-abidiff`; markers like `fips_changed`, `abi_changed`, `pr_num`.
- **Dependencies:** dual checkout (base and PR), `unifdef`, `abigail-tools` (`abidiff`), extra libs for full-featured build.
- **Integration role:** Produces machine-readable artifacts consumed by follow-up labeling workflow (`fips-label.yml`).
- **Risks:** Uses shell `&& ... || ...` patterns that may blur exact failure cause; ABI diff may flag benign deltas depending on headers/public type exposure.
- **Study notes:** “Pristine then patch” pattern is useful for deterministic base-vs-head comparison.

## `sources/security/openssl/.github/workflows/fips-label.yml`
- **Purpose:** Post-processes artifacts from `FIPS Check and ABIDIFF` and applies/removes PR labels for FIPS or ABI impact.
- **Important symbols/config:** Triggered by `workflow_run`; labels `severity: fips change` and `severity: ABI change`.
- **Dependencies:** `actions/github-script`, workflow artifact APIs, unzip, `GITHUB_TOKEN` with PR write scope.
- **Integration role:** Converts technical diff outputs into reviewer-visible triage metadata.
- **Risks:** Assumes artifacts exist and are named exactly; missing artifacts on partial failures can break flow; duplicate JS blocks increase maintenance burden.
- **Study notes:** Reads `pr_num` from artifact, decoupling this workflow from direct PR event context.

## `sources/security/openssl/.github/workflows/fuzz-checker.yml`
- **Purpose:** Push-time fuzz-build sanity checks across AFL and libFuzzer configurations.
- **Important symbols/config:** Matrix `fuzzy` entries with `config/libs/cc/linker/tests`; uses `AFL_MAP_SIZE` and sanitizer flags.
- **Dependencies:** `afl++` or `libfuzzer-18-dev`, clang toolchain, ASLR tuning, OpenSSL tests.
- **Integration role:** Ensures fuzzing build modes remain compiling and minimally testable.
- **Risks:** Limited runtime fuzzing here (mostly build + test); sanitizer/toolchain incompatibilities can cause flaky failures.
- **Study notes:** `libFuzzer+` variant intentionally combines many optional algorithms/features for broad instrumentation coverage.

## `sources/security/openssl/.github/workflows/interop-tests.yml`
- **Purpose:** Scheduled interop verification with GnuTLS/NSS and separate OpenSSH portability matrix.
- **Important symbols/config:** Fedora container + Red Hat interop suite (`tmt` tags), plus openssh-portable branch matrix.
- **Dependencies:** Heavy package/tool stack, cloned interop repo, RPM build tooling, OpenSSH CI scripts.
- **Integration role:** Validates real-world protocol compatibility against major external implementations.
- **Risks:** External repos/tools introduce churn and non-determinism; long runtime and container complexity increase operational fragility.
- **Study notes:** The RPM packaging path is part of test realism (system-level integration), not just source-level linking.

## `sources/security/openssl/.github/workflows/make-release.yml`
- **Purpose:** Tag-triggered release asset generation, signing, checksum creation, and GitHub release draft creation.
- **Important symbols/config:** Trigger on `openssl-*` tags; uses self-hosted `releaser`; `SIGNING_KEY_UID`, `GHE_TOKEN`, `GH_TOKEN`.
- **Dependencies:** Internal GitHub server checkout URL, `util/mktar.sh`, GPG key setup, OpenSSL API for release notes.
- **Integration role:** Automates official release packaging and metadata publication pipeline.
- **Risks:** Secret/key availability is critical; release notes API dependency can fail independently; prerelease detection relies on tag regex (`alpha|beta`).
- **Study notes:** Draft release (`-d`) suggests a final manual verification step before publish.

## `sources/security/openssl/.github/workflows/make-test`
- **Purpose:** Shared test runner wrapper that standardizes test execution and artifact collection across workflows.
- **Important symbols/config:** `OSSL_CI_ARTIFACTS_PATH`, `HARNESS_JOBS`, `LHASH_WORKERS`, preserves failing test exit code after artifact packaging.
- **Dependencies:** `make test`, `tar`, shell utilities, expected `test-runs` structure.
- **Integration role:** Reduces duplicated workflow logic and ensures consistent artifact naming/packaging.
- **Risks:** Captures only selected test-run subsets (`quic_multistream` currently), so useful debug data can still be missed.
- **Study notes:** Trap-based cleanup removes empty artifact directories, avoiding noisy uploads.

## `sources/security/openssl/.github/workflows/os-zoo.yml`
- **Purpose:** Scheduled/manual OS diversity testing across Linux distros, Alpine variants, macOS, Windows, and additional arch-specific runners.
- **Important symbols/config:** Multiple job families (`alpine`, `linux`, `macos`, `windows`, `linux-*`, `freebsd`), many guarded by `github.repository == 'openssl/openssl'`.
- **Dependencies:** Container ecosystems, cross-platform action for FreeBSD, Windows toolchain setup, podman i386 container.
- **Integration role:** Broad platform compatibility net complementary to compiler and feature-option matrices.
- **Risks:** Large environmental heterogeneity increases sporadic infra failures; distro package policy changes can break setup scripts.
- **Study notes:** Includes architecture-native runners (ppc64le/s390x/riscv64) that better reflect true runtime behavior than emulation.

## `sources/security/openssl/.github/workflows/oss-fuzz.yml`
- **Purpose:** Scheduled/manual CIFuzz job using OSS-Fuzz infra to build and run fuzzers with crash artifact upload.
- **Important symbols/config:** Conditional to restrict scheduled runs to canonical repo; `fuzz-seconds: 600`; uses upstream `google/oss-fuzz` actions.
- **Dependencies:** OSS-Fuzz project config for `openssl`, sufficient disk cleanup, upload-artifact on failure.
- **Integration role:** Continuous fuzz smoke/regression signal tied to OSS-Fuzz ecosystem.
- **Risks:** Uses `@master` action refs (supply-chain/reproducibility concern); 10-minute fuzz window is limited depth.
- **Study notes:** Initial disk cleanup step indicates runner space pressure is a known constraint.

## `sources/security/openssl/.github/workflows/perl-minimal-checker.yml`
- **Purpose:** Verifies Perl-side tooling compatibility with very old Perl/Test::More baselines.
- **Important symbols/config:** Builds Perl 5.10.1 and Test::More 0.96 from source; compiles every `.pm` with custom `@INC` includes.
- **Dependencies:** CPAN tarballs, build toolchain, `sed`, OpenSSL build first (for generated Perl modules/context).
- **Integration role:** Guards legacy Perl compatibility expectations for build scripts and helper modules.
- **Risks:** Fetching old tarballs at runtime is fragile; compile-only checks may miss runtime behavior issues.
- **Study notes:** `sed -n '/@INC/{p; q1}'` pattern treats missing-module complaints as failure signal.

## `sources/security/openssl/.github/workflows/prov-compat-label.yml`
- **Purpose:** PR-only provider compatibility suite (gated by `extended tests` label) across released and active branches.
- **Important symbols/config:** Jobs `fips-releases`, `development-branches`, `cross-testing`; mixes tarball-built trees and PR tree.
- **Dependencies:** Downloaded release tarballs, matrix artifact passing, locale setup, full build/test tooling.
- **Integration role:** Early PR-specific validation that provider binaries/configs remain interoperable across branch boundaries.
- **Risks:** Very expensive matrix; label gating means easy to skip unintentionally; artifact naming consistency is critical.
- **Study notes:** `early_exit` skips cross-tests for branches explicitly modified by PR labels (`branch: X`) to avoid redundant failure noise.

## `sources/security/openssl/.github/workflows/provider-compatibility.yml`
- **Purpose:** Scheduled/manual canonical provider compatibility cross-version test (non-PR counterpart of label-gated workflow).
- **Important symbols/config:** Similar tri-job architecture; cross-testing matrix includes all branch pairings and releases.
- **Dependencies:** Same as PR variant plus canonical repo check.
- **Integration role:** Long-horizon regression guard ensuring provider ABI/runtime compatibility across supported version graph.
- **Risks:** Cartesian cross-testing grows quickly; false negatives possible when environment/tooling changes unrelated to providers.
- **Study notes:** Explicit rationale notes why PR-triggering is avoided here (tests would otherwise run on branch tips, not PR code).

## `sources/security/openssl/.github/workflows/riscv-more-cross-compiles.yml`
- **Purpose:** Specialized RISC-V extension matrix to validate capability-detection and optimized codepath coverage.
- **Important symbols/config:** Rich `qemucpu` extension strings, `OPENSSL_riscvcap` overrides, optional `capscheck` grep assertions for hwprobe path.
- **Dependencies:** RISC-V cross toolchain, QEMU user emulation, make-test helper, CPU info via `openssl info -cpusettings`.
- **Integration role:** Deep complements generic cross-compiles by targeting scalar/vector crypto permutations and hwprobe behavior.
- **Risks:** QEMU version limitations (explicitly documented for Zvk reporting) can mask/skip expected capability detection.
- **Study notes:** Comments document which source files each matrix scenario intends to exercise; useful map for RISC-V acceleration validation.

## `sources/security/openssl/.github/workflows/run-checker-ci.yml`
- **Purpose:** PR/push run-checker matrix over major feature-disable and protocol-disable options.
- **Important symbols/config:** Matrix `opt` includes many `no-*` and a few enable/compile-def variants; includes platform symbol check script.
- **Dependencies:** Clang, fuzz corpus submodule, `util/checkplatformsyms.pl`, Unix symbol baseline file.
- **Integration role:** Fast-ish option-combination regression detector for compile/test and exported symbol hygiene.
- **Risks:** Matrix breadth still partial; each single-option run may miss interaction bugs between disabled features.
- **Study notes:** Symbol usage check adds API/linkage discipline beyond mere compile success.

## `sources/security/openssl/.github/workflows/run-checker-daily.yml`
- **Purpose:** Daily exhaustive option sweep, plus targeted jobs for SCTP, dynamic compression backends, allocfail, and sanitizer combos.
- **Important symbols/config:** Huge `opt` matrix with many `no-*`, `enable-*`, and `-D...` toggles; conditional SCTP flow with kernel auth check.
- **Dependencies:** Many optional system libs (`brotli`, `zstd`, `sctp`), sanitizer-friendly ASLR tuning, fuzz corpus.
- **Integration role:** Broadest configuration-space exploration to catch rarely used-option regressions.
- **Risks:** Very high runtime/cost and flakiness potential; some tests intentionally `continue-on-error` (`test_memfail`) reducing strictness.
- **Study notes:** Contains commented-out options requiring extra setup, showing deliberate scope control.

## `sources/security/openssl/.github/workflows/run-checker-merge.yml`
- **Purpose:** Push-time option matrix on merge path, plus jitterentropy integration and TSAN atomic-fallback scenario.
- **Important symbols/config:** Matrix `opt` includes security/perf toggles and sanitizer combinations; dedicated `jitter` and `threads_sanitizer_atomic_fallback` jobs.
- **Dependencies:** External jitterentropy repo build, fuzz corpus, clang TSAN, ASLR adjustment.
- **Integration role:** Mid-depth post-merge safety net focused on configurations not fully covered in PR run-checker.
- **Risks:** External jitter repo availability; sanitizer jobs prone to environment-specific noise.
- **Study notes:** `-DBROKEN_CLANG_ATOMICS` case is a targeted regression check for fallback paths.

## `sources/security/openssl/.github/workflows/run_quic_interop.yml`
- **Purpose:** Builds/pushes QUIC interop containers and runs matrix interop tests as OpenSSL client/server.
- **Important symbols/config:** `only_interop` input toggles container rebuild stage; dual matrices over tests and peer implementations; anchored step reuse (`&client_steps`, `&server_steps`).
- **Dependencies:** Docker/Compose setup actions, `quic-interop-runner`, `jq`, tshark, Quay credentials, optional msquic container patch/build.
- **Integration role:** End-to-end QUIC ecosystem compatibility validation beyond internal tests.
- **Risks:** Large matrix and external infra/image churn; mutable `main/latest` sources can reduce reproducibility.
- **Study notes:** Injects OpenSSL and msquic-openssl implementations dynamically into interop runner config.

## `sources/security/openssl/.github/workflows/static-analysis-on-prem.yml`
- **Purpose:** Scheduled/manual Coverity analysis using on-prem/server-side defect commit path.
- **Important symbols/config:** Containerized Coverity tool image, secrets for license and auth key, `cov-build`/`cov-analyze`/`cov-commit-defects`.
- **Dependencies:** Private Coverity server endpoint, valid secrets, configured stream `OpenSSL`.
- **Integration role:** Enterprise/static-analysis pipeline likely complementing public scan workflow.
- **Risks:** Secret leakage sensitivity, private infra availability, container version staleness.
- **Study notes:** Analysis runs in a prebuilt CI image (`quay.io/openssl-ci/coverity-analysis:2024.3.1`) for toolchain consistency.

## `sources/security/openssl/.github/workflows/static-analysis.yml`
- **Purpose:** Public Coverity Scan upload workflow.
- **Important symbols/config:** Downloads Coverity tool via token, builds `cov-int`, uploads tarball with date+commit metadata.
- **Dependencies:** `COVERITY_TOKEN`, network access to `scan.coverity.com`, standard build toolchain.
- **Integration role:** External static-analysis visibility and defect tracking channel.
- **Risks:** Token/API downtime or rate limits can fail uploads; configuration overlaps with on-prem workflow may cause duplicated maintenance burden.
- **Study notes:** Description uses current git branch in upload metadata for scan-side context.

## `sources/security/openssl/.github/workflows/style-checks.yml`
- **Purpose:** PR coding-style validation limited to changed files via pre-commit hooks.
- **Important symbols/config:** Uses `gh pr view ... --json files` to populate `CHANGED_FILES`; passes to `pre-commit/action`.
- **Dependencies:** Python setup, pre-commit config in repo, GitHub CLI availability.
- **Integration role:** Lightweight style guard that minimizes full-repo lint cost.
- **Risks:** Filename list in env var can be brittle with spaces/newlines; no explicit permissions block means defaults may vary.
- **Study notes:** Scope-limiting to changed files improves speed but can miss repo-wide style drift from shared/generated artifacts.

## `sources/security/openssl/.github/workflows/valgrind-daily.yml`
- **Purpose:** Daily check that valgrind suppression file remains sufficient (no new unsuppressed leaks/issues).
- **Important symbols/config:** Fetches external parser script with pinned SHA-256, runs tests with `OSSL_USE_VALGRIND=yes`, scans `valgrind.log.*`.
- **Dependencies:** Valgrind package, network fetch of parser script, OpenSSL build/test.
- **Integration role:** Memory tooling maintenance guard; prevents suppression debt from growing silently.
- **Risks:** External script URL availability; parser behavior changes if upstream tag is replaced (mitigated by checksum).
- **Study notes:** Explicitly excludes two QUIC tests due to timeout under Valgrind.

## `sources/security/openssl/.github/workflows/windows.yml`
- **Purpose:** Comprehensive Windows CI across MSVC shared/plain/minimal builds, Cygwin, MinGW, and MSYS2.
- **Important symbols/config:** Multi-job platform matrices, `vcvars` bootstrapping, `-DOSSL_WINCTX=openssl`, symbol checks via Windows baseline list, registry key setup for OPENSSLDIR/MODULESDIR.
- **Dependencies:** Chocolatey (`nasm`, `jom`), Visual Studio toolchain, Sysinternals Coreinfo download, Cygwin installer, MinGW/MSYS2 toolchains.
- **Integration role:** Primary Windows platform correctness and compatibility coverage.
- **Risks:** Windows package ecosystem volatility and path quirks; some test suites intentionally disabled (Cygwin/MSYS2) reduce validation depth.
- **Study notes:** Separate jobs test both shared DLL symbol policies and alternative build ecosystems (MSVC vs GNU-like toolchains).

## `sources/security/openssl/.github/workflows/windows_comp.yml`
- **Purpose:** Focused Windows CI for compression backends (`zstd`, `brotli`) when relevant code/workflow paths change.
- **Important symbols/config:** Path-based triggers, vcpkg installs, explicit `--with-*-include/lib` configure wiring, test exclusions (`-test_fuzz* -test_fipsload`).
- **Dependencies:** vcpkg packages, MSVC/nasm/jom toolchain, registry key setup similar to main Windows workflow.
- **Integration role:** Targeted guard for optional compression integration on Windows, complementing broader Windows CI.
- **Risks:** vcpkg package/version churn can break builds; push trigger on `**.c` may run frequently and expensively.
- **Study notes:** Trigger narrowing for PRs (`crypto/comp/*.c` or workflow file) indicates intent to keep this specialized and signal-rich.

