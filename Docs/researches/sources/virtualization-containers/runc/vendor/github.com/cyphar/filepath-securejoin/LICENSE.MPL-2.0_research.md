# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0

Source group: `group-037092-54434d3dad36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### 1) `.golangci.yml`
**Purpose**
- Defines lint/format policy for `filepath-securejoin` development quality gates.

**Important symbols/config**
- `version: "2"` (golangci-lint config schema).
- `run.build-tags: [libpathrs]` ensures linting includes code paths behind the `libpathrs` build tag.
- Large enabled linter set (`errcheck`, `staticcheck`, `govet`, `testifylint`, etc.) with stricter vet nilness checks.
- Formatters enforced: `gofumpt`, `goimports` with local import prefix `github.com/cyphar/filepath-securejoin`.

**Dependencies**
- Tooling dependencies: `golangci-lint`, enabled linters/plugins, `goimports`, `gofumpt`.

**Integration role**
- Upstream vendored policy; mostly informational for downstream `runc` vendoring unless maintainers re-run lint in vendor trees.

**Risks**
- Build-tag-sensitive linting can hide issues if downstream builds without `libpathrs`.
- Strict lints may cause churn when backporting patches across older toolchains.

**Study notes**
- Signals strong emphasis on nil/error correctness and test quality in security-sensitive path code.

---

### 2) `CHANGELOG.md`
**Purpose**
- Historical change log for API/security/compatibility evolution across versions.

**Important symbols/config**
- Current vendored version references `0.6.1` (also matches `VERSION` file).
- Major shifts:
  - `0.5.0`: “new API” moved to `pathrs-lite` subpackage, MPL-2.0 licensing introduced for much of new code.
  - `0.6.0`: deprecated top-level wrappers removed (breaking).
  - `0.5.1/0.5.2/0.6.1`: `openat2` retry/error and fallback/caching fixes.
  - `0.4.0+`: stricter `SecureJoin` root validation and mode argument semantics updates.

**Dependencies**
- Kernel/syscall features (`openat2`, `fsopen`, `open_tree`, `statx` fields) strongly affect behavior/security.
- Go version and `golang.org/x/sys` minimums are explicitly tracked.

**Integration role**
- Critical for mapping vendored behavior to runtime expectations in `runc` (especially race hardening and fallback logic).

**Risks**
- Breaking API removals across minor versions can silently break callers expecting legacy wrappers.
- Security guarantees are kernel-capability dependent; protections degrade on old kernels.
- `EAGAIN` behavior under load can bubble up and requires caller strategy.

**Study notes**
- Read this alongside code paths in `pathrs-lite`; changelog is explicit about threat model and fallback semantics.

---

### 3) `COPYING.md`
**Purpose**
- Explains dual-licensing layout across the repository (`BSD-3-Clause AND MPL-2.0`) and file-level precedence rules.

**Important symbols/config**
- Explicit file/directory lists for BSD-licensed areas (`doc.go`, `join*.go`, `vfs.go`, selected internals).
- States file header SPDX/comments are authoritative when conflicts exist.
- Documents reason: workaround for pkg.go.dev license-detection limitation.

**Dependencies**
- Depends on `LICENSE.BSD` and `LICENSE.MPL-2.0` as canonical full texts.

**Integration role**
- Compliance map for distributors (like `runc` vendoring this module) to determine obligations per file touched/shipped.

**Risks**
- Misclassifying mixed-license files could create redistribution/compliance issues.
- Assumption that this summary is authoritative is wrong; file headers take precedence.

**Study notes**
- Treat this as index/guide; verify license at source-file header before reuse/modification decisions.

---

### 4) `LICENSE.BSD`
**Purpose**
- Full BSD-3-Clause license text for BSD-covered portions of the project.

**Important symbols/config**
- Standard 3-clause terms (retain notices, binary notice reproduction, no endorsement).
- Warranty/liability disclaimer text.

**Dependencies**
- Referenced by `COPYING.md` and implied by SPDX/file headers in BSD-scoped files.

**Integration role**
- Legal base for legacy/selected code paths used by downstream projects.

**Risks**
- Redistribution without preserving required notices breaches license terms.

**Study notes**
- Operationally simple/permissive license; key compliance burden is preserving attribution/disclaimer text.

---

### 5) `LICENSE.MPL-2.0`
**Purpose**
- Full Mozilla Public License 2.0 text for MPL-covered files.

**Important symbols/config**
- File-level copyleft model (modifications to covered files must remain under MPL).
- Patent grant/termination clauses and source-availability conditions for executable distribution.

**Dependencies**
- Referenced by `COPYING.md`; activated by SPDX/file headers in MPL-scoped files.

**Integration role**
- Governs most newer `pathrs-lite` and hardened modern API code included in vendor tree.

**Risks**
- Not honoring MPL source/notice obligations when distributing modified covered files can trigger non-compliance.
- Mixed-license repos need careful boundary tracking when patching files.

**Study notes**
- For downstream patching, record exactly which MPL files were modified to streamline compliance.

---

### 6) `README.md`
**Purpose**
- Primary project overview: explains threat model, old vs new API, and migration guidance.

**Important symbols/config**
- Old API (`SecureJoin`, `SecureJoinVFS`) is explicitly marked fundamentally TOCTOU-unsafe.
- New API focus: `OpenInRoot`, `OpenatInRoot`, `Reopen`, `MkdirAll`, `MkdirAllHandle` (Linux-only).
- Security strategy highlights opportunistic use of `openat2`, plus procfs hardening via `fsopen/open_tree`.
- Notes semantic differences from legacy behavior (e.g., dangling symlink/non-existent path handling).

**Dependencies**
- Linux kernel syscall capability heavily influences guarantees.
- Links to `libpathrs` as preferred long-term target.

**Integration role**
- Design contract for downstream consumers; clarifies what `runc` should rely on vs avoid.

**Risks**
- Users may continue calling legacy string API and assume safety they do not actually have.
- `O_PATH` handle semantics can be misused if callers treat them as normal file descriptors.

**Study notes**
- Read this before code to align on intended secure usage patterns and non-goals.

---

### 7) `VERSION`
**Purpose**
- Single-source version marker for vendored module snapshot.

**Important symbols/config**
- Contains `0.6.1`.

**Dependencies**
- Should align with changelog/latest tagged behavior expectations.

**Integration role**
- Fast way to identify which upstream release `runc` vendor tree includes.

**Risks**
- If mismatched with code/changelog during partial vendor updates, debugging/security triage becomes error-prone.

**Study notes**
- Use this as anchor when correlating upstream advisories/bugfixes.

---

### 8) `codecov.yml`
**Purpose**
- Defines coverage reporting/check behavior in upstream CI.

**Important symbols/config**
- Coverage range display: `60..100`.
- Project target: `85%`; patch target auto and informational only.
- PR comments condensed; only for `main` branch changes.
- Disables GitHub check annotations.

**Dependencies**
- Codecov service integration and GitHub CI workflows.

**Integration role**
- Upstream quality signal; indicates maintainers track relatively high project coverage but are lenient on patch gate strictness.

**Risks**
- `patch` status informational means regressions can pass unless other checks block them.
- Vendor consumers won’t inherit this enforcement unless they replicate CI setup.

**Study notes**
- Combine with changelog claims (“extensive tests”) when evaluating confidence in security-sensitive refactors.

---

### 9) `doc.go`
**Purpose**
- Package-level Go documentation for `securejoin`.

**Important symbols/config**
- Declares two API families:
  - Legacy: `SecureJoin`, `SecureJoinVFS` (race-unsafe).
  - Modern: `pathrs-lite` (`OpenInRoot`, `MkdirAll`, `procfs.Handle`).
- Explicitly frames historical usage in container runtimes and urges migration to modern API / `libpathrs`.
- Mentions contrast with Go `os.Root` semantics (`RESOLVE_BENEATH`-style goals).

**Dependencies**
- External references to pkg.go.dev docs and `libpathrs`.

**Integration role**
- Canonical intent statement for package consumers and maintainers.

**Risks**
- If downstream code ignores this guidance and keeps legacy API, known classes of race vulnerabilities remain plausible.

**Study notes**
- Useful high-level map before diving into implementation files.

---

### 10) `join.go`
**Purpose**
- Core implementation of legacy path-string resolver (`SecureJoinVFS`/`SecureJoin`).

**Important symbols/config**
- `IsNotExist(err)` broadens non-existence detection (`os.ErrNotExist`, `ENOTDIR`, `ENOENT`).
- `errUnsafeRoot` guards against `..` in `root`.
- `stripVolume`, `hasDotDot` provide cross-platform path normalization/safety checks.
- `SecureJoinVFS` loop:
  - Iteratively processes path components.
  - `Lstat` + `Readlink` symlink expansion constrained under `root`.
  - Tracks symlink traversal count, errors with `ELOOP` after `consts.MaxSymlinkLimit`.
  - Treats missing components as non-symlink path continuation.

**Dependencies**
- stdlib: `os`, `filepath`, `strings`, `syscall`, `errors`.
- internal: `internal/consts` (`MaxSymlinkLimit`).
- optional `VFS` abstraction for filesystem operations.

**Integration role**
- Backward compatibility layer used by callers still needing string-path resolution or mockable VFS behavior.

**Risks**
- Fundamental TOCTOU exposure remains: returned “safe” string can become unsafe before use.
- Missing-component behavior can hide assumptions versus real kernel open semantics.
- Cross-platform volume stripping behavior is subtle; Windows path edge cases need careful testing.

**Study notes**
- Security posture is “lexical + symlink walk correctness,” not race safety; modern call sites should migrate to descriptor-based APIs.

---

### 11) `vfs.go`
**Purpose**
- Defines minimal filesystem abstraction used by `SecureJoinVFS`.

**Important symbols/config**
- `VFS` interface has only `Lstat` and `Readlink`.
- `osVFS` provides default implementation delegating to `os.Lstat`/`os.Readlink`.

**Dependencies**
- `os` package only.

**Integration role**
- Enables deterministic unit testing and alternate filesystem backends for legacy resolver logic.

**Risks**
- Minimal interface means only partial behavior can be mocked; timing/race realism remains limited.
- Consumer-provided VFS implementations must match `os` semantics closely to avoid divergence.

**Study notes**
- Interface is intentionally narrow; useful for testability, but not a general secure filesystem API.

