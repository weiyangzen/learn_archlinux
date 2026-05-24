# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported_cgo.go

Source group: `group-028055-2de4b2f2e41e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/getenv_linux_cgo.go`
- **Purpose:** Linux+cgo implementation of internal `getenv` that reads process environment via C `getenv`.
- **Important symbols/config:** build tag `linux && cgo`; `getenv(name string) string`; uses `C.CString` + `C.free`.
- **Dependencies:** cgo toolchain, libc `getenv`, `unsafe`.
- **Integration role:** Used by Linux unshare flow to read env in contexts where cgo/C-side constructor logic is involved.
- **Risks:** Extra cgo overhead; nil handling is implicit (`C.GoString(nil)` -> empty string); relies on C runtime behavior.
- **Study notes:** Compare with nocgo variant to understand why env access is abstracted behind a package-local helper.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/getenv_linux_nocgo.go`
- **Purpose:** Linux+non-cgo fallback for `getenv`.
- **Important symbols/config:** build tag `linux && !cgo`; `getenv` delegates to `os.Getenv`.
- **Dependencies:** Go stdlib `os`.
- **Integration role:** Keeps higher-level Linux code buildable without cgo.
- **Risks:** Behavior differences vs libc env access are possible in edge cases, though likely minimal for this use.
- **Study notes:** Confirms package intentionally hides env access differences behind identical function name.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare.c`
- **Purpose:** Linux C bootstrap executed very early to apply namespace/session setup and re-exec process.
- **Important symbols/config:**
  - Guard: `!UNSHARE_NO_CODE_AT_ALL && __linux__`.
  - Env protocol: `_Containers-unshare`, `_Containers-pid-pipe`, `_Containers-continue-pipe`, `_Containers-setsid`, `_Containers-setpgrp`, `_Containers-ctty`.
  - Core funcs: `_containers_unshare_parse_envint`, `parse_proc_stringlist`, `try_bindfd`, `copy_self_proc_exe`, `containers_reexec`, `_containers_unshare`.
  - Sysctl checks: `/proc/sys/user/max_user_namespaces`, `/proc/sys/kernel/unprivileged_userns_clone`.
