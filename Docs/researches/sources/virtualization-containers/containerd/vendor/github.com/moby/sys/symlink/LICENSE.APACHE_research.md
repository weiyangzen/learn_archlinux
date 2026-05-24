# Research: sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/LICENSE.APACHE

Source group: `group-028923-556e05f349fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/LICENSE`
- **Purpose:** Canonical Apache License 2.0 text for the vendored `moby/sys/symlink` package.
- **Important symbols/configuration:** Legal definitions and conditions for redistribution, modification notices, patent grant/termination, warranty disclaimer, and liability limits.
- **Dependencies:** None (legal artifact only).
- **Integration role:** Enables license-compliant redistribution of this vendored code inside `containerd`.
- **Risks:** Compliance risk if downstream redistribution misses required notice/attribution terms.
- **Study notes:** This is the generic Apache-2.0 body (with appendix boilerplate), not package-specific implementation guidance.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/LICENSE.APACHE`
- **Purpose:** Apache-2.0 license text plus package copyright footer (`Docker, Inc. 2014-2018`).
- **Important symbols/configuration:** Same Apache-2.0 obligations; explicit project-era copyright attribution.
- **Dependencies:** None.
- **Integration role:** Provides explicit attribution for Apache-licensed parts of this package (notably referenced by docs/tests).
- **Risks:** Having both `LICENSE` and `LICENSE.APACHE` can confuse scanners/policy if tooling expects one authoritative file.
- **Study notes:** Text is materially the same license; this file adds package-specific copyright lines.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/LICENSE.BSD`
- **Purpose:** BSD-style license covering Go-derived code portions.
- **Important symbols/configuration:** Retain copyright/conditions, binary redistribution notice requirements, no-endorsement clause, warranty/liability disclaimer.
- **Dependencies:** None.
- **Integration role:** Legally covers code copied/adapted from Go stdlib (`symlink` logic).
- **Risks:** Dual-license provenance (Apache + BSD portions) requires preserving both notices.
- **Study notes:** Mentions Docker & Go Authors; includes Google no-endorsement language typical of BSD-3-Clause lineage.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/doc.go`
- **Purpose:** Package-level documentation for `symlink`.
- **Important symbols/configuration:** Declares key APIs: `FollowSymlinkInScope` and Windows-aware `EvalSymlinks`; points to license files for provenance.
- **Dependencies:** Documentation references stdlib `path/filepath` behavior conceptually.
- **Integration role:** Explains why this vendored package exists versus plain stdlib calls.
- **Risks:** `LICENSE.BSD` doc link appears to incorrectly point to `LICENSE.APACHE` URL, which may mislead readers/compliance review.
- **Study notes:** Confirms `fs.go` is adapted stdlib code and that different files have different license provenance.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/fs.go`
- **Purpose:** Core symlink resolution logic, including scope-constrained resolution (`FollowSymlinkInScope`) and exported `EvalSymlinks` wrapper.
- **Important symbols/configuration:**
- `FollowSymlinkInScope(path, root)`: absolute-normalizes inputs and enforces containment under `root`.
- `evalSymlinksInScope`: iterative component walker (`maxIter=255`), resolves symlinks with `Lstat/Readlink`, clamps absolute link targets back into `root`.
- `EvalSymlinks`: delegates to platform-specific `evalSymlinks`.
- Uses helper hooks `isDriveOrRoot` and `isAbs` implemented per-OS.
- **Dependencies:** `bytes`, `errors`, `os`, `path/filepath`, `strings`; plus platform files (`fs_unix.go` / `fs_windows.go`).
- **Integration role:** Security-relevant path canonicalization utility for container/runtime filesystem operations to reduce path escape risk.
- **Risks:** Explicit TOCTOU caveat: safety is only at evaluation time; later filesystem mutations can invalidate guarantees.
- **Study notes:** Non-existent path components are treated as valid in scoped resolution; this is intentional for pre-creation path checks.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/fs_unix.go`
- **Purpose:** Unix-specific implementations for platform hooks.
- **Important symbols/configuration:**
- Build tag `!windows`.
- `evalSymlinks` is direct `filepath.EvalSymlinks`.
- `isDriveOrRoot` treats only `/` as root sentinel.
- `isAbs` aliases `filepath.IsAbs`.
- **Dependencies:** `path/filepath`.
- **Integration role:** Keeps Unix behavior minimal and aligned with Go stdlib.
- **Risks:** Inherits stdlib semantics directly; limited package-specific guardrails here.
- **Study notes:** OS abstraction is intentionally thin; most custom logic lives in shared `fs.go`.

## `sources/virtualization-containers/containerd/vendor/github.com/moby/sys/symlink/fs_windows.go`
- **Purpose:** Windows-specific symlink evaluation with long-path (`\\?\`) handling and canonicalization.
- **Important symbols/configuration:**
- `toShort` / `toLong`: normalize path casing/format via WinAPI (`GetShortPathName`, `GetLongPathName`).
- `evalSymlinks`: `walkSymlinks` + short/long normalization + drive-letter uppercase normalization.
- `walkSymlinks`: iterative resolver (`maxIter=255`) with special handling for long-path prefix and UNC/volume segments.
- `isDriveOrRoot`: treats `/` and drive roots (`C:`) as roots.
- `isAbs`: broader than stdlib; treats leading separator paths as absolute for Docker semantics.
- **Dependencies:** `bytes`, `errors`, `os`, `path/filepath`, `strings`, `golang.org/x/sys/windows`.
- **Integration role:** Provides deterministic Windows path resolution compatible with container runtime expectations and long path support.
- **Risks:** Windows path edge cases are complex (UNC, long-path prefix, separator variants); subtle regressions are possible if upstream semantics diverge.
- **Study notes:** Behavior intentionally deviates from pure `filepath.IsAbs` to match Docker/daemon path interpretation.

