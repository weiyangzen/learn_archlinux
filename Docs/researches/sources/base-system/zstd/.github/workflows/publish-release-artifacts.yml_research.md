# Research: sources/base-system/zstd/.github/workflows/publish-release-artifacts.yml

Source group: `group-009520-d0e151ea3b5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/.github/workflows/android-ndk-build.yml`
- **Purpose:** Validate Android cross-compilation for zstd using both Makefile and CMake paths.
- **Important symbols/configuration:**  
  `on.pull_request` for `dev/release/actionsTest`; `on.push` for `actionsTest` and `*ndk*`; fixed NDK version `27.0.12077973`; toolchain vars `CC=aarch64-linux-android21-clang`, `AR/RANLIB/STRIP=llvm-*`; CMake uses `android.toolchain.cmake`, `ANDROID_ABI=arm64-v8a`, `ANDROID_PLATFORM=android-21`.
- **Dependencies:** `actions/checkout`, `actions/setup-java` (JDK 17), `android-actions/setup-android`, `sdkmanager`, Android NDK, `cmake`, `make`.
- **Integration role:** Android-specific CI lane to catch mobile toolchain regressions outside normal host builds.
- **Risks:** No test execution (build-only); NDK version pin can age; branch glob `*ndk*` may trigger unexpectedly.
- **Study notes:** Good dual-path coverage (Make + CMake) confirms both build systems stay Android-compatible.

## FILE: `sources/base-system/zstd/.github/workflows/cmake-tests.yml`
- **Purpose:** Comprehensive CMake compatibility coverage across generators, OSes, and edge cases.
- **Important symbols/configuration:**  
  Concurrency `cmake-${{ github.ref }}` with cancel-in-progress; env timeouts `QUICK_TEST_TIME`, `STANDARD_TEST_TIME`; shared flags `COMMON_CMAKE_FLAGS`; major jobs: root CMake build, make-wrapper CMake build, path-with-spaces matrix, broad Windows matrix (MSVC/MinGW/ClangCL), macOS ARM64.
- **Dependencies:** CMake/CTest, apt `liblzma-dev`, MSVC setup action, Windows toolchains/runners.
- **Integration role:** Primary PR gate for CMake build/test/install behavior and platform portability.
- **Risks:** Large matrix cost/flakiness (especially Windows variants); some matrix entries intentionally vary flags to reproduce bugs, so failures may be nuanced.
- **Study notes:** The “spaces in source path” job is a valuable packaging/install robustness check often missed in CI.

## FILE: `sources/base-system/zstd/.github/workflows/commit.yml`
- **Purpose:** Legacy-style “commit” test suite for dev branch pushes/PRs with short and regression-focused checks.
- **Important symbols/configuration:**  
  Jobs `short-tests-0`, `short-tests-1`, `regression-test`; heavy `make clean` between targets; cross-arch build targets (ppc/arm/aarch64); regression CSV diff against committed baseline.
- **Dependencies:** Ubuntu packages (including cross-compilers), cache/upload-artifact actions, docker service image `fbopensource/zstd-circleci-primary:0.0.1`.
- **Integration role:** Fast-ish validation of compiler standards, cross-target builds, and regression data drift.
- **Risks:** Cache key uses CircleCI-style checksum syntax in plain YAML string (likely ineffective as intended); mixed action pinning style (`@v6.0.2`, `@v5`) reduces strict reproducibility.
- **Study notes:** Echo text still references CircleCI artifacts, indicating migration residue worth auditing.

## FILE: `sources/base-system/zstd/.github/workflows/dev-long-tests.yml`
- **Purpose:** Extended-duration stress/sanitizer/fuzz/portability tests for PRs.
- **Important symbols/configuration:**  
  Concurrency `long-${{ github.ref }}`; many sanitizer lanes (`asan/ubsan/tsan/msan`), 32-bit builds, QEMU/ARM emulation, OSS-Fuzz CIFuzz matrix (`address/undefined/memory`), MinGW long fuzz lane.
- **Dependencies:** Clang/GCC toolchains, libc multilib, valgrind, QEMU, MSYS2, OSS-Fuzz GitHub actions.
- **Integration role:** Deep correctness and undefined-behavior detection beyond short PR checks.
- **Risks:** Runtime and flake risk is inherently high; external repo/package setup steps can break; CIFuzz actions use `@master` (less deterministic/supply-chain risk).
- **Study notes:** Comments document known CI/platform constraints (e.g., disabled clang asan+ubsan fuzz32), useful for triage context.

## FILE: `sources/base-system/zstd/.github/workflows/dev-short-tests.yml`
- **Purpose:** Broad but quicker compatibility/build/test matrix for day-to-day PR validation.
- **Important symbols/configuration:**  
  Concurrency `fast-${{ github.ref }}`; covers kernel contrib, standards compatibility (c89/c99/gnu90/c++), Meson/CMake/MSBuild ecosystems, cross-compilation (MinGW/QEMU/musl), feature toggles (`HAVE_*`, `ZSTD_LIB_MINIFY`, `DYNAMIC_BMI2`), size budgets, pkg-config installability.