- **Dependencies:** Linux syscalls/APIs (`unshare`, `memfd_create`, `mount`, `fexecve`, `setresuid/gid`, procfs), libc, kernel namespace features.
- **Integration role:** Invoked from cgo constructor before Go `main`; coordinates with Go parent process via pipes and env, then reexecs from bind-mounted or memfd executable FD.
- **Risks:** Very sensitive to kernel/namespace policy; many hard exits (`_exit(1)`); file-descriptor/env contract must stay aligned with Go `Cmd.Start`; portability edge handling via `#ifndef` fallbacks may still fail on atypical systems.
- **Study notes:** This is the low-level control plane for Linux unshare lifecycle; map it directly against `unshare_linux.go` pipe/env setup.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare.go`
- **Purpose:** Cross-platform helper for resolving effective home directory in rootless-aware context.
- **Important symbols/config:** cached globals `homeDirOnce/homeDirErr/homeDir`; `HomeDir()`.
- **Dependencies:** `os`, `os/user`, `fmt`, and package `GetRootlessUID()`.
- **Integration role:** Shared utility used by callers needing stable home path resolution even if `HOME` is unset.
- **Risks:** One-shot cache means later env/user changes won’t be reflected; depends on user lookup availability.
- **Study notes:** Small but important because rootless UID source can differ from current euid.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_cgo.go`
- **Purpose:** cgo bridge that registers C constructor calling `_containers_unshare`.
- **Important symbols/config:** build tag `(linux && cgo && !gccgo) || (freebsd && cgo)`; C constructor `init`.
- **Dependencies:** cgo; corresponding C files exporting `_containers_unshare`.
- **Integration role:** Ensures C-side pre-main bootstrap runs automatically on supported targets.
- **Risks:** Constructor ordering/side effects can be hard to debug; tightly coupled to C symbol availability.
- **Study notes:** Key link between Go-level `Cmd` env/FD protocol and C-side startup behavior.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_darwin.go`
- **Purpose:** Darwin stub/minimal implementation of unshare APIs.
- **Important symbols/config:** build tag `darwin`; `IsRootless()` hardcoded `true`; namespace reexec is no-op.
- **Dependencies:** `runtime-spec/specs-go`, `idtools` only for type/API compatibility.
- **Integration role:** Preserves package API surface on macOS while disabling Linux namespace mechanics.
- **Risks:** Functions like `GetHostIDMappings` return nils, so callers must tolerate unsupported semantics.
- **Study notes:** Signals this package is Linux-feature-centric; Darwin path is compatibility, not full behavior parity.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_freebsd.c`
- **Purpose:** FreeBSD C bootstrap for startup synchronization/session control (without Linux namespace operations).
- **Important symbols/config:** same env-driven pipe/session keys except no `_Containers-unshare`; `_containers_unshare`.
- **Dependencies:** FreeBSD libc/syscalls (`setsid`, `setpgrp`, `ioctl(TIOCSCTTY)`).
- **Integration role:** Child-side counterpart to FreeBSD Go `Cmd.Start` pipe handshake.
- **Risks:** Uses `_exit` on protocol/runtime errors; FD index mismatches would break startup.
- **Study notes:** Conceptually mirrors Linux handshake subset minus UID/GID map and `unshare()` work.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_freebsd.go`
- **Purpose:** FreeBSD `Cmd` orchestration and exit-status propagation.
- **Important symbols/config:** `Cmd` fields (`Setsid`, `Setpgrp`, `Ctty`, `Hook`); `Start/Run/ExecRunnable`; `CombinedOutput`/`Output` unimplemented.
- **Dependencies:** `reexec`, stdlib exec/io/pipe/runtime/syscall, `logrus`.
- **Integration role:** Parent-side setup for C bootstrap protocol on FreeBSD.
- **Risks:** `continueWrite` is never explicitly closed on success in `Start` (protocol relies on process lifecycle); unimplemented output helpers may surprise callers.
- **Study notes:** Good reference for handshake mechanics with less Linux-specific mapping complexity.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_gccgo.go`
- **Purpose:** gccgo-specific cgo glue to force-link constructor path.
- **Important symbols/config:** build tag `linux && cgo && gccgo`; `AlwaysFalse` + guarded `C.init()` call workaround.
- **Dependencies:** gccgo behavior/bug workaround, cgo.
- **Integration role:** Ensures `_containers_unshare` constructor is retained under gccgo toolchain.
- **Risks:** Toolchain-specific behavior can regress if compiler/linker semantics change.
- **Study notes:** Pure compatibility shim; no runtime path unless compiler optimization/linking would drop symbol.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_linux.go`
- **Purpose:** Main Linux implementation of rootless detection, reexec/unshare command setup, UID/GID mapping, and capability checks.
- **Important symbols/config:**
  - `Cmd` struct with namespace/mapping/session/oom/hook controls.
  - `Start()` pipe/env protocol aligns with C bootstrap.
  - Rootless env keys: `_CONTAINERS_USERNS_CONFIGURED`, `_CONTAINERS_ROOTLESS_UID`, `_CONTAINERS_ROOTLESS_GID`.
  - Mapping helpers: `GetHostIDMappings`, `GetSubIDMappings`, `ParseIDMappings`.
  - Rootless/capability logic: `IsRootless`, `HasCapSysAdmin`, `hasFullUsersMappings`.
  - Reexec entry: `MaybeReexecUsingUserNamespace`.
- **Dependencies:** procfs writes (`uid_map`, `gid_map`, `setgroups`, `oom_score_adj`), `newuidmap/newgidmap`, `capability` lib, `reexec`, `idtools`, `logrus`.
- **Integration role:** Central control path for rootless Buildah/containers process launching; coordinates parent Go setup with child C constructor actions.
- **Risks:** High coupling to kernel/userns policy; fallback to single-ID mapping may reduce expected isolation/features; many failure paths depend on precise procfs permissions and helper binaries’ setuid/setgid/filecaps.
- **Study notes:** Most important file in this group; read alongside `unshare.c` to understand full parent/child choreography.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported.go`
- **Purpose:** Generic non-Linux/non-Darwin fallback implementation.
- **Important symbols/config:** build tag `!linux && !darwin`; stubs/no-ops for namespace features; simple rootless check via `uid != 0`.
- **Dependencies:** minimal stdlib + shared types.
- **Integration role:** Maintains compile-time API compatibility on unsupported platforms.
- **Risks:** Returning nil mappings/errors may defer failures to callers; behavior differs substantially from Linux.
- **Study notes:** Treat as portability scaffold, not functional namespace backend.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/unshare/unshare_unsupported_cgo.go`
- **Purpose:** cgo build fixup for unsupported OSes when C files exist.
- **Important symbols/config:** build tag `cgo && !(linux || freebsd)`; `#cgo CPPFLAGS: -DUNSHARE_NO_CODE_AT_ALL`; `import "C"`.
- **Dependencies:** cgo preprocessor behavior.
- **Integration role:** Prevents Go/cgo build failures by disabling C implementation bodies while satisfying `import "C"` requirement.
- **Risks:** If build tags/preprocessor guards drift from C files, unsupported platforms may fail to compile.
- **Study notes:** Pure build-system compatibility layer; no runtime logic.

