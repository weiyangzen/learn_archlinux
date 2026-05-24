# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported_cgo.go

Source group: `group-035784-be81d22dd2ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/getenv_linux_cgo.go`
- **Purpose:** Linux+cgo-specific env reader that calls libc `getenv`.
- **Important symbols/config:** build tag `linux && cgo`; `getenv(name string)` uses `C.CString`, `C.getenv`, `C.GoString`, and frees C memory.
- **Dependencies:** cgo, libc `stdlib.h`, `unsafe`.
- **Integration role:** Keeps env reads aligned with C-side environment state used by `unshare.c` constructor logic.
- **Risks:** Different behavior vs Go `os.Getenv` if Go runtime env view diverges from libc env; cgo dependency in hot path.
- **Study notes:** Compare with `getenv_linux_nocgo.go` to understand why cgo path intentionally avoids `os.Getenv`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/getenv_linux_nocgo.go`
- **Purpose:** Linux non-cgo fallback env reader.
- **Important symbols/config:** build tag `linux && !cgo`; `getenv` delegates to `os.Getenv`.
- **Dependencies:** Go stdlib `os`.
- **Integration role:** Provides same API surface as cgo variant so higher-level code is build-agnostic.
- **Risks:** Env semantics may differ from cgo path when C mutates env.
- **Study notes:** This file is a compatibility shim; behavior parity with cgo variant is conceptual, not guaranteed bit-for-bit.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare.c`
- **Purpose:** Linux C bootstrap that performs early unshare/reexec orchestration before Go main logic.
- **Important symbols/config:**
  - `_containers_unshare_parse_envint`: parse+unset control env vars.
  - `_containers_unshare`: main flow (userns unshare, pid/continue pipe sync, setsid/setpgrp/ctty, uid/gid reset, remaining unshare flags, reexec).
  - `containers_reexec`, `copy_self_proc_exe`, `try_bindfd`: safe reexec via `fexecve` using bind-mounted `/proc/self/exe` or sealed `memfd`.
  - `_check_proc_sys_file`: diagnostics for user namespace sysctls.
  - Compile guards and fallback macro defs for old libc/kernel headers.
