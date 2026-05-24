# Research: sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/handle_linux.go

Source group: `group-035105-3ec316766e5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/.golangci.yml`

**Purpose**
- Defines lint/format policy for vendored `go-pathrs` code quality and consistency.

**Important symbols/configuration**
- `version: "2"` for golangci-lint config schema.
- Enabled linters include security/style/correctness checks (`gosec`, `errorlint`, `exhaustive`, `nilnil`, `wastedassign`, etc.).
- Enabled formatters: `gofumpt`, `goimports`.
- `goimports.local-prefixes: cyphar.com/go-pathrs` keeps internal imports grouped as local module imports.

**Dependencies**
- Depends on `golangci-lint` toolchain and listed linters/formatters being available.

**Integration role**
- Acts as enforcement boundary for coding standards in this vendored subtree; helps preserve upstream style and catch regressions during maintenance.

**Risks**
- Strict linter set can cause CI friction if local tool versions differ.
- Vendor updates may change linter expectations and trigger new warnings.

**Study notes**
- Useful signal that upstream prioritizes defensive/static analysis, aligned with security-sensitive path-resolution code.

---

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/COPYING`

**Purpose**
- Full text of Mozilla Public License 2.0 governing this library.

**Important symbols/configuration**
- Core obligations: keep notices, provide source for covered executable distribution, preserve MPL terms for covered files.
- Defines patent grant/termination conditions and disclaimer/limitation clauses.
- Secondary-license compatibility rules are explicitly described.

**Dependencies**
- Legal dependency, not code-level; referenced by SPDX headers in source files.

**Integration role**
- Establishes redistribution/modification terms for vendored code inside Podman source tree.

**Risks**
- Compliance risk if downstream redistribution omits required notices/source-availability conditions.
- Patent-termination clause can matter for litigating entities.

**Study notes**
- MPL is file-level copyleft; modifications to covered files stay under MPL, larger combined works can remain under other terms.

---

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/doc.go`

**Purpose**
- Package doc stub for `pathrs`.

**Important symbols/configuration**
- Declares package-level description: Go bindings for `libpathrs` (safe path resolution on Linux).
- `package pathrs`.

**Dependencies**
- Implicitly tied to `libpathrs` C library/bindings.

**Integration role**
- Entry-point documentation for API consumers and Go doc tooling.

**Risks**
- Minimal; only risk is documentation drift if implementation scope changes.

**Study notes**
- Confirms package intent is Linux-safe path resolution wrappers, not a generic cross-platform path library.

---

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/handle_linux.go`

**Purpose**
- Defines `Handle`, a resolved-path reference object, and operations to reopen/clone/close it.

**Important symbols/configuration**
- Build tag: `//go:build linux`.
- `type Handle struct { inner *os.File }`.
- `HandleFromFile`: duplicates fd via `fdutils.DupFile`.
- `Open`/`OpenFile`: reopen through `libpathrs.Reopen`, returning usable `*os.File`.
- `IntoFile`: exposes underlying file directly (non-copy).
- `Clone` and `Close`.

**Dependencies**
- `cyphar.com/go-pathrs/internal/fdutils` for fd duplication/fd callback helpers.
- `cyphar.com/go-pathrs/internal/libpathrs` for secure reopen syscall wrapper.
- Go `os`, `fmt`.

**Integration role**
- Intermediate capability token returned by `Root.Resolve*`; separates safe resolution from subsequent file-open intent.

**Risks**
- `IntoFile` shares internal fd lifetime; misuse can break invariants or cause double-close/lifetime confusion.
- Comments warn security model depends on using libpathrs APIs for relevant operations.
- TODO notes indicate non-atomic ownership transfer concerns (`IntoFile` not clearing `inner`).

**Study notes**
- API intentionally distinguishes O_PATH-like handle from reopened functional fd; this is central to safe-by-construction usage.

---

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/root_linux.go`

**Purpose**
- Core high-level API for rooted filesystem operations constrained to a `Root` directory tree.

**Important symbols/configuration**
- Build tag: Linux-only.
- `type Root struct { inner *os.File }`.
- Constructors: `OpenRoot`, `RootFromFile`.
- Resolution/open path APIs: `Resolve`, `ResolveNoFollow`, `Open`, `OpenFile`.
- Mutations: `Create`, `Rename`, `RemoveDir`, `RemoveFile`, `Remove`, `RemoveAll`, `Mkdir`, `MkdirAll`, `Mknod`, `Symlink`, `Hardlink`.
- Query: `Readlink`.
- Lifecycle/unwrapping: `IntoFile`, `Clone`, `Close`.
- `Remove` mirrors `os.Remove` behavior by trying unlink then rmdir and handling `ENOTDIR`.

**Dependencies**
- Internal: `fdutils`, `libpathrs`.
- Standard: `os`, `errors`, `fmt`, `syscall`.
- `toUnixMode` helper from `utils_linux.go`.

**Integration role**
- Main boundary object for container/runtime-safe path operations without path traversal escapes; maps close to `os` API semantics while routing through `libpathrs`.

**Risks**
- Security assumptions rely on callers avoiding raw fd operations after `IntoFile`.
- `OpenFile` intentionally diverges from `os.OpenFile` (`O_CREAT` unsupported); misuse can cause behavioral surprises.
- `Root` created inside attacker-controlled trees is explicitly warned as high risk despite protections.
- Similar `IntoFile` ownership/lifetime TODO concerns as `Handle`.

**Study notes**
- Design goal is ergonomic parity with `os` while preserving rooted resolution guarantees and reducing syscall/cgo overhead where possible.

---

## FILE: `sources/virtualization-containers/podman/vendor/cyphar.com/go-pathrs/utils_linux.go`

**Purpose**
- Converts Go `os.FileMode` to Unix mode bits for syscalls used by rooted operations.

**Important symbols/configuration**
- `toUnixMode(mode os.FileMode, needsType bool) (uint32, error)`.
- Maps `os.ModeType` variants to `unix.S_IF*` constants.
- Applies special bits: `S_ISUID`, `S_ISGID`, `S_ISVTX`.
- `needsType` forces regular file type bit (`S_IFREG`) when no explicit type provided.

**Dependencies**
- `golang.org/x/sys/unix`.
- Standard `os`, `fmt`.

**Integration role**
- Shared low-level translation layer used by `Create`/`Mkdir*`/`Mknod` paths in `Root` APIs.

**Risks**
- Unknown or unsupported `ModeType` combinations return error; callers must propagate/handle correctly.
- Type mapping correctness is critical for node creation semantics.

**Study notes**
- Function is intentionally branch-heavy (`nolint:cyclop`) because it encodes full mode translation policy in one place.

