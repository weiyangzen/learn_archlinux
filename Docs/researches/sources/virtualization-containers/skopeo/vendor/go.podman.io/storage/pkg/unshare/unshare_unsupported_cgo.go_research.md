# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported_cgo.go

Source group: `group-037592-c56b62824144`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/getenv_linux_cgo.go`
- **Purpose:** Linux+cgo-specific env lookup using C `getenv(3)`.
- **Important symbols/config:** Build tag `linux && cgo`; `getenv(name string) string`; uses `C.CString`, `C.free`, `C.getenv`, `C.GoString`.
- **Dependencies:** cgo, libc (`stdlib.h`), `unsafe`.
- **Integration role:** Ensures env reads come from C-side process environment, matching behavior when C constructor code mutates env.
- **Risks:** Cannot distinguish unset vs empty value; cgo/unsafe overhead; relies on libc env semantics.
- **Study notes:** Compare with nocgo variant to understand why env source differs by build mode.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/getenv_linux_nocgo.go`
- **Purpose:** Linux without cgo env lookup.
- **Important symbols/config:** Build tag `linux && !cgo`; `getenv` delegates to `os.Getenv`.
- **Dependencies:** Go stdlib `os`.
- **Integration role:** Keeps shared callers (`getRootlessUID/GID`) portable when cgo is disabled.
- **Risks:** Behavior may differ from C env if native code mutates environment (not relevant in nocgo path).
- **Study notes:** This is the fallback shim paired with `getenv_linux_cgo.go`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare.c`
- **Purpose:** Linux low-level startup helper for namespace unshare + reexec before Go code continues.
- **Important symbols/config:** `_containers_unshare()` entrypoint; env protocol `_Containers-*`; `containers_reexec`; `try_bindfd`; `copy_self_proc_exe`; fallback macro defs for older libc/kernel headers; proc sys checks for userns (`/proc/sys/user/max_user_namespaces`, `/proc/sys/kernel/unprivileged_userns_clone`).
- **Dependencies:** Linux syscalls/APIs (`unshare`, `setresuid/gid`, `fexecve`, `mount`, `memfd_create`, `/proc`); C runtime.
- **Integration role:** Triggered by cgo constructor; performs privileged sequencing (create userns first, sync with parent through pipes, optional session/group/ctty setup, then reexec from sealed fd).
- **Risks:** `_exit(1)` hard-fails on many errors; heavy reliance on `/proc` and kernel features; temporary mount/file operations are sensitive; memory from `parse_proc_stringlist` intentionally not freed before `fexecve`.
- **Study notes:** Core handshake is parent Go `Cmd.Start()` <-> child C `_containers_unshare()` via fd numbers passed in env.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare.go`
- **Purpose:** Shared helper for resolving home directory with rootless UID awareness.
- **Important symbols/config:** `lookupHomeDir = sync.OnceValues(...)`; `HomeDir()`.
- **Dependencies:** `os`, `os/user`, `sync`, `GetRootlessUID()`.
- **Integration role:** Provides stable HOME resolution even when env is absent, using user lookup for the mapped/rootless identity.
- **Risks:** `os/user` lookup can fail in minimal NSS/container environments.
- **Study notes:** `sync.OnceValues` caches both value and error, avoiding repeated NSS lookups.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_cgo.go`
- **Purpose:** Wire C constructor into Go init flow for linux/freebsd cgo (non-gccgo).
- **Important symbols/config:** Build tag `(linux && cgo && !gccgo) || (freebsd && cgo)`; C constructor `init()` calls `_containers_unshare()`.
- **Dependencies:** cgo and platform C file (`unshare.c` or `unshare_freebsd.c`).
- **Integration role:** Automatic pre-Go-main execution point for namespace/session setup.
- **Risks:** Constructor side effects happen very early and can be hard to debug.
- **Study notes:** This file contains no Go logic; it is lifecycle glue.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_darwin.go`
- **Purpose:** Darwin implementation stub for API compatibility.
- **Important symbols/config:** `IsRootless()` always `true`; `MaybeReexecUsingUserNamespace` no-op; mapping getter returns nils.
- **Dependencies:** `os`, runtime-spec mappings type, `idtools.ParseIDMap`.
- **Integration role:** Lets callers compile/run on macOS while skipping Linux namespace mechanics.
- **Risks:** Many functions are placeholders; callers must tolerate no namespace/mapping functionality.
- **Study notes:** Only `ParseIDMappings` has real behavior.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_freebsd.c`
- **Purpose:** FreeBSD C-side startup sync helper (no Linux unshare logic).
- **Important symbols/config:** `_containers_unshare_parse_envint`; `_containers_unshare()` handles pid pipe, continue pipe, `setsid`, `setpgrp`, `ctty`.
- **Dependencies:** FreeBSD libc/syscalls, ioctl/tty APIs.
- **Integration role:** Child-side counterpart to FreeBSD Go `Cmd.Start()` synchronization.
- **Risks:** `_exit(1)` on protocol/setup failures; depends on fd/env contract correctness.
- **Study notes:** Functionally a reduced subset of Linux C helper.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_freebsd.go`
- **Purpose:** FreeBSD process wrapper around `reexec.Command` with startup synchronization hooks.
- **Important symbols/config:** `Cmd` fields (`Setsid`, `Setpgrp`, `Ctty`, `Hook`); `Start`, `Run`, `ExecRunnable`; `CombinedOutput`/`Output` unimplemented.
- **Dependencies:** `reexec`, `os/exec`, pipes, signals/wait status via `syscall`, `logrus`.
- **Integration role:** Parent-side controller that passes fd/env instructions consumed by `unshare_freebsd.c`.
- **Risks:** Missing `CombinedOutput`/`Output`; partial feature parity versus Linux (no ID map handling).
- **Study notes:** Pattern mirrors Linux flow but excludes user namespace mapping complexity.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_gccgo.go`
- **Purpose:** gccgo-specific cgo constructor retention workaround.
- **Important symbols/config:** Build tag `linux && cgo && gccgo`; exported `AlwaysFalse`; `init()` references `C.init()` under impossible branch.
- **Dependencies:** gccgo/linker behavior, cgo constructor.
- **Integration role:** Forces linker to keep constructor symbol so `_containers_unshare()` still runs.
- **Risks:** Fragile workaround tied to specific compiler bug behavior.
- **Study notes:** Comment references GCC bug `65134`; this is compatibility scaffolding.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_linux.go`
- **Purpose:** Primary Linux unshare/rootless orchestration in Go.
- **Important symbols/config:** `Cmd` with unshare flags/maps/options; `Start()` handshake and `/proc/<pid>/{uid_map,gid_map,setgroups,oom_score_adj}` writes; `MaybeReexecUsingUserNamespace`; rootless detection (`IsRootless`, `HasCapSysAdmin`, uid_map probe); mapping utilities (`GetHostIDMappings`, `GetSubIDMappings`, `ParseIDMappings`).
- **Dependencies:** Linux procfs/userns semantics, `reexec`, `idtools`, `moby/sys/capability`, `runtime-spec`, `logrus`, OS signals/syscalls.
- **Integration role:** Parent-side control plane coordinating with C constructor child-side actions and performing ID mapping/newuidmap/newgidmap setup before child continues.
- **Risks:** Environment- and distro-sensitive (subuid/subgid, newuidmap/newgidmap permissions, kernel userns policy); many failure branches terminate process via `ExecRunnable`; cached rootless/cap checks can hide later state changes.
- **Study notes:** Most critical file for behavior; read together with `unshare.c` for full protocol and sequencing.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported.go`
- **Purpose:** Fallback implementation for non-linux, non-darwin targets.
- **Important symbols/config:** Build tag `!linux && !darwin`; minimal `IsRootless`, uid/gid getters, no-op namespace reexec/mapping functions; `HasCapSysAdmin` approximated via euid==0.
- **Dependencies:** stdlib plus type imports for API shape.
- **Integration role:** Preserves package API on unsupported platforms with degraded behavior.
- **Risks:** Returns nil mappings and no errors in places that might mask unsupported functionality.
- **Study notes:** Pure compatibility layer, not feature-complete semantics.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported_cgo.go`
- **Purpose:** cgo build hack for non-linux/freebsd when C files exist.
- **Important symbols/config:** Build tag `cgo && !(linux || freebsd)`; `#cgo CPPFLAGS: -DUNSHARE_NO_CODE_AT_ALL`; `import "C"`.
- **Dependencies:** cgo preprocessor behavior.
- **Integration role:** Prevents Go build failure from orphaned `*.c` files while excluding Linux/FreeBSD C logic.
- **Risks:** Easy to overlook; critical for cross-platform cgo build stability.
- **Study notes:** Complements C file guard `#if !defined(UNSHARE_NO_CODE_AT_ALL)` to compile out code.

