# Research: sources/base-system/zstd/CODE_OF_CONDUCT.md

Source group: `group-009517-e2908e5ba7fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/.buckconfig`
- Purpose: Buck build configuration for C/C++ and test wiring.
- Important symbols/configuration: `XXH_NAMESPACE=ZSTD_`, `ZSTD_LEGACY_SUPPORT=4`, strict warning set in `cflags`, C++11 in `cxxflags`, `gtest_dep=//contrib/pzstd:gtest`, `httpserver.port=0`.
- Dependencies: Buck toolchain, internal `contrib/pzstd` gtest target.
- Integration role: Defines Buck-specific compile behavior, especially legacy-format support and warning policy.
- Risks: `ZSTD_LEGACY_SUPPORT=4` may diverge from newer defaults (changelog says legacy now defaults off in newer builds).
- Study notes: Compare Buck macros with Make/CMake defaults to avoid inconsistent legacy decoding behavior.

## `sources/base-system/zstd/.buckversion`
- Purpose: Pins Buck revision for reproducible Buck builds.
- Important symbols/configuration: Single commit hash `c8dec2e8...`.
- Dependencies: Exact Buck binary/version expected by repo.
- Integration role: Keeps Buck behavior stable across contributors/CI using Buck.
- Risks: Old pin can break on newer environments or miss modern Buck features.
- Study notes: Verify if this hash still matches active Buck usage in CI.

## `sources/base-system/zstd/.cirrus.yml`
- Purpose: Cirrus CI job for FreeBSD validation.
- Important symbols/configuration: FreeBSD image `freebsd-15-0-amd64-zfs`, installs `gmake coreutils`, runs `MOREFLAGS="-Werror" gmake -j all` and `gmake check`.
- Dependencies: Cirrus CI, FreeBSD package manager, GNU make.
- Integration role: Ensures build/test health on FreeBSD target outside GitHub Actions.
- Risks: Only one FreeBSD image; OS/package drift can cause non-code failures.
- Study notes: Cross-reference with `TESTING.md` “third-party CI” expectations.

