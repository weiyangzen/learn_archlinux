# Research: sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/handle_linux.go

Source group: `group-028631-930c05babd9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/.golangci.yml`
- **Purpose**: Lint/format policy for vendored `go-pathrs`; enforces code quality and style consistency.
- **Important symbols/config**:
  - `version: "2"` (golangci-lint config schema).
  - Enabled linters include correctness/security/style-focused checks (`errorlint`, `gosec`, `exhaustive`, `nilnil`, `unparam`, etc.).
  - Formatters: `gofumpt`, `goimports`.
  - `goimports.local-prefixes: cyphar.com/go-pathrs` for import grouping.
- **Dependencies**: `golangci-lint` toolchain and listed linter plugins/rules.
- **Integration role**: CI/dev hygiene gate for this vendored library; helps keep wrapper and syscall-boundary code strict.
- **Risks**:
  - Broad linter set can increase maintenance friction on updates.
  - As vendored code, local CI may or may not execute this config depending on repo lint scope.
- **Study notes**: Useful signal for maintainer priorities: security/correctness over minimal linting.

---

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/COPYING`
- **Purpose**: Full Mozilla Public License 2.0 text governing this vendored package.
- **Important symbols/config**:
  - File-level copyleft model (MPL-2.0): modifications to covered files remain MPL when distributed.
  - Patent grant + termination clauses (notably litigation-triggered termination).
  - Allows inclusion in larger works under different terms, with MPL obligations preserved for covered files.
- **Dependencies**: Legal/compliance process rather than code dependency.
- **Integration role**: License provenance artifact required for redistribution/compliance in containerd vendor tree.
- **Risks**:
  - Non-compliance risk if modified covered files are redistributed without required notices/source availability.
  - Teams may misread MPL as project-wide copyleft; scope is primarily per-file.
- **Study notes**: Track any local edits to vendored `go-pathrs` files for downstream attribution and source-offer obligations.

---

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/doc.go`
- **Purpose**: Package doc stub; declares `pathrs` package intent (“bindings for libpathrs”).
- **Important symbols/config**:
  - `package pathrs`.
  - Linux-safe path-resolution framing.
- **Dependencies**: Documentation-level dependency on underlying `libpathrs` concept.
- **Integration role**: Entry-point doc for Go tooling (`go doc`, pkg indexing).
- **Risks**: Minimal; if API grows, doc may become too sparse.
- **Study notes**: Confirms package is a binding/wrapper layer, not pure-Go reimplementation.

---

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/handle_linux.go`
- **Purpose**: Linux-only `Handle` abstraction for already-resolved in-root paths, with controlled reopen operations.
- **Important symbols/config**:
  - Build tag: `//go:build linux`.
  - `type Handle struct { inner *os.File }`.
  - Core APIs: `HandleFromFile`, `Open`, `OpenFile(flags)`, `IntoFile`, `Clone`, `Close`.
  - `OpenFile` delegates to `libpathrs.Reopen` via `fdutils.WithFileFd`.
- **Dependencies**:
  - Internal: `internal/fdutils` (FD duplication/wrapping), `internal/libpathrs` (actual secure reopen primitive).
  - Stdlib: `os`, `fmt`.
- **Integration role**: Post-resolution capability token used by `Root` APIs; enforces “reopen through libpathrs” workflow.
- **Risks**:
  - `IntoFile` returns internal pointer directly; aliasing/lifetime hazards if callers misuse shared FD.
  - Security model can be bypassed if callers perform raw FD ops after unwrap (explicitly warned in comments).
  - TODOs indicate non-atomic ownership transfer semantics are unresolved.
- **Study notes**: `Handle` is intentionally narrow; safest pattern is `Resolve*` -> `Handle.OpenFile` -> operate -> close.

---

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/root_linux.go`
- **Purpose**: Linux-only high-level API for confined filesystem operations inside a trusted root directory tree.
- **Important symbols/config**:
  - Build tag: `//go:build linux`.
  - `type Root struct { inner *os.File }`.
  - Constructors: `OpenRoot(path)`, `RootFromFile`.
  - Resolution/open path: `Resolve`, `ResolveNoFollow`, `Open`, `OpenFile`.
  - Mutation ops: `Create`, `Rename`, `Remove*`, `Mkdir*`, `Mknod`, `Symlink`, `Hardlink`, `Readlink`.
  - Lifecycle/escape hatches: `IntoFile`, `Clone`, `Close`.
  - `Remove` mirrors `os.Remove` error behavior (`unlink` + `rmdir` handling with `ENOTDIR` logic).
- **Dependencies**:
  - Internal: `fdutils` and `libpathrs` for FD-safe syscall bridge.
  - Local helper: `toUnixMode` from `utils_linux.go`.
  - Stdlib: `errors`, `fmt`, `os`, `syscall`.
- **Integration role**: Main facade used by consumers (including container/runtime code) to perform safe in-root FS operations without path traversal escapes.
- **Risks**:
  - Comments note opening roots within attacker-controlled trees is still high risk.
  - `OpenFile` intentionally differs from `os.OpenFile` (`O_CREAT` unsupported); caller assumption mismatch risk.
  - `IntoFile` exposes underlying FD and can undermine safety/lifetime isolation if misused.
  - Complex syscall-flag behavior (nofollow/path semantics) can cause subtle portability/behavior surprises.
- **Study notes**: This file is the behavioral core; map each method to its `libpathrs.InRoot*` primitive when auditing security guarantees.

---

### `sources/virtualization-containers/containerd/vendor/cyphar.com/go-pathrs/utils_linux.go`
- **Purpose**: Convert Go `os.FileMode` to Unix mode bits expected by low-level creation syscalls.
- **Important symbols/config**:
  - Build tag: `//go:build linux`.
  - `toUnixMode(mode os.FileMode, needsType bool) (uint32, error)`.
  - Handles type bits (`S_IF*`) and special bits (`S_ISUID`, `S_ISGID`, `S_ISVTX`).
  - `needsType` forces regular file type when none specified.
- **Dependencies**:
  - `golang.org/x/sys/unix` constants.
  - Stdlib `os`, `fmt`.
- **Integration role**: Shared translator used by `Root.Create/Mkdir/MkdirAll/Mknod` before calling `libpathrs` primitives.
- **Risks**:
  - Unsupported/invalid mode-type combos return error; callers must propagate correctly.
  - Correctness-critical for inode type safety (especially device/node creation paths).
- **Study notes**: Central normalization point for mode handling; good candidate for focused tests across all `os.ModeType` variants.

