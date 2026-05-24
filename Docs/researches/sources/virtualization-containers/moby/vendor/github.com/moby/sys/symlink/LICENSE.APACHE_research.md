# Research: sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/LICENSE.APACHE

Source group: `group-033848-5db2a7e22087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/LICENSE`
- **Purpose**: Canonical Apache License 2.0 text for the vendored `symlink` package.
- **Important symbols/configuration**: Legal terms only (`License`, `Contribution`, patent grant/termination, redistribution conditions, warranty/liability disclaimers).
- **Dependencies**: None at code level; compliance dependency for redistribution.
- **Integration role**: Defines one licensing basis referenced by package docs/tests; supports vendor legal completeness.
- **Risks**: If omitted from distributions, downstream consumers may violate notice/redistribution terms.
- **Study notes**: Standard Apache-2.0 template including appendix boilerplate.

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/LICENSE.APACHE`
- **Purpose**: Apache-2.0 text plus explicit Docker copyright notice.
- **Important symbols/configuration**: Same Apache sections; adds `Copyright 2014-2018 Docker, Inc.`
- **Dependencies**: Legal/compliance artifact only.
- **Integration role**: Likely used for files/tests in this submodule that are Apache-licensed.
- **Risks**: Dual presence with `LICENSE` can confuse scanners if mapping of files→license is unclear.
- **Study notes**: Content is effectively Apache-2.0 with attribution footer rather than appendix block.

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/LICENSE.BSD`
- **Purpose**: BSD-style license text covering code derived from Go authors / Docker & Go authors.
- **Important symbols/configuration**: Redistribution clauses, non-endorsement clause (“Google Inc.”), warranty disclaimer.
- **Dependencies**: Legal/compliance artifact only.
- **Integration role**: Governs BSD-derived implementation files (notably symlink logic adapted from stdlib).
- **Risks**: Missing this file in packaged output would break required notice retention.
- **Study notes**: Indicates mixed-license provenance in this package (Apache + BSD).

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/doc.go`
- **Purpose**: Package-level documentation for `symlink`; describes main APIs and provenance.
- **Important symbols/configuration**: Mentions `FollowSymlinkInScope`, Windows-aware `EvalSymlinks`, and adapted `fs.go`.
- **Dependencies**: Documentation references external license URLs and stdlib behavior.
- **Integration role**: Entry point for GoDoc-level understanding of package intent and licensing split.
- **Risks**: `LICENSE.BSD` reference URL appears to point to `LICENSE.APACHE` (likely documentation typo), which can mislead auditors/readers.
- **Study notes**: Clear statement that behavior extends stdlib symlink evaluation with container-safety scope checks.

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/fs.go`
- **Purpose**: Core cross-platform logic for safe symlink evaluation within a root scope and public `EvalSymlinks` wrapper.
- **Important symbols/configuration**:
  - `FollowSymlinkInScope(path, root)` (public safety API).
  - `evalSymlinksInScope(path, root)` (internal iterative resolver).
  - `EvalSymlinks(path)` delegates to platform-specific `evalSymlinks`.
  - `maxIter = 255` loop guard against symlink cycles/deep chains.
- **Dependencies**: `os` (`Lstat`, `Readlink`), `path/filepath`, `strings`, `bytes`, plus platform helpers `isAbs`/`isDriveOrRoot`.
- **Integration role**: Security-relevant path normalization primitive used where path confinement matters (e.g., container/runtime filesystem boundaries).
- **Risks**:
  - Explicit TOCTOU caveat: safe-at-check-time only.
  - Prefix check uses string prefix semantics; correctness depends on prior absolute/clean normalization.
  - Non-existent path segments are accepted by design, which callers must understand.
- **Study notes**: Preserves in-root resolution even for escaping symlink targets by rebasing resolution under `root`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/fs_unix.go`
- **Purpose**: Unix build-target implementation hooks.
- **Important symbols/configuration**:
  - Build tags: `!windows`.
  - `evalSymlinks` aliases to `filepath.EvalSymlinks`.
  - `isDriveOrRoot` treats only `/` as root sentinel.
  - `isAbs = filepath.IsAbs`.
- **Dependencies**: Go stdlib `path/filepath`.
- **Integration role**: Minimal adapter layer so shared logic in `fs.go` can call platform hooks uniformly.
- **Risks**: Relies fully on stdlib Unix behavior; package-specific constraints are only in scope-based path API.
- **Study notes**: Very thin shim; most non-Windows behavior lives in stdlib + `fs.go`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/sys/symlink/fs_windows.go`
- **Purpose**: Windows-specific symlink evaluation with long-path (`\\?\`) handling and path canonicalization.
- **Important symbols/configuration**:
  - `toShort` / `toLong` via WinAPI (`GetShortPathName`, `GetLongPathName`).
  - `evalSymlinks` = `walkSymlinks` + short→long normalization + drive-letter uppercase normalization.
  - `walkSymlinks` with `maxIter = 255`, `longPathPrefix = \\?\`.
  - `isDriveOrRoot` recognizes `/` and drive roots (`C:`).
  - Custom `isAbs` treats leading separator paths as absolute for Docker semantics.
- **Dependencies**: stdlib (`os`, `filepath`, `strings`, `bytes`, `errors`) + `golang.org/x/sys/windows`.
- **Integration role**: Ensures consistent symlink/path behavior on Windows where stdlib path semantics differ from Docker/container expectations.
- **Risks**:
  - Windows path edge cases (UNC, long-path prefix transitions) are complex and brittle.
  - API call failures from WinAPI propagate directly; behavior tied to underlying filesystem support.
  - Custom absolute-path rule diverges from pure Go stdlib semantics (intentional but surprising).
- **Study notes**: Key interoperability layer for Windows container path correctness and unique canonical output.

