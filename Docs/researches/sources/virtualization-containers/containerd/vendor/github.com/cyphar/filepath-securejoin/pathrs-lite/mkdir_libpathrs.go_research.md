# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go

Source group: `group-028835-e45a40ba70fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/README.md`
- **Purpose:** Defines `pathrs-lite` as a minimal pure-Go implementation of core `libpathrs` behavior, meant for migration/compatibility rather than full feature parity.
- **Important symbols/configuration:** `libpathrs` build tag switches backend from pure Go to `libpathrs` CGo-backed path without API changes.
- **Dependencies:** Conceptual dependency on upstream `libpathrs` (`github.com/cyphar/libpathrs`).
- **Integration role:** Serves as vendor-facing contract: same behavior across backends, enabling downstreams to opt into stronger backend later.
- **Risks:** “Functionally equivalent” claim depends on integration tests not shown here; full parity boundaries are unspecified in this excerpt.
- **Study notes:** MPL-2.0 licensing is explicit and important for vendored redistribution/compliance.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/doc.go`
- **Purpose:** Package declaration and high-level package doc for `pathrs` (`pathrs-lite`).
- **Important symbols/configuration:** Build tag `//go:build linux` makes the package Linux-only at compile time.
- **Dependencies:** None beyond package metadata.
- **Integration role:** Establishes package identity and scope (“less complete pure Go implementation” of some `libpathrs` APIs).
- **Risks:** Non-Linux builds must rely on alternate code paths elsewhere in repo.
- **Study notes:** Confirms intent: partial API surface, not full replacement.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir.go`
- **Purpose:** Public `MkdirAll(root, unsafePath, mode)` entrypoint offering race-safer directory creation within a root.
- **Important symbols/configuration:** Opens `root` with `unix.O_PATH|unix.O_DIRECTORY|unix.O_CLOEXEC`; delegates to `MkdirAllHandle`.
- **Dependencies:** `os`, `golang.org/x/sys/unix`, backend-specific `MkdirAllHandle`.
- **Integration role:** Path-based convenience wrapper for callers that do not already hold a root FD.
- **Risks:** Docs note a boundary condition: if attacker can move directories during creation, final tree may end outside intended root, though walk stays constrained while operating.
- **Study notes:** Security posture is stronger than `SecureJoin + os.MkdirAll` split-lookup pattern.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_libpathrs.go`
- **Purpose:** `libpathrs` backend implementation of `MkdirAllHandle`.
- **Important symbols/configuration:** Build tag `//go:build libpathrs`; uses `pathrs.RootFromFile(root)` and `rootRef.MkdirAll(...)`; returns `handle.IntoFile()`.
- **Dependencies:** `cyphar.com/go-pathrs`, `os`.
- **Integration role:** Plugs native `libpathrs` semantics behind stable package API when build tag is enabled.
- **Risks:** Behavior and errors now depend on external `go-pathrs`/`libpathrs` versions; CGo/runtime constraints may apply outside this file.
- **Study notes:** Explicitly advertises safer root anchoring and efficient returned handle reuse.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/mkdir_purego.go`
- **Purpose:** Pure-Go backend implementation of `MkdirAllHandle`.
- **Important symbols/configuration:** Build tag `//go:build linux && !libpathrs`; direct delegation to `internal/gopathrs.MkdirAllHandle`.
- **Dependencies:** `github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs`, `os`.
- **Integration role:** Default Linux backend when `libpathrs` tag is not set.
- **Risks:** Security/correctness fully rely on internal `gopathrs` implementation (not shown in this chunk).
- **Study notes:** API docs are intentionally kept identical to libpathrs variant, reinforcing backend interchangeability.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open.go`
- **Purpose:** Public `OpenInRoot(root, unsafePath)` helper for safe resolution/open relative to trusted root.
- **Important symbols/configuration:** Opens root as `O_PATH|O_DIRECTORY|O_CLOEXEC`, then calls `OpenatInRoot`; returns O_PATH handle.
- **Dependencies:** `os`, `golang.org/x/sys/unix`, backend-specific `OpenatInRoot`.
- **Integration role:** User-facing safer alternative to `SecureJoin + os.OpenFile`.
- **Risks:** Returned O_PATH handle has limited operations; callers must correctly use `Reopen` for usable read/write semantics.
- **Study notes:** Security model avoids TOCTOU window between path resolution and open.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_libpathrs.go`
- **Purpose:** `libpathrs` backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/configuration:** Build tag `//go:build libpathrs`; uses `RootFromFile(...).Resolve(...)`; `Reopen` uses `HandleFromFile(...).OpenFile(flags)`.
- **Dependencies:** `cyphar.com/go-pathrs`, `os`.
- **Integration role:** Provides hardened procfd reopening and root-contained resolution via native backend.
- **Risks:** Depends on correctness/security of external `go-pathrs`; backend-specific behavior drift is possible if versions diverge.
- **Study notes:** CVE-2019-19921 is directly referenced, signaling threat model includes malicious `/proc` mounts in container contexts.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/open_purego.go`
- **Purpose:** Pure-Go backend for `OpenatInRoot` and `Reopen`.
- **Important symbols/configuration:** Build tag `//go:build linux && !libpathrs`; delegates to `internal/gopathrs.OpenatInRoot` and `internal/procfs.ReopenFd`.
- **Dependencies:** internal packages `gopathrs`, `procfs`; `os`.
- **Integration role:** Default non-`libpathrs` Linux implementation matching same exported API.
- **Risks:** Hardened `/proc` reopening claims rely on `internal/procfs` details not visible here.
- **Study notes:** Clear separation of concerns: path resolution logic (`gopathrs`) vs procfd reopen hardening (`procfs`).

