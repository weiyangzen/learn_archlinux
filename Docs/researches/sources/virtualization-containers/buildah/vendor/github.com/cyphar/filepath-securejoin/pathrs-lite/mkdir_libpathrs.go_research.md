# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go

Source group: `group-027664-aefe75cfc6b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/README.md`
- **Purpose:** Defines `pathrs-lite` as a minimal pure-Go subset of `libpathrs`, aimed at safe migration and compatibility for Go projects.
- **Important symbols/config:** Build tag `libpathrs` switches backend from pure-Go to direct `libpathrs` usage while preserving API behavior.
- **Dependencies:** Conceptually depends on upstream `libpathrs` project/API parity.
- **Integration role:** Serves as contract documentation: same exposed behavior across backends, with integration tests claimed to enforce equivalence.
- **Risks:** “Functionally equivalent” guarantee relies on test coverage; backend differences could surface in edge cases not tested.
- **Study notes:** Licensing is MPL-2.0 for most of this subpackage; check top-level `COPYING.md`/`LICENSE.MPL-2.0` when auditing redistribution/compliance.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/doc.go`
- **Purpose:** Package-level doc stub for Linux-only `pathrs` package.
- **Important symbols/config:** `//go:build linux`; package name is `pathrs`.
- **Dependencies:** None at code level.
- **Integration role:** Anchors package docs and Linux scoping for all implementation files.
- **Risks:** Non-Linux builds exclude this package path.
- **Study notes:** Confirms intentional scope: “less complete pure Go implementation” of selected `libpathrs` APIs.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir.go`
- **Purpose:** Public `MkdirAll(root, unsafePath, mode)` entrypoint for race-safer directory creation within a root.
- **Important symbols/config:** Opens `root` with `unix.O_PATH|unix.O_DIRECTORY|unix.O_CLOEXEC`, then delegates to `MkdirAllHandle`.
- **Dependencies:** `os`, `golang.org/x/sys/unix`, and whichever backend provides `MkdirAllHandle`.
- **Integration role:** Path-based convenience wrapper bridging caller input to fd-based secure API.
- **Risks:** Security guarantee is bounded: docs note attacker may still relocate created tree; guarantee is about traversal behavior during creation.
- **Study notes:** Handle close errors are intentionally ignored (`nolint:errcheck`) as non-critical.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go`
- **Purpose:** `libpathrs` backend for `MkdirAllHandle`.
- **Important symbols/config:** `//go:build libpathrs`; uses `pathrs.RootFromFile(root)` then `rootRef.MkdirAll(...)`; returns `handle.IntoFile()`.
- **Dependencies:** `cyphar.com/go-pathrs`, `os`.
- **Integration role:** Native/lib-backed implementation selected at build time.
- **Risks:** Runtime behavior depends on CGO/lib availability and upstream library semantics.
- **Study notes:** API emphasizes returned handle efficiency and race reduction versus re-resolving path post-create.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_purego.go`
- **Purpose:** Pure-Go backend for `MkdirAllHandle`.
- **Important symbols/config:** `//go:build linux && !libpathrs`; direct passthrough to `gopathrs.MkdirAllHandle`.
- **Dependencies:** `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs`, `os`.
- **Integration role:** Default Linux implementation when `libpathrs` tag is not set.
- **Risks:** Correctness/security properties depend on internal `gopathrs` implementation details (not visible here).
- **Study notes:** Public API shape is kept identical across backends.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open.go`
- **Purpose:** Public `OpenInRoot(root, unsafePath)` for race-safer in-root resolution/opening.
- **Important symbols/config:** Root opened as O_PATH directory (`O_PATH|O_DIRECTORY|O_CLOEXEC`), then delegated to `OpenatInRoot`.
- **Dependencies:** `os`, `golang.org/x/sys/unix`, backend `OpenatInRoot`.
- **Integration role:** String-root convenience API for secure open workflow.
- **Risks:** Returned file is O_PATH only; callers must explicitly `Reopen` for regular I/O.
- **Study notes:** Docs explicitly contrast with insecure `SecureJoin` + later `OpenFile` TOCTOU pattern.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_libpathrs.go`
- **Purpose:** `libpathrs` backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/config:** `//go:build libpathrs`; `RootFromFile(...).Resolve(...)`; `HandleFromFile(...).OpenFile(flags)`.
- **Dependencies:** `cyphar.com/go-pathrs`, `os`.
- **Integration role:** Provides hardened fd reopen path and root-relative resolution via upstream library.
- **Risks:** If upstream behavior changes, wrapper behavior changes with it; still dependent on correct `/proc` hardening in library internals.
- **Study notes:** Reopen docs call out `/proc` attack model and cite CVE-2019-19921 context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_purego.go`
- **Purpose:** Pure-Go backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/config:** `//go:build linux && !libpathrs`; uses `gopathrs.OpenatInRoot` and `procfs.ReopenFd`.
- **Dependencies:** internal `gopathrs`, internal `procfs`, `os`.
- **Integration role:** Default backend matching public API when `libpathrs` tag is absent.
- **Risks:** Security posture depends on internal `procfs.ReopenFd` hardening quality for `/proc/self/fd` reopening.
- **Study notes:** Mirrors libpathrs backend surface, preserving compile-time switchability without caller code changes.