## `sources/base-system/zstd/.git`
- Purpose: Marks this directory as a git submodule worktree pointer.
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/base-system/zstd`.
- Dependencies: Parent repository’s submodule metadata.
- Integration role: Connects this checkout to parent repo’s submodule management.
- Risks: Broken/unsynced submodule metadata causes detached or unusable repo state.
- Study notes: In automation, treat zstd as submodule-scoped repo, not standalone clone.

## `sources/base-system/zstd/.gitattributes`
- Purpose: Normalizes line endings and flags binary assets.
- Important symbols/configuration: Default `* text eol=lf`; explicit CRLF for Visual Studio and batch files; binary for `.png`, `.odt`, `.suo`.
- Dependencies: Git attribute processing.
- Integration role: Prevents cross-platform newline churn and corruption of binary files.
- Risks: Misclassification can cause accidental EOL rewrites in generated/project files.
- Study notes: Consistent with mixed Windows/POSIX build tooling in repo.

## `sources/base-system/zstd/.gitignore`
- Purpose: Ignores build outputs, test artifacts, IDE files, and local performance outputs.
- Important symbols/configuration: Ignores binaries (`zstd`, `zstdmt`), build dirs (`cmakebuild`, `buck-out`, `build-*`), test outputs (`*.zst`, `tmp*`), editor metadata.
- Dependencies: Git ignore matching.
- Integration role: Keeps VCS clean across many build systems (Make/CMake/Buck/Meson/VS).
- Risks: Broad patterns could hide useful artifacts during debugging.
- Study notes: Covers many toolchains, matching repo’s portability strategy.

## `sources/base-system/zstd/CHANGELOG`
- Purpose: Historical release ledger of API/build/perf/bug/security-relevant changes.
- Important symbols/configuration: Latest listed `v1.6.0 (Dec 2025)` notes legacy support default disabled and `ZSTD_LEGACY_SUPPORT` defaulting to `0` in Make/CMake.
- Dependencies: None at runtime; key for upgrade analysis.
- Integration role: Source of truth for compatibility expectations and behavioral shifts.
- Risks: Long history is easy to skim incorrectly; old docs/build files may lag new defaults.
- Study notes: For any regression, map behavior to version-era changes first (especially legacy mode and multithreading defaults).

## `sources/base-system/zstd/CMakeLists.txt`
- Purpose: Thin root CMake entrypoint forwarding to `build/cmake`.
- Important symbols/configuration: `cmake_minimum_required(3.10)`, `project(... LANGUAGES NONE)`, hard fail on in-source builds, `add_subdirectory(build/cmake)`.
- Dependencies: CMake, downstream `build/cmake` scripts.
- Integration role: Improves ergonomics (`cmake -S .`) while keeping canonical logic in `build/cmake`.
- Risks: Any policy/options expected at root must be handled in subdirectory, not here.
- Study notes: Treat root file as wrapper only; real knobs live under `build/cmake`.

## `sources/base-system/zstd/CODE_OF_CONDUCT.md`
- Purpose: Community behavior policy pointer.
- Important symbols/configuration: Links to Meta/Facebook Code of Conduct page.
- Dependencies: External hosted policy URL.
- Integration role: Governance requirement for contribution workflows.
- Risks: External URL changes could break reference.
- Study notes: Not technical, but relevant for contributor onboarding compliance.

## `sources/base-system/zstd/CONTRIBUTING.md`
- Purpose: Contribution process, branch model, CI/static-analysis expectations, coding style and architecture rules.
- Important symbols/configuration: Contributions target `dev`; `make check`, `make test`, `make staticAnalyze`; strict C90 in `lib/` and `programs/`; dependency hierarchy (`lib/common` base, no `compress`↔`decompress` coupling).
- Dependencies: GitHub PR workflow, CI providers, clang `scan-build`.
- Integration role: Defines how changes are validated and what architectural constraints are non-negotiable.
- Risks: Process is extensive; easy to violate layering/style constraints without reading carefully.
- Study notes: High-value doc for understanding why zstd code emphasizes portability, low deps, and small stack usage.

## `sources/base-system/zstd/COPYING`
- Purpose: GPLv2 license text (one side of dual licensing).
- Important symbols/configuration: Standard GPLv2 terms, redistribution/modification conditions, warranty disclaimer.
- Dependencies: Legal compliance process.
- Integration role: Enables GPLv2 distribution option alongside BSD.
- Risks: License selection/compliance mistakes in downstream redistribution.
- Study notes: Read with `LICENSE` and headers to understand “BSD OR GPLv2” choice.

## `sources/base-system/zstd/LICENSE`
- Purpose: BSD-style license text (other side of dual licensing).
- Important symbols/configuration: 3-clause-like redistribution conditions, non-endorsement, warranty disclaimer.
- Dependencies: Legal compliance process.
- Integration role: Permissive licensing path for consumers who avoid GPL obligations.
- Risks: Downstream packaging must preserve notices/disclaimers.
- Study notes: Dual-license model is explicitly “choose one.”

## `sources/base-system/zstd/Makefile`
- Purpose: Primary/original build and test orchestrator across library, CLI, tests, contrib, install, cross-arch, sanitizers.
- Important symbols/configuration: Core dirs (`programs`, `lib`, `tests`, `contrib`), default targets (`lib-release`, `zstd-release`), major targets (`check`, `test`, `contrib`, `cmakebuild`, `mesonbuild`, sanitizer targets), OS-conditional install/test blocks.
- Dependencies: GNU make ecosystem, compilers, optional qemu/cross toolchains, CMake/Meson/Ninja, scan-build, package managers.
- Integration role: Canonical build behavior that other systems try to mirror.
- Risks: Very large conditional logic can drift vs CMake/Meson; host-specific branches (`MSYS`, POSIX, install OS list) can hide platform regressions.
- Study notes: Start with `list`, `check`, `test`; use this file to trace CI target intent and supported portability matrix.

## `sources/base-system/zstd/Package.swift`
- Purpose: Swift Package Manager wrapper to expose `libzstd` as a C target.
- Important symbols/configuration: Product `libzstd`; target path `lib` with sources `common/compress/decompress/dictBuilder`; platform mins (macOS 10.10, iOS/tvOS 9); C standard `gnu11`, C++ `gnucxx14`.
- Dependencies: SwiftPM toolchain, Apple platform support.
- Integration role: Enables Swift ecosystem consumption without CMake/Make.
- Risks: Build macro parity may differ from main build systems (feature mismatches possible).
- Study notes: Check compile definitions if behavior differs from Make/CMake defaults.

## `sources/base-system/zstd/README.md`
- Purpose: Project overview, performance claims, usage/build/testing entrypoints, ecosystem integration.
- Important symbols/configuration: Describes dual license, format RFC8878, benchmark context, dictionary workflow commands, build system guidance favoring `make`, CMake forwarding note.
- Dependencies: External links (RFC, CI badges, docs, package managers).
- Integration role: Primary onboarding doc for users and contributors.
- Risks: Benchmark data is environment/version specific (examples mention 1.5.7 and fixed hardware).
- Study notes: Treat as high-level map; defer exact behavior to Makefile/docs for current branch.

## `sources/base-system/zstd/SECURITY.md`
- Purpose: Security disclosure policy.
- Important symbols/configuration: Requests private reporting via Meta Bug Bounty; warns against public issues/PRs for vulns; optional pre-disclosure notifications for high-profile users.
- Dependencies: Meta security triage process.
- Integration role: Defines responsible disclosure channel and maintainer communication flow.
- Risks: Public filing of vulnerabilities bypasses policy and increases exposure.
- Study notes: Relevant for incident response runbooks in downstream forks.

## `sources/base-system/zstd/TESTING.md`
- Purpose: CI testing taxonomy (short/medium/long) and what each tier covers.
- Important symbols/configuration: Short tests on CircleCI; medium/long on TravisCI; sanitizer coverage (ASan/UBSan/MSan/TSan), cross-arch runs, legacy-mode-off and install validation in long tests.
- Dependencies: CI infrastructure and architecture emulation/toolchains.
- Integration role: Explains confidence layers behind branch policies (`dev` vs `release` cadence).
- Risks: CI-provider details can age; real pipelines may move while doc lags.
- Study notes: Use as intent/spec, then confirm with active CI config files for current execution truth.