- **Dependencies:** Linux syscalls/APIs (`unshare`, `mount`, `memfd_create`, `fcntl seals`, `fexecve`, `/proc`), libc, kernel namespace support.
- **Integration role:** Invoked by cgo constructor from Go side; establishes namespace/process state before Go code continues.
- **Risks:** Hard exits via `_exit(1)` on many failures; heavy dependence on `/proc` and kernel features; mount/reexec path is security-sensitive.
- **Study notes:** Treat this as the low-level control plane; Go `Cmd.Start()` prepares env/fds consumed here.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare.go`
- **Purpose:** Cross-file utility for determining home directory in rootless contexts.
- **Important symbols/config:** `lookupHomeDir` (`sync.OnceValues` cache), `HomeDir()` (`$HOME` first, then `user.LookupId(GetRootlessUID())`).
- **Dependencies:** `os`, `os/user`, `sync`, `fmt`; depends on `GetRootlessUID()` from platform files.
- **Integration role:** Provides stable home resolution for callers that run inside remapped/rootless identities.
- **Risks:** `os/user` lookups can fail in stripped/minimal environments.
- **Study notes:** Caching means lookup errors are also cached per process.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_cgo.go`
- **Purpose:** cgo bridge that auto-runs C unshare bootstrap at process load.
- **Important symbols/config:** build tag `(linux && cgo && !gccgo) || (freebsd && cgo)`; constructor `init()` in C calls `_containers_unshare()`.
- **Dependencies:** cgo and platform C sources.
- **Integration role:** Hooks Go binary startup so env-driven unshare flow runs before normal Go init/main.
- **Risks:** Constructor side effects happen very early; failures terminate process before higher-level recovery.
- **Study notes:** `gccgo` has separate handling in `unshare_gccgo.go`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_darwin.go`
- **Purpose:** Darwin stub implementation of unshare/rootless interfaces.
- **Important symbols/config:** `IsRootless() == true`; `MaybeReexecUsingUserNamespace` no-op; `GetHostIDMappings` returns nils; `ParseIDMappings` delegates to `idtools`.
- **Dependencies:** stdlib `os`, `specs-go`, `idtools`.
- **Integration role:** Keeps API compatibility on macOS without Linux namespace mechanics.
- **Risks:** Stubbed mapping functions can mask unsupported behavior until runtime.
- **Study notes:** Rootless is treated as always-on semantic compatibility, not Linux-equivalent isolation.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_freebsd.c`
- **Purpose:** FreeBSD C bootstrap for startup synchronization and session/tty setup (without Linux namespace ops).
- **Important symbols/config:** `_containers_unshare_parse_envint`, `_containers_unshare` handling pid/continue pipes, `setsid`, `setpgrp`, `TIOCSCTTY`.
- **Dependencies:** FreeBSD libc/syscalls (`ioctl`, process/session APIs).
- **Integration role:** Pairs with FreeBSD Go `Cmd.Start()` env/fd contract.
- **Risks:** `_exit(1)` on setup failures; relies on exact fd numbering/env protocol.
- **Study notes:** Same control-channel pattern as Linux minus userns/unshare/reexec complexity.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_freebsd.go`
- **Purpose:** FreeBSD process wrapper around `reexec.Command` with C bootstrap handshake.
- **Important symbols/config:** `Cmd` fields (`Setsid`, `Setpgrp`, `Ctty`, `Hook`); `Start()` creates `_Containers-*` pipes/env; `ExecRunnable` mirrors child exit status.
- **Dependencies:** stdlib exec/io/runtime/syscall, `logrus`, `reexec`.
- **Integration role:** Parent-side orchestration for child setup done in `unshare_freebsd.c`.
- **Risks:** `CombinedOutput`/`Output` explicitly unimplemented; no explicit child kill-on-parent-side post-start error path (unlike Linux version).
- **Study notes:** Thread locking protects fd/env setup sequence during spawn.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_gccgo.go`
- **Purpose:** gccgo-specific cgo constructor retention workaround.
- **Important symbols/config:** build tag `linux && cgo && gccgo`; `AlwaysFalse` and `init()` referencing `C.init()` to force linker retention.
- **Dependencies:** cgo, GCCGo bug behavior.
- **Integration role:** Ensures `_containers_unshare()` constructor is not dropped by gccgo optimization/linking.
- **Risks:** Easy to misread as dead code; removing it can silently break bootstrap under gccgo.
- **Study notes:** Comment references GCC bug `65134`; this is intentional compatibility glue.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_linux.go`
- **Purpose:** Main Linux implementation for rootless detection, userns reexec, and ID-map configuration.
- **Important symbols/config:**
  - `Cmd` struct: namespace flags, mapping controls (`UseNewuidmap/newgidmap`, `UidMappings/GidMappings`, `GidMappingsEnableSetgroups`), tty/session options, OOM score, hook.
  - `Start()`: exports `_Containers-*` env, synchronizes with child via pipes, writes `/proc/<pid>/{setgroups,uid_map,gid_map,oom_score_adj}`, optional `newuidmap/newgidmap` fallback.
  - Rootless helpers: `IsRootless`, `GetRootlessUID/GID`, `RootlessEnv`, `HasCapSysAdmin`, `hasFullUsersMappings`.
  - Reexec path: `MaybeReexecUsingUserNamespace`, signal forwarding, `Pdeathsig`, `ExecRunnable`.
  - Mapping readers/parsers: `GetHostIDMappings`, `GetSubIDMappings`, `ParseIDMappings`, `IsSetID`.
- **Dependencies:** `github.com/moby/sys/capability`, `specs-go`, `logrus`, `idtools`, `reexec`, Linux `/proc` and namespace syscalls.
- **Integration role:** Core package behavior on Linux; coordinates Go parent logic with C constructor child logic.
- **Risks:** Complex privilege/path-dependent behavior; fallback to single-ID maps can reduce expected isolation; many failure points around `/proc` writes and helper binaries permissions.
- **Study notes:** Read together with `unshare.c`; parent writes control env/fds, child consumes them before final `fexecve`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported.go`
- **Purpose:** Non-Linux/non-Darwin fallback implementation.
- **Important symbols/config:** build tag `!linux && !darwin`; mostly no-op/stub behavior; `HasCapSysAdmin` approximated as `os.Geteuid()==0`.
- **Dependencies:** stdlib `os`, plus type imports `specs-go` and `idtools`.
- **Integration role:** Keeps package compiling on unsupported platforms with minimal semantics.
- **Risks:** Functions returning nil mappings/no-op reexec can defer unsupported behavior detection to callers.
- **Study notes:** Intent is portability, not feature parity.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported_cgo.go`
- **Purpose:** cgo-only compile shim for platforms without Linux/FreeBSD unshare C code.
- **Important symbols/config:** build tag `cgo && !(linux || freebsd)`; `#cgo CPPFLAGS: -DUNSHARE_NO_CODE_AT_ALL`; empty `import "C"` to satisfy Go toolchain rules.
- **Dependencies:** cgo preprocessor path.
- **Integration role:** Prevents build failures when cgo is enabled but platform-specific C sources are intentionally inactive.
- **Risks:** Easy to delete as “unused,” but removal can break cross-platform cgo builds.
- **Study notes:** This file is purely about build-system mechanics, not runtime behavior.

