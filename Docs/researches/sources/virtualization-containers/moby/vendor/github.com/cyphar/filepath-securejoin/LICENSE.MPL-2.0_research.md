# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0

Source group: `group-033270-dad5774fe6f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/.golangci.yml`
- **Purpose**: Lint/format policy for the upstream module; enforces static quality and style.
- **Important symbols/config**: `version: "2"`, `run.build-tags: [libpathrs]`, broad linter enable-list, `govet.nilness`, `testifylint.enable-all`, formatters `gofumpt` + `goimports` with local prefix `github.com/cyphar/filepath-securejoin`.
- **Dependencies**: `golangci-lint` ecosystem and optional `libpathrs` build-tag path coverage.
- **Integration role**: Affects upstream CI expectations; useful when updating vendored code or reproducing upstream checks.
- **Risks**: Tag-specific checks (`libpathrs`) may hide issues if consumers build without/with different tags; strict lints can cause noisy backport diffs.
- **Study notes**: This is policy-only (no runtime effect in Moby binaries).

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/CHANGELOG.md`
- **Purpose**: Release history and security/behavior evolution.
- **Important symbols/config**: Current vendored line reaches **`0.6.0`**; highlights migration to `pathrs-lite`, optional `libpathrs` backend via build tag, deprecations/removals of old wrappers, kernel/API behavior notes (`openat2`, `fsopen`, `statx`).
- **Dependencies**: Linux kernel feature availability and `golang.org/x/sys` compatibility.
- **Integration role**: Primary map for assessing API breakages and security posture changes across upgrades.
- **Risks**: Legacy API remains fundamentally TOCTOU-prone; kernel-dependent protections can degrade on older systems; retry behavior around `EAGAIN` can affect reliability under load.
- **Study notes**: Important pivot: old top-level wrappers removed in 0.6.0; users should use `pathrs-lite` APIs directly.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/COPYING.md`
- **Purpose**: Project-level license map for mixed-license tree.
- **Important symbols/config**: SPDX expression `BSD-3-Clause AND MPL-2.0`; file-level headers are authoritative; explicit list of BSD-covered paths vs default MPL coverage.
- **Dependencies**: References pkg.go.dev license detection limitation (`go.dev/issue/75067`).
- **Integration role**: Compliance guide for redistributors (like Moby vendoring).
- **Risks**: Misclassification if consumers ignore per-file headers; mixed licensing complicates downstream packaging/legal review.
- **Study notes**: Treat this as a routing document; always verify individual file headers for final licensing.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/LICENSE.BSD`
- **Purpose**: Full BSD-3-Clause text used by BSD-licensed subset.
- **Important symbols/config**: Standard 3-clause terms plus copyright holders.
- **Dependencies**: None (legal text).
- **Integration role**: Required notice for redistribution of BSD-covered files.
- **Risks**: Omission in binary/source redistribution pipelines is a compliance risk.
- **Study notes**: Matches COPYING’s BSD subset mapping.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0`
- **Purpose**: Full MPL-2.0 text used by MPL-covered files.
- **Important symbols/config**: File-level copyleft obligations, source-availability requirements for covered modifications, patent grant/termination clauses.
- **Dependencies**: None (legal text).
- **Integration role**: Governs most newer code (notably pathrs-lite-era work).
- **Risks**: Downstream modifications to MPL-covered files trigger MPL obligations; non-compliant redistribution is legal risk.
- **Study notes**: Pair with per-file SPDX headers to determine exact scope.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/README.md`
- **Purpose**: User-facing API guidance and security caveats.
- **Important symbols/config**: Distinguishes **Old API** (`SecureJoin`) vs **New API** (`OpenInRoot`, `OpenatInRoot`, `Reopen`, `MkdirAll`, `MkdirAllHandle`); emphasizes legacy TOCTOU limitations and Linux-only modern protections.
- **Dependencies**: Linux syscalls/features (`openat2`, `fsopen`, `open_tree`) and optional migration path to `libpathrs`.
- **Integration role**: Defines intended usage pattern and threat model; key for maintainers evaluating safe call sites.
- **Risks**: Consumers may keep using legacy string-path API and assume stronger guarantees than provided.
- **Study notes**: Security-safe usage requires handle-based workflows, not post-resolution path reuse.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/VERSION`
- **Purpose**: Single-source module version marker.
- **Important symbols/config**: `0.6.0`.
- **Dependencies**: Aligns with changelog state.
- **Integration role**: Quick provenance check for vendored snapshot.
- **Risks**: Drift between `VERSION`, module metadata, and vendored code can confuse audits.
- **Study notes**: Cross-check with `CHANGELOG.md` when triaging known issues.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/codecov.yml`
- **Purpose**: Coverage reporting/check behavior in CI.
- **Important symbols/config**: Project target `85%`; patch status `informational: true`; comment layout tuning; checks annotations disabled.
- **Dependencies**: Codecov + GitHub checks integration.
- **Integration role**: Upstream quality gate tuning; mostly irrelevant to runtime behavior of vendored code.
- **Risks**: Informational patch coverage may allow low-test incremental changes if mirrored downstream.
- **Study notes**: Policy indicates emphasis on overall project coverage over strict per-patch blocking.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/doc.go`
- **Purpose**: Package-level documentation for `securejoin`.
- **Important symbols/config**: Declares split between legacy (`SecureJoin`, `SecureJoinVFS`) and modern (`pathrs-lite`) APIs; explicit warning legacy is race-unsafe; references Go stdlib `os.Root` with differing semantics.
- **Dependencies**: External conceptual links (`libpathrs`, pkg.go.dev docs).
- **Integration role**: Canonical threat-model/intent statement for maintainers.
- **Risks**: Easy to miss that top-level package now mostly serves backward compatibility while safety focus moved to subpackage.
- **Study notes**: Treat this file as policy context before touching `join.go` behavior.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/join.go`
- **Purpose**: Core implementation of legacy path-string resolver (`SecureJoin`, `SecureJoinVFS`) plus helper error classification.
- **Important symbols/config**:
  - `IsNotExist(err)` broadens missing-path checks (`os.ErrNotExist`, `ENOTDIR`, `ENOENT`).
  - `errUnsafeRoot` rejects roots containing `..`.
  - `stripVolume`, `hasDotDot` add platform-aware path sanitization.
  - `SecureJoinVFS` walks components, resolves symlinks via `Lstat`/`Readlink`, enforces `consts.MaxSymlinkLimit`, returns cleaned path under `root`.
- **Dependencies**: `os`, `path/filepath`, `syscall`, and internal `consts.MaxSymlinkLimit`; optional injected `VFS`.
- **Integration role**: Legacy compatibility surface still used by historical callers; deterministic lexical+symlink resolution within provided root at evaluation time.
- **Risks**:
  - Fundamental TOCTOU gap after returned string (explicitly unsolved by API shape).
  - Non-existent components treated as non-symlink during walk (legacy semantics).
  - Security depends on trusted, non-attacker-controlled `root`.
- **Study notes**: Good testability point is VFS injection; security-sensitive consumers should migrate to handle-based APIs in `pathrs-lite`.

## `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/vfs.go`
- **Purpose**: Defines minimal filesystem abstraction for `SecureJoinVFS`.
- **Important symbols/config**: `VFS` interface with `Lstat` and `Readlink`; `osVFS` default adapter to `os.Lstat`/`os.Readlink`.
- **Dependencies**: Go `os` package only.
- **Integration role**: Enables mockable path-resolution tests and alternate FS backends while preserving legacy algorithm.
- **Risks**: Interface is intentionally narrow; custom implementations can diverge from real OS semantics and invalidate security assumptions.
- **Study notes**: Useful seam for deterministic testing of symlink edge cases and platform quirks.

