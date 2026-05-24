# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0

Source group: `group-035198-5f57086f80cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/.golangci.yml`
- **Purpose:** Lint/format policy for the vendored `filepath-securejoin` module.
- **Important symbols/config:** `version: "2"`, `run.build-tags: [libpathrs]`; broad linter set enabled (`errcheck`, `staticcheck`, `govet`, `revive`, `testifylint`, etc.); formatter set is `gofumpt` + `goimports` with local prefix `github.com/cyphar/filepath-securejoin`.
- **Dependencies:** Depends on golangci-lint ecosystem and optional `libpathrs` build-tag code paths being analyzable.
- **Integration role:** Signals upstream quality gates; useful when updating vendor or validating local patches against upstream style.
- **Risks:** Local project lint settings may differ; running with/without `libpathrs` tag can hide/expose issues.
- **Study notes:** If patching vendored code, run lint with `libpathrs` tag to match upstream intent.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/CHANGELOG.md`
- **Purpose:** Release history and behavior/security evolution for this library.
- **Important symbols/config:** Current line points to `0.6.1` (2025-11-19). Major transitions: legacy wrappers removed in `0.6.0`; `pathrs-lite` split/licensing change in `0.5.0`; repeated focus on `openat2`, seccomp fallback behavior, fd leak fix, `EAGAIN` retry semantics.
- **Dependencies:** Linux kernel features (`openat2`, `fsopen`, `open_tree`, `statx` variants), Go version compatibility shifts.
- **Integration role:** Critical for assessing upgrade risk in Podman vendor bumps (API breaks, semantic changes, security hardening).
- **Risks:** Legacy API remains conceptually unsafe; kernel/version-dependent behavior can differ at runtime.
- **Study notes:** Correlate Podman call sites with removed/deprecated APIs and with retry/error-handling changes (`EAGAIN`, fallback paths).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/COPYING.md`
- **Purpose:** Human-readable map of mixed licensing across files.
- **Important symbols/config:** SPDX expression `BSD-3-Clause AND MPL-2.0`; explicit statement that per-file headers are authoritative; BSD-covered file patterns vs “all others MPL-2.0”.
- **Dependencies:** Refers to `LICENSE.BSD`, `LICENSE.MPL-2.0`, and Go issue `go.dev/issue/75067`.
- **Integration role:** Compliance guidance for redistribution of vendored code.
- **Risks:** Misclassifying files if relying only on top-level docs instead of per-file SPDX headers.
- **Study notes:** For compliance automation, parse file headers first, then use `COPYING.md` as fallback context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/LICENSE.BSD`
- **Purpose:** Full BSD-3-Clause license text used by BSD-tagged subset of files.
- **Important symbols/config:** Standard 3-clause conditions and warranty disclaimer.
- **Dependencies:** None (legal text).
- **Integration role:** Required license artifact for vendored distribution.
- **Risks:** Omitting attribution/terms in downstream packaging.
- **Study notes:** Match this with BSD-labeled files listed in `COPYING.md`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0`
- **Purpose:** Full Mozilla Public License 2.0 text for MPL-covered files.
- **Important symbols/config:** File-level copyleft obligations, source availability terms for covered modifications.
- **Dependencies:** None (legal text).
- **Integration role:** Governs most modern/pathrs-derived code in this vendor tree.
- **Risks:** Downstream modifications to MPL files trigger MPL distribution obligations.
- **Study notes:** Track which patched files are MPL-covered before shipping custom builds.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/README.md`
- **Purpose:** High-level API guidance, threat model, migration advice.
- **Important symbols/config:** Distinguishes unsafe legacy `SecureJoin` API from safer Linux-only “new API” (`OpenInRoot`, `OpenatInRoot`, `Reopen`, `MkdirAll`, `MkdirAllHandle`); emphasizes `O_PATH` handle semantics and recommends `libpathrs`.
- **Dependencies:** Linux syscalls/features (`openat2`, `fsopen`, `open_tree`), Go package consumers.
- **Integration role:** Primary operational doc for maintainers choosing which API surface to call.
- **Risks:** Using legacy string-returning API in security-sensitive flows remains TOCTOU-prone.
- **Study notes:** Verify Podman code paths prefer modern handle-based APIs where possible.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/VERSION`
- **Purpose:** Module version marker.
- **Important symbols/config:** `0.6.1`.
- **Dependencies:** Ties to changelog entry and expected API/behavior set.
- **Integration role:** Quick provenance/version check for vendor audits.
- **Risks:** Drift between `VERSION`, actual code, and lockfile/vendor metadata during partial updates.
- **Study notes:** Confirm Podman’s vendor metadata and go module graph align with `0.6.1`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/codecov.yml`
- **Purpose:** Coverage reporting policy for upstream CI.
- **Important symbols/config:** Project target `85%`; patch status informational (`target: auto`); comments on `main`; coverage range `60..100`; GitHub annotations disabled.
- **Dependencies:** Codecov + GitHub integration.
- **Integration role:** Non-runtime, but indicates upstream quality baseline and CI expectations.
- **Risks:** Informational patch coverage may allow low-coverage changes if not paired with stricter local gates.
- **Study notes:** Useful only if mirroring upstream CI posture for vendor patch maintenance.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/doc.go`
- **Purpose:** Package-level canonical docs for `securejoin`.
- **Important symbols/config:** Explicitly marks legacy API as race-unsafe; positions `pathrs-lite` as modern API and `libpathrs` as long-term target; references `os.Root` but notes semantic mismatch with container runtime needs.
- **Dependencies:** Documentation links to `pathrs-lite`, `procfs.Handle`, `libpathrs`.
- **Integration role:** Sets maintainer expectations about safety boundaries and migration direction.
- **Risks:** Misreading “safe path” claims from legacy API despite warning language.
- **Study notes:** Treat this as threat-model statement; cross-read with implementation in `join.go` and `pathrs-lite` internals.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/join.go`
- **Purpose:** Core legacy implementation of path confinement via symlink-aware join.
- **Important symbols/config:** `IsNotExist`; `errUnsafeRoot`; `stripVolume`; `hasDotDot`; `SecureJoinVFS`; `SecureJoin`; symlink traversal cap via `internal/consts.MaxSymlinkLimit`; root validation rejects `..` in `root`.
- **Dependencies:** `os`, `filepath`, `strings`, `syscall`, `errors`, and internal constant package; optional injected `VFS`.
- **Integration role:** Backward-compatible API used by legacy consumers; returns path strings, not file descriptors.
- **Risks:** Fundamental TOCTOU gap after returning string path; non-existent components treated as non-symlinks; platform-specific corner cases (volume stripping, path normalization) can be subtle.
- **Study notes:** If auditing security posture, prioritize replacing call sites with handle-based APIs from `pathrs-lite`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/vfs.go`
- **Purpose:** Minimal filesystem abstraction for `SecureJoinVFS` and tests/mocks.
- **Important symbols/config:** `VFS` interface with `Lstat` and `Readlink`; `osVFS` default passthrough implementation.
- **Dependencies:** `os` package only.
- **Integration role:** Enables deterministic testing and alternative backing filesystem logic for legacy resolver.
- **Risks:** Interface is intentionally narrow; behavior differences in custom VFS can invalidate security assumptions.
- **Study notes:** When debugging legacy resolution behavior, confirm whether callers pass custom `VFS` or rely on `osVFS`.

