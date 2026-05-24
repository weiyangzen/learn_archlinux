# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go

Source group: `group-037094-286f10d07273`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/README.md`
- **Purpose:** Defines `pathrs-lite` as a minimal pure-Go subset of `libpathrs`, aimed at transitional adoption in Go projects.
- **Important symbols/configuration:** Documents `libpathrs` build tag behavior: same API surface can swap to direct `libpathrs` backend at build time.
- **Dependencies:** Conceptual dependency on upstream `libpathrs` project and this repo’s top-level licensing files.
- **Integration role:** Serves as contract/documentation for vendored consumers (like `runc`) that secure path operations can run pure-Go or `libpathrs` with equivalent behavior.
- **Risks:** Backend equivalence is asserted but depends on tests not shown here; downstreams may assume full `libpathrs` feature parity though README says it is intentionally incomplete.
- **Study notes:** Key migration premise is “same behavior, backend swappable via build tag,” which explains dual-file implementations throughout package.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/doc.go`
- **Purpose:** Package-level documentation and Linux build constraint for package `pathrs`.
- **Important symbols/configuration:** `//go:build linux`; package name is `pathrs` even though directory is `pathrs-lite`.
- **Dependencies:** No runtime deps; links conceptually to `libpathrs`.
- **Integration role:** Sets platform scope and package identity for all secure path helpers used by callers.
- **Risks:** Linux-only; non-Linux builds must rely on other codepaths or fail if referenced.
- **Study notes:** Confirms design intent: partial API coverage, not full `libpathrs` clone.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir.go`
- **Purpose:** Exposes `MkdirAll(root, unsafePath, mode)` wrapper using a root path string.
- **Important symbols/configuration:** Opens `root` with `unix.O_PATH|unix.O_DIRECTORY|unix.O_CLOEXEC`; delegates to `MkdirAllHandle`.
- **Dependencies:** `os`, `golang.org/x/sys/unix`, internal `MkdirAllHandle` implementation selected by build tags.
- **Integration role:** User-facing convenience API for race-safer directory creation inside a trusted root boundary.
- **Risks:** Comment admits attacker may still relocate in-tree dirs so final placement can drift; safety guarantee is about lookup not escaping during traversal.
- **Study notes:** This file is glue; real behavior/security details live in `MkdirAllHandle` backend files.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go`
- **Purpose:** `libpathrs` backend for `MkdirAllHandle`.
- **Important symbols/configuration:** `//go:build libpathrs`; `pathrs.RootFromFile(root)` then `rootRef.MkdirAll(...)`; returns `handle.IntoFile()`.
- **Dependencies:** External module `cyphar.com/go-pathrs`, `os`.
- **Integration role:** High-assurance path resolution/creation path when tag-enabled, preserving same public API as pure-Go variant.
- **Risks:** Runtime behavior/security inherited from linked C/Rust-backed library semantics; vendoring/build environment must provide compatible dependency.
- **Study notes:** Demonstrates abstraction seam: this package is mostly an adapter around a `Root`/`Handle` model.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_purego.go`
- **Purpose:** Pure-Go backend for `MkdirAllHandle` when `libpathrs` tag is absent.
- **Important symbols/configuration:** `//go:build linux && !libpathrs`; delegates to `internal/gopathrs.MkdirAllHandle`.
- **Dependencies:** `os`; internal package `.../internal/gopathrs`.
- **Integration role:** Default backend in typical Linux builds, keeping same API contract without external `libpathrs`.
- **Risks:** Security/correctness concentrated in internal implementation not shown; divergence risk versus `libpathrs` despite claimed equivalence.
- **Study notes:** Minimal wrapper indicates internal package is the core pure-Go engine.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open.go`
- **Purpose:** Exposes `OpenInRoot(root, unsafePath)` using root path string.
- **Important symbols/configuration:** Opens root as `O_PATH|O_DIRECTORY|O_CLOEXEC`; delegates to `OpenatInRoot`.
- **Dependencies:** `os`, `golang.org/x/sys/unix`, backend-selected `OpenatInRoot`.
- **Integration role:** Safe entry-point for resolving untrusted paths beneath a trusted root and returning an `O_PATH` handle.
- **Risks:** `O_PATH` handle is intentionally limited; callers must correctly use `Reopen` for actual I/O or may misuse fd semantics.
- **Study notes:** Same wrapper pattern as mkdir: path-string convenience converted early to directory fd capability model.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_libpathrs.go`
- **Purpose:** `libpathrs` backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/configuration:** `//go:build libpathrs`; `RootFromFile(...).Resolve(...)`; `HandleFromFile(...).OpenFile(flags)`.
- **Dependencies:** `cyphar.com/go-pathrs`, `os`.
- **Integration role:** Provides secure resolution and hardened reopen via backend primitives, including mitigation context for unsafe `/proc` mounts.
- **Risks:** Correctness depends on backend library guarantees and host `/proc` behavior assumptions; caller-supplied `flags` still control access mode.
- **Study notes:** Mentions CVE-2019-19921 rationale; this is a security-hardening hotspot.

### `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_purego.go`
- **Purpose:** Pure-Go backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/configuration:** `//go:build linux && !libpathrs`; delegates to `internal/gopathrs.OpenatInRoot` and `internal/procfs.ReopenFd`.
- **Dependencies:** `os`; internal `gopathrs` and `procfs`.
- **Integration role:** Default Linux path-resolution and fd-reopen implementation when external backend is not selected.
- **Risks:** Security-hardening for `/proc` reopen is entirely in internal/procfs code not shown; auditing should focus there.
- **Study notes:** Mirrors libpathrs backend API exactly, enabling compile-time backend swap with no caller changes.