- **Dependencies:** Extensive apt/MSYS2/Cygwin toolchains; Meson/Ninja; Intel SDE; Intel oneAPI (`icx`) repository.
- **Integration role:** Main high-surface PR shield for portability, build-system diversity, and binary-quality constraints.
- **Risks:** Very large matrix despite “short” label; multiple external downloads/repos increase fragility and trust surface.
- **Study notes:** Strong coverage of “integration contracts” (install, pkg-config, runtime tests), not just compile success.

## FILE: `sources/base-system/zstd/.github/workflows/nightly.yml`
- **Purpose:** Scheduled daily/nightly baseline regression run plus branch-triggered execution.
- **Important symbols/configuration:**  
  Schedule `0 0 * * *`; push triggers on `release/dev/*nightly*`; active job only runs `programs zstd` build + regression tests.
- **Dependencies:** Ubuntu, `libcurl4-openssl-dev`, standard make targets.
- **Integration role:** Continuous background signal separate from PR workflows.
- **Risks:** Most longer checks are commented out, so effective nightly coverage is narrow.
- **Study notes:** Useful as a stable smoke/regression monitor; not a replacement for long sanitizer/fuzz suites.

## FILE: `sources/base-system/zstd/.github/workflows/publish-release-artifacts.yml`
- **Purpose:** Build and publish release source artifacts on GitHub Release publish events.
- **Important symbols/configuration:**  
  Requires tag refs; derives `VERSION` by stripping leading `v` for `vX.Y.Z`; outputs `.tar.zst` and `.tar.gz` plus `.sha256`; optional detached GPG signatures via `RELEASE_SIGNING_KEY` secrets.
- **Dependencies:** `git archive`, `zstd`, `gzip`, `sha256sum`, `gpg`, publish action `skx/github-action-publish-binaries`.
- **Integration role:** Official source artifact production/distribution pipeline.
- **Risks:** Non-`vX.Y.Z` tags fall back to full tag naming (intentional but can surprise); signing is conditional, so secret absence yields unsigned artifacts.
- **Study notes:** Backward-compat naming logic is explicit and release-consumer-oriented.

## FILE: `sources/base-system/zstd/.github/workflows/release_check.yml`
- **Purpose:** Enforce that generated release docs/manpages are committed before release branch merge/push.
- **Important symbols/configuration:**  
  Two jobs: `verify-manual` (`make manual` + file compare) and `verify-man-pages` (installs `ronn`, regenerates `zstd.1/zstdgrep.1/zstdless.1`, compares).
- **Dependencies:** `make`, Ruby/RubyGems, `ronn`.
- **Integration role:** Release hygiene gate for documentation parity.
- **Risks:** Tooling version drift (`gem install ronn` unpinned) may produce formatting changes unrelated to source edits.
- **Study notes:** Direct `cmp` checks make failure reasons crisp and actionable for release prep.

## FILE: `sources/base-system/zstd/.github/workflows/scorecards.yml`
- **Purpose:** OSSF Scorecards security posture analysis with SARIF upload.
- **Important symbols/configuration:**  
  Triggers: `branch_protection_rule`, weekly cron, push to `dev`; job gated to `github.repository == 'facebook/zstd'`; uploads SARIF artifact and code-scanning results.
- **Dependencies:** `ossf/scorecard-action`, `actions/upload-artifact`, `github/codeql-action/upload-sarif`.
- **Integration role:** Supply-chain/security governance signal integrated into GitHub security dashboards.
- **Risks:** Security signal quality depends on token/repo visibility configuration; scheduled checks are periodic, not per-PR.
- **Study notes:** Uses least-privilege defaults and elevates only required permissions for security-events and OIDC.

## FILE: `sources/base-system/zstd/.github/workflows/windows-artifacts.yml`
- **Purpose:** Build, package, and publish Windows artifacts (Win32/Win64 via MSYS2 and ARM64 via CMake/VS).
- **Important symbols/configuration:**  
  Matrix selects shell/toolchain (`msys2` vs `pwsh/cmake`); runner switches to `windows-11-arm` for ARM64; builds static-linked zlib/lz4 for MSYS2 path; packages with `build_package.bat`; uploads CI artifacts and release assets (`gh release upload --clobber`).
- **Dependencies:** MSYS2 setup action, VS/CMake toolchain, external clones of `madler/zlib` and `lz4/lz4`, `7z`/`Compress-Archive`, GitHub CLI.
- **Integration role:** Produces distributable Windows binaries for validation and release distribution.
- **Risks:** Runtime cloning external deps introduces network/supply-chain variability; multi-shell path handling is brittle; `--clobber` can overwrite existing release files.
- **Study notes:** Explicitly harmonizes `xxhash` between zstd and lz4, indicating careful ABI/runtime consistency concerns.

