# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go

Source group: `group-037276-967a1306559c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/README.md`
- **Purpose**: Defines `pathrs-lite` as a minimal pure-Go subset of `libpathrs`, meant for safe migration rather than full feature parity.
- **Important symbols/configuration**: `libpathrs` build tag switches backend from pure Go to direct `libpathrs` usage with intended functional equivalence.
- **Dependencies**: Conceptual dependency on upstream `libpathrs` design/API behavior; licensing references `COPYING.md` and `LICENSE.MPL-2.0`.
- **Integration role**: Serves as compatibility/migration layer for consumers (including downstreams that may not want cgo by default).
- **Risks**: Backend-switch behavior relies on integration-test coverage for equivalence; divergence risk exists if upstream APIs evolve.
- **Study notes**: Key architectural idea is “same API surface, selectable backend at build time.”

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/doc.go`
- **Purpose**: Package-level documentation and Linux build scoping for `pathrs-lite`.
- **Important symbols/configuration**: `//go:build linux`; package name `pathrs`; states it is less complete than `libpathrs`.
- **Dependencies**: Ties package identity to Linux-only compilation path.
- **Integration role**: Establishes platform contract for all exported APIs in this subpackage.
- **Risks**: Non-Linux builds must rely on alternate code paths elsewhere in the parent project.
- **Study notes**: Confirms this vendored component is intentionally Linux-targeted.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir.go`
- **Purpose**: Exposes `MkdirAll(root, unsafePath, mode)` as a race-safer alternative to `os.MkdirAll` with root confinement semantics.
- **Important symbols/configuration**: Opens `root` with `O_PATH|O_DIRECTORY|O_CLOEXEC`; delegates to `MkdirAllHandle`.
- **Dependencies**: `os`, `golang.org/x/sys/unix`, and whichever backend implements `MkdirAllHandle`.
- **Integration role**: User-facing convenience wrapper for path-safe directory creation from root path string.
- **Risks**: Security guarantee is scoped: comments explicitly acknowledge attacker-induced moves can relocate created tree, though traversal outside creation walk is avoided.
- **Study notes**: Wrapper pattern centralizes FD-based safety logic in handle variant.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go`
- **Purpose**: `libpathrs`-tag backend implementation of `MkdirAllHandle`.
- **Important symbols/configuration**: Build tag `libpathrs`; `pathrs.RootFromFile`; `rootRef.MkdirAll`; returns `handle.IntoFile()`.
- **Dependencies**: `cyphar.com/go-pathrs` and `os`.
- **Integration role**: Fast path using upstream library primitives when enabled at build time.
- **Risks**: Behavior/security inherits upstream `go-pathrs`; vendored consumer must trust external ABI/API stability.
- **Study notes**: Handle-return API is central for race-minimized post-create access.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_purego.go`
- **Purpose**: Pure-Go backend implementation of `MkdirAllHandle` when `libpathrs` tag is absent.
- **Important symbols/configuration**: Build tag `linux && !libpathrs`; delegates to `internal/gopathrs.MkdirAllHandle`.
- **Dependencies**: Internal package `pathrs-lite/internal/gopathrs`.
- **Integration role**: Default backend for Linux builds without `libpathrs`.
- **Risks**: Security and correctness depend on internal implementation parity with libpathrs backend.
- **Study notes**: Thin delegation file; real algorithm is in `internal/gopathrs`.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open.go`
- **Purpose**: Exposes `OpenInRoot(root, unsafePath)` for safer root-confined resolution/open than `SecureJoin + os.OpenFile`.
- **Important symbols/configuration**: Root opened as `O_PATH|O_DIRECTORY|O_CLOEXEC`; delegates to `OpenatInRoot`.
- **Dependencies**: `os`, `golang.org/x/sys/unix`, backend-specific `OpenatInRoot`.
- **Integration role**: Public entrypoint for secure path resolution via path root string.
- **Risks**: Returned handle is `O_PATH`; callers must explicitly `Reopen` for normal I/O, and misuse may cause confusion.
- **Study notes**: Mirrors `mkdir.go` structure: string-root wrapper over FD-root primitive.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_libpathrs.go`
- **Purpose**: `libpathrs` backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/configuration**: `RootFromFile(...).Resolve(...)`; `HandleFromFile(...).OpenFile(flags)`.
- **Dependencies**: `cyphar.com/go-pathrs`, `os`.
- **Integration role**: Provides hardened resolve and reopen semantics through upstream library (including `/proc` hardening context mentioned in docs).
- **Risks**: Security assurances for reopen depend on upstream implementation details not shown here.
- **Study notes**: Addresses known class of `/proc/self/fd` attacks (CVE reference in comments), indicating threat-model awareness for container contexts.

### `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_purego.go`
- **Purpose**: Pure-Go backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/configuration**: Build tag `linux && !libpathrs`; `gopathrs.OpenatInRoot`; `procfs.ReopenFd`.
- **Dependencies**: `internal/gopathrs`, `internal/procfs`, `os`.
- **Integration role**: Default non-`libpathrs` implementation preserving same exported API.
- **Risks**: Reopen hardening quality depends on internal `procfs` correctness; parity with libpathrs backend must be maintained.
- **Study notes**: Internal package split suggests separation of pathname resolution logic vs `/proc` safety logic.



