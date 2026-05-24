# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0

Source group: `group-027662-f6224c8aa178`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/.golangci.yml`
- **Purpose:** Lint/format policy for this vendored module.
- **Important symbols/configuration:** `version: "2"`, build tag `libpathrs`, broad enabled linter set (`govet`, `staticcheck`, `errcheck`, `revive`, `testifylint`, etc.), `govet.nilness` explicitly on, formatters `gofumpt` + `goimports` with local prefix `github.com/cyphar/filepath-securejoin`.
- **Dependencies:** `golangci-lint` ecosystem and tools invoked by it.
- **Integration role:** Defines upstream code quality expectations; mainly relevant when updating/regenerating vendor content.
- **Risks:** Local builds without these tools/tags may miss issues seen upstream; `libpathrs`-tagged code paths can be under-validated if tag not used.
- **Study notes:** Treat this as authoritative for style and static-analysis intent, not runtime behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/CHANGELOG.md`
- **Purpose:** Versioned change history and migration guidance.
- **Important symbols/configuration:** Current vendored release is `0.6.1` (matches `VERSION`), major shifts around `0.5.0` (`pathrs-lite` split, MPL adoption), `0.6.0` removes deprecated top-level wrappers, repeated focus on `openat2`, `EAGAIN` retry semantics, procfs hardening, kernel-version caveats.
- **Dependencies:** References Linux syscalls/APIs (`openat2`, `fsopen`, `open_tree`, `statx`) and external `libpathrs`.
- **Integration role:** Explains API/behavior changes that can affect Buildah when vendor is bumped.
- **Risks:** Breaking changes across minor bumps; security/perf behavior varies by kernel capability and seccomp profile.
- **Study notes:** For upgrade planning, prioritize entries `0.5.0+` and syscall fallback logic notes.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/COPYING.md`
- **Purpose:** Clarifies dual-license layout and per-file precedence rules.
- **Important symbols/configuration:** SPDX expression `BSD-3-Clause AND MPL-2.0`; explicit file/directory list for BSD-licensed subset; remainder defaults to MPL-2.0 unless otherwise marked; per-file header overrides doc text.
- **Dependencies:** Points to `LICENSE.BSD`, `LICENSE.MPL-2.0`, and Go issue `go.dev/issue/75067`.
- **Integration role:** Compliance map for redistribution of vendored source.
- **Risks:** Misapplying one license globally can create compliance errors; must respect file-level headers.
- **Study notes:** Use this as routing metadata; legal obligations come from file headers + license texts.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/LICENSE.BSD`
- **Purpose:** Full BSD-3-Clause license text used by BSD-marked files.
- **Important symbols/configuration:** Standard 3 clauses, attribution and non-endorsement terms, warranty/liability disclaimer.
- **Dependencies:** None (legal text).
- **Integration role:** Governs redistribution/modification of BSD-designated subset.
- **Risks:** Missing notices in source/binary redistributions violates terms.
- **Study notes:** Pair with `COPYING.md` and file SPDX headers to determine scope.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0`
- **Purpose:** Full MPL 2.0 license text used by MPL-marked files.
- **Important symbols/configuration:** File-level copyleft model, source-availability obligations for covered files, patent and termination clauses, larger-work handling.
- **Dependencies:** None (legal text).
- **Integration role:** Governs most “new API/pathrs-lite-derived” files per project docs.
- **Risks:** Failing to provide modified source for MPL-covered files when distributing binaries can create compliance issues.
- **Study notes:** MPL scope is file-based; mixing with BSD files is expected in this repo.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/README.md`
- **Purpose:** User-facing architecture and API guidance.
- **Important symbols/configuration:** Distinguishes **old API** (`SecureJoin`, `SecureJoinVFS`) from **new API** (`OpenInRoot`, `OpenatInRoot`, `Reopen`, `MkdirAll`, `MkdirAllHandle`); emphasizes old API TOCTOU weakness; Linux-focused modern API using `openat2` and procfs hardening; license summary.
- **Dependencies:** External links to `libpathrs`, Go issue, Linux manpages.
- **Integration role:** Explains why downstreams should migrate from path-string resolution to fd-based APIs.
- **Risks:** Consumers may keep using legacy API assuming full security; behavior differences (dangling symlink/non-existent components) can break assumptions.
- **Study notes:** Treat this as design intent; implementation details are in `join.go` and (outside this file set) `pathrs-lite`.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/VERSION`
- **Purpose:** Declares module version.
- **Important symbols/configuration:** `0.6.1`.
- **Dependencies:** Should align with changelog/release tags.
- **Integration role:** Quick provenance check for vendored snapshot.
- **Risks:** Drift between `VERSION` and actual source/changelog can mislead audits.
- **Study notes:** Here it matches the latest changelog entry shown.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/codecov.yml`
- **Purpose:** Coverage reporting policy.
- **Important symbols/configuration:** PR comments on `main`, project coverage target `85%`, patch status informational (`target: auto`, non-gating), annotation checks disabled.
- **Dependencies:** Codecov + GitHub checks integration.
- **Integration role:** Upstream CI quality signal; not runtime-affecting in vendored use.
- **Risks:** Informational patch coverage may allow untested deltas if maintainers rely on status checks alone.
- **Study notes:** Useful for evaluating upstream test rigor during dependency trust assessment.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/doc.go`
- **Purpose:** Package-level documentation for `securejoin`.
- **Important symbols/configuration:** Declares two API families, warns legacy API is race-unsafe, positions `pathrs-lite` and long-term migration to `libpathrs`, references `os.Root` with different semantics.
- **Dependencies:** Documentation links to pkg.go.dev and external `libpathrs`.
- **Integration role:** Sets security expectations for importers and maintainers.
- **Risks:** If ignored, callers may misuse legacy APIs in security-sensitive paths.
- **Study notes:** Good high-level map before reading `join.go`; notable typo-like URL form in `[os.Root]` link (`https:///...`) but only doc-level.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/join.go`
- **Purpose:** Core legacy path-joining implementation with symlink expansion under a root.
- **Important symbols/configuration:** `IsNotExist`, `errUnsafeRoot`, helpers `stripVolume` and `hasDotDot`, primary API `SecureJoinVFS`, wrapper `SecureJoin`; symlink traversal bounded by `internal/consts.MaxSymlinkLimit`; uses `VFS` abstraction for `Lstat`/`Readlink`.
- **Dependencies:** Go stdlib (`os`, `filepath`, `syscall`, etc.) plus internal constant package.
- **Integration role:** Backward-compatible API still used by legacy consumers; likely still present for transitive compatibility in Buildah’s vendor tree.
- **Risks:** Fundamental TOCTOU window after returning path string; root sanitization only rejects `..` components (not full trust validation); behavior for non-existent components intentionally permissive (legacy semantics).
- **Study notes:** Security boundary is lexical+symlink resolution at evaluation time only, not use time. Any sensitive caller should prefer fd-based modern APIs.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/vfs.go`
- **Purpose:** Defines filesystem abstraction consumed by `SecureJoinVFS`.
- **Important symbols/configuration:** `VFS` interface with `Lstat` and `Readlink`; `osVFS` concrete adapter to `os.Lstat`/`os.Readlink`.
- **Dependencies:** `os` package only.
- **Integration role:** Enables deterministic/mock testing and alternate FS backends for legacy join logic.
- **Risks:** Interface is minimal; custom VFS implementations can accidentally diverge from `os` semantics and weaken guarantees.
- **Study notes:** This abstraction is legacy-API scoped; modern race-safe APIs rely on different primitives.

