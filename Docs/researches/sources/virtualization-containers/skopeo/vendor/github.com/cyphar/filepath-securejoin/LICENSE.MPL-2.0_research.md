# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0

Source group: `group-037274-cb8354f9c703`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `.golangci.yml`
- **Purpose:** Upstream lint policy for `filepath-securejoin`; defines static analysis/formatting expectations.
- **Important config/symbols:** `version: "2"`, `run.build-tags: [libpathrs]`, broad linter enable list (`errcheck`, `govet`, `staticcheck`, `testifylint`, etc.), formatters `gofumpt` + `goimports` with `local-prefixes: github.com/cyphar/filepath-securejoin`.
- **Dependencies:** `golangci-lint`, enabled linters, Go formatter tooling.
- **Integration role:** Quality gate reference for upstream development; in a vendored tree it is mostly documentary unless local CI explicitly runs it.
- **Risks:** Build-tag-specific linting can miss issues outside `libpathrs` tag combinations; vendored consumers may assume this policy is enforced when it usually is not.
- **Study notes:** Treat as maintainer intent and coding-style signal, not runtime behavior.

## `CHANGELOG.md`
- **Purpose:** Versioned behavior/security history for the library, including API breakage and kernel-related hardening changes.
- **Important content:** Current vendored version aligns with `0.6.1`; notable shifts include migration toward `pathrs-lite`, removal of deprecated wrappers in `0.6.0`, and repeated fixes around `openat2` fallback/caching and FD leak handling.
- **Dependencies:** Linux kernel syscall behavior (`openat2`, `fsopen`, `open_tree`, `statx`), Go version compatibility, `golang.org/x/sys`.
- **Integration role:** Primary source for upgrade risk assessment in downstreams like container tooling.
- **Risks:** Multiple breaking changes across `0.4.x`–`0.6.x`; semantic differences between legacy `SecureJoin` and newer handle-based APIs can cause regressions if assumed equivalent.
- **Study notes:** For security-sensitive consumers, track entries mentioning TOCTOU, `/proc` hardening, and `EAGAIN` retry semantics.

## `COPYING.md`
- **Purpose:** Canonical project-level explanation of dual licensing (`BSD-3-Clause AND MPL-2.0`) and file-scope license mapping.
- **Important content:** Explicitly states per-file headers take precedence; lists BSD-covered paths and declares “all other files” as MPL-2.0.
- **Dependencies:** References `LICENSE.BSD`, `LICENSE.MPL-2.0`, and Go license-scanner issue context.
- **Integration role:** Compliance map for redistribution of vendored source.
- **Risks:** Misclassification risk if downstream relies only on top-level SPDX and ignores per-file headers.
- **Study notes:** Use this with file headers when generating SBOM/license notices.

## `LICENSE.BSD`
- **Purpose:** Full text of BSD-3-Clause license used by specific files.
- **Important content:** Standard 3-clause redistribution terms, endorsement restriction, warranty/liability disclaimer.
- **Dependencies:** None (legal text).
- **Integration role:** Required attribution text for BSD-licensed subset of source files.
- **Risks:** Compliance failure if notice text is omitted in source/binary redistribution materials.
- **Study notes:** Pair with `COPYING.md` to identify which files it applies to.

## `LICENSE.MPL-2.0`
- **Purpose:** Full text of MPL-2.0 used by the remainder of the codebase.
- **Important content:** File-level copyleft obligations, source-availability requirements for modified covered files, patent grant/termination clauses.
- **Dependencies:** None (legal text).
- **Integration role:** Governs modifications/redistribution of MPL-covered vendored files.
- **Risks:** Downstreams may overlook MPL file-level obligations when patching vendored code.
- **Study notes:** Key operational point: MPL is scoped to covered files, not automatically the whole larger work.

