# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go

Source group: `group-033272-9d336c59a2b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/README.md`
- **Purpose**: Defines `pathrs-lite` as a minimal pure-Go subset of `libpathrs`, mainly to help Go projects transition safely.
- **Important symbols/config**: `libpathrs` build tag switches backend from pure Go to direct `libpathrs` usage while keeping API behavior equivalent.
- **Dependencies**: Conceptual dependency on upstream [`libpathrs`](https://github.com/cyphar/libpathrs).
- **Integration role**: Vendor-facing compatibility layer in Moby’s dependency tree; lets downstreams adopt stronger path safety without immediate CGO commitment.
- **Risks**: Assumes functional equivalence between backends; any divergence would be security-sensitive for path resolution logic.
- **Study notes**: License is MPL-2.0 for most of subpackage; check top-level `COPYING.md`/`LICENSE.MPL-2.0` and per-file headers.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/doc.go`
- **Purpose**: Package doc entry point; states this is a less complete pure-Go implementation of some `libpathrs` APIs.
- **Important symbols/config**: `//go:build linux`; package name is `pathrs`.
- **Dependencies**: Documentation reference to `libpathrs`.
- **Integration role**: Establishes Linux-only scope and package identity in generated docs.
- **Risks**: Non-Linux builds won’t include this package surface from these files.
- **Study notes**: Treat as package contract statement, not behavioral logic.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir.go`
- **Purpose**: Exposes `MkdirAll(root, unsafePath, mode)` as race-safer alternative to `SecureJoin + os.MkdirAll`.
- **Important symbols/config**: Opens `root` with `unix.O_PATH|unix.O_DIRECTORY|unix.O_CLOEXEC`; delegates to `MkdirAllHandle`.
- **Dependencies**: `os`, `golang.org/x/sys/unix`, plus backend-selected `MkdirAllHandle`.
- **Integration role**: String-root convenience API that normalizes callers onto handle-based safe implementation.
- **Risks**: Doc notes edge case: if attacker can move directories, final tree may end up outside original root despite safer traversal guarantees.
- **Study notes**: Core pattern is “open trusted root fd first, then operate by fd-relative APIs”.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go`
- **Purpose**: `libpathrs` backend implementation of `MkdirAllHandle`.
- **Important symbols/config**: `//go:build libpathrs`; uses `pathrs.RootFromFile`, `rootRef.MkdirAll`, `handle.IntoFile()`.
- **Dependencies**: `cyphar.com/go-pathrs`, `os`.
- **Integration role**: Direct bridge to upstream hardened implementation when build tag enabled.
- **Risks**: Correctness/security depend on external library semantics and version behavior.
- **Study notes**: Returns O_PATH-style handle to created target directory, enabling efficient follow-up operations.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_purego.go`
- **Purpose**: Pure-Go backend implementation of `MkdirAllHandle`.
- **Important symbols/config**: `//go:build linux && !libpathrs`; direct call to `gopathrs.MkdirAllHandle`.
- **Dependencies**: internal `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs`.
- **Integration role**: Default Linux path when `libpathrs` tag is absent.
- **Risks**: Security guarantees hinge on internal `gopathrs` parity with libpathrs behavior.
- **Study notes**: Thin adapter file; real logic is intentionally centralized in internal package.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open.go`
- **Purpose**: Exposes `OpenInRoot(root, unsafePath)` for safer constrained path open.
- **Important symbols/config**: Opens root fd with `O_PATH|O_DIRECTORY|O_CLOEXEC`; delegates to `OpenatInRoot`.
- **Dependencies**: `os`, `golang.org/x/sys/unix`, backend-selected `OpenatInRoot`.
- **Integration role**: High-level string-root API for safe path resolution/open inside trusted root.
- **Risks**: Returned fd is intentionally `O_PATH`; misuse possible if callers expect read/write semantics without `Reopen`.
- **Study notes**: Security model avoids TOCTOU window of `SecureJoin` then separate open.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_libpathrs.go`
- **Purpose**: `libpathrs` backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/config**: `//go:build libpathrs`; uses `RootFromFile().Resolve()` and `HandleFromFile().OpenFile(flags)`.
- **Dependencies**: `cyphar.com/go-pathrs`, `os`.
- **Integration role**: Provides hardened open/resolve and safe fd reopening via upstream primitives.
- **Risks**: Reopen security assumes underlying anti-procfs-trick hardenings are correct (CVE-2019-19921 class).
- **Study notes**: `Reopen` is explicit mitigation for unsafe `/proc` configurations in container contexts.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_purego.go`
- **Purpose**: Pure-Go backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/config**: `//go:build linux && !libpathrs`; delegates to `gopathrs.OpenatInRoot` and `procfs.ReopenFd`.
- **Dependencies**: internal `gopathrs`, internal `procfs`, `os`.
- **Integration role**: Default Linux implementation without `libpathrs`; mirrors API shape of libpathrs backend.
- **Risks**: Security and compatibility rely on correctness of internal `procfs` and `gopathrs` hardening logic.
- **Study notes**: Backend split keeps call sites stable while allowing runtime package consumers to choose build strategy via tags.

