# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go

Source group: `group-035200-4edf031d627e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/README.md`
- **Purpose**: Defines `pathrs-lite` as a minimal pure-Go implementation of core `libpathrs` behavior, intended as a migration bridge rather than full replacement.
- **Important configuration**: `libpathrs` build tag switches implementation from pure Go to direct `libpathrs` backend at build time.
- **Dependencies**: Conceptual dependency on upstream [`libpathrs`](https://github.com/cyphar/libpathrs); claims backend functional equivalence with integration tests.
- **Integration role**: Gives downstreams a stable API surface while allowing gradual adoption of CGo-backed `libpathrs` without user-visible behavior change.
- **Risks**: “Minimal” scope implies missing full `libpathrs` feature set; consumers may assume parity beyond documented core APIs.
- **Study notes**: Licensing is MPL-2.0 for most of subpackage; cross-check top-level `COPYING.md` and `LICENSE.MPL-2.0` for redistribution constraints.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/doc.go`
- **Purpose**: Package doc entrypoint; declares package `pathrs` and positions it as a less complete pure-Go subset of `libpathrs`.
- **Important configuration**: `//go:build linux` means package docs and package file are Linux-only build context.
- **Dependencies**: Documentation link to `libpathrs`.
- **Integration role**: Establishes package identity (`pathrs`) used by all wrappers in this directory.
- **Risks**: Linux constraint can surprise cross-platform consumers if not gated upstream.
- **Study notes**: SPDX/MPL headers are consistent with README licensing statement.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir.go`
- **Purpose**: Exposes `MkdirAll(root, unsafePath, mode)` as race-safer alternative to `securejoin + os.MkdirAll`.
- **Important symbols**: `MkdirAll`; opens `root` with `O_PATH|O_DIRECTORY|O_CLOEXEC`, delegates to `MkdirAllHandle`.
- **Dependencies**: `os`, `golang.org/x/sys/unix`, and backend-specific `MkdirAllHandle`.
- **Integration role**: Path-based convenience API layered over handle-based secure primitive.
- **Risks**: Comment notes attacker may still relocate directories such that final tree ends outside original root, though traversal avoids walking outside constructed tree at operation time.
- **Study notes**: Explicitly prefers `MkdirAllHandle` when caller needs resulting directory handle or stronger root binding.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go`
- **Purpose**: `libpathrs`-tag backend implementation of `MkdirAllHandle`.
- **Important configuration**: `//go:build libpathrs` selects CGo-backed pathrs library path.
- **Important symbols**: `MkdirAllHandle(root *os.File, unsafePath string, mode os.FileMode)`.
- **Dependencies**: `cyphar.com/go-pathrs` (`RootFromFile`, `MkdirAll`, `IntoFile`).
- **Integration role**: Adapter from local API to upstream handle/root abstractions; returns `*os.File` for caller interoperability.
- **Risks**: Behavior depends on external library compatibility/versioning; close errors intentionally ignored.
- **Study notes**: Documentation emphasizes efficiency and near race-free returned handle acquisition versus post-creation re-lookup.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_purego.go`
- **Purpose**: Pure-Go backend implementation of `MkdirAllHandle`.
- **Important configuration**: `//go:build linux && !libpathrs` selects fallback when `libpathrs` tag absent.
- **Important symbols**: Delegating wrapper `MkdirAllHandle(...)`.
- **Dependencies**: `internal/gopathrs` implementation package.
- **Integration role**: Keeps public API stable while swapping backend via build tags.
- **Risks**: Any semantic drift between `gopathrs` and `go-pathrs` backends would break “equivalent backend” assumption.
- **Study notes**: File is intentionally thin; core logic lives in internal package.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open.go`
- **Purpose**: Exposes `OpenInRoot(root, unsafePath)` for safe in-root path resolution/open.
- **Important symbols**: `OpenInRoot`; opens root as O_PATH directory and delegates to `OpenatInRoot`.
- **Dependencies**: `os`, `golang.org/x/sys/unix`, backend-specific `OpenatInRoot`.
- **Integration role**: String-root convenience entrypoint mirroring `MkdirAll` pattern.
- **Risks**: Returned handle is O_PATH-only; misuse without `Reopen` can lead to failed operations if caller expects regular I/O handle.
- **Study notes**: Security rationale explicitly contrasts with unsafe TOCTOU window in `SecureJoin` then `os.OpenFile`.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_libpathrs.go`
- **Purpose**: `libpathrs`-tag backend for `OpenatInRoot` and `Reopen`.
- **Important configuration**: `//go:build libpathrs`.
- **Important symbols**: `OpenatInRoot(root, unsafePath)`, `Reopen(file, flags)`.
- **Dependencies**: `cyphar.com/go-pathrs` (`RootFromFile`, `Resolve`, `HandleFromFile`, `OpenFile`).
- **Integration role**: Implements secure root-relative lookup and hardened fd reopen via upstream abstractions.
- **Risks**: Reopen safety depends on upstream hardening correctness against malicious `/proc` setups (CVE-2019-19921 class).
- **Study notes**: `Reopen` is not simple `/proc/self/fd` open; wraps extra validation via pathrs handle model.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_purego.go`
- **Purpose**: Pure-Go backend for `OpenatInRoot` and `Reopen`.
- **Important configuration**: `//go:build linux && !libpathrs`.
- **Important symbols**: `OpenatInRoot` delegates to `internal/gopathrs`; `Reopen` delegates to `internal/procfs.ReopenFd`.
- **Dependencies**: `internal/gopathrs`, `internal/procfs`.
- **Integration role**: Provides no-CGo implementation path preserving exported API and semantics.
- **Risks**: Security parity with libpathrs backend relies on internal implementations; procfs hardening correctness is critical.
- **Study notes**: Maintains same API contract/comments as libpathrs version, indicating intended behavioral equivalence across build modes.