## `README.md`
- **Purpose:** User-facing architecture and API guidance; contrasts legacy vs modern APIs.
- **Important symbols/APIs:** Legacy `SecureJoin`/`SecureJoinVFS`; modern `OpenInRoot`, `OpenatInRoot`, `Reopen`, `MkdirAll`, `MkdirAllHandle`; strong recommendation toward `libpathrs`.
- **Dependencies:** Linux-specific syscall capabilities (`openat2`, `fsopen`, `open_tree`); container-runtime security model.
- **Integration role:** Explains intended safe usage patterns and migration direction for downstream integrators.
- **Risks:** Legacy API is explicitly TOCTOU-prone; misuse of returned `O_PATH` handles can still introduce security bugs.
- **Study notes:** Treat README security caveats as normative; note behavior difference where modern APIs fail on dangling/non-existent components.
  
## `VERSION`
- **Purpose:** Single-source version marker for vendored library.
- **Important content:** `0.6.1`.
- **Dependencies:** None.
- **Integration role:** Quick provenance check against changelog/tags in dependency audits.
- **Risks:** If vendor content and version file diverge, audits may draw wrong conclusions.
- **Study notes:** Cross-check with module metadata when available.

## `codecov.yml`
- **Purpose:** Upstream coverage reporting/check policy.
- **Important config:** PR comment layout, `project` target `85%`, patch status informational (`target: auto`), GitHub check annotations disabled.
- **Dependencies:** Codecov + GitHub integration.
- **Integration role:** CI quality reporting for upstream; mostly inert in vendored downstream unless reused.
- **Risks:** Informational patch coverage may allow untested deltas if mirrored without stricter local gates.
- **Study notes:** Signals maintainers prioritize project-wide baseline over strict per-patch blocking.

## `doc.go`
- **Purpose:** Package-level Go docs describing threat model and API split.
- **Important symbols:** `SecureJoin`, `SecureJoinVFS` (legacy); `pathrs-lite` APIs (`OpenInRoot`, `MkdirAll`, `procfs.Handle`) as modern path.
- **Dependencies:** Links to `libpathrs`, Go issue `#20126`, and `os.Root` comparison.
- **Integration role:** Sets expectations for consumers reading `go doc` and clarifies deprecation trajectory.
- **Risks:** Explicit warning that legacy API remains unsafe against filesystem races; potential doc typo in `os.Root` link (`https:///pkg.go.dev/os#Root`).
- **Study notes:** Good high-level entry for security posture before reading implementation.

## `join.go`
- **Purpose:** Core legacy implementation of secure path joining with symlink resolution under a provided root.
- **Important symbols/logic:** `IsNotExist`, `errUnsafeRoot`, `stripVolume`, `hasDotDot`, `SecureJoinVFS`, `SecureJoin`; symlink walk bounded by `consts.MaxSymlinkLimit`; VFS-driven `Lstat`/`Readlink` loop.
- **Dependencies:** `os`, `filepath`, `strings`, `syscall`, `internal/consts`, and `VFS` abstraction.
- **Integration role:** Backward-compatible API still used by legacy consumers; wrapper `SecureJoin` routes to OS-backed VFS.
- **Risks:** Design-level TOCTOU exposure after returned path is used; root rejection only checks `..` components (not full trust validation); behavior differences vs modern APIs on missing components.
- **Study notes:** Windows volume stripping is defensive cross-platform handling; final safety guarantee is lexical+resolution-time, not post-return inode stability.

## `vfs.go`
- **Purpose:** Defines minimal filesystem abstraction used by `SecureJoinVFS` for testability and alternate backends.
- **Important symbols:** `VFS` interface (`Lstat`, `Readlink`), `osVFS` concrete passthrough implementation.
- **Dependencies:** `os` package types/functions.
- **Integration role:** Enables mock-based tests and potential custom lookup providers without changing join logic.
- **Risks:** Interface is intentionally narrow; non-standard VFS implementations must match `os` semantics or security assumptions may break.
- **Study notes:** This abstraction applies to legacy API behavior only; modern race-safe APIs live in `pathrs-lite`.

