# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/seccomp_unsupported.go

Source group: `group-035561-2be566abc6c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/run_common.go`
- **Purpose:** Core chroot execution pipeline for Linux/FreeBSD: marshals OCI `specs.Spec`, reexecs into staged subprocesses, wires stdio/PTY, applies limits/security setup hooks, and launches the target command.
- **Important symbols/config:**
  - `RunUsingChroot(...)`: public entrypoint; ensures `HOME`, writes `config.json`, sets raw TTY mode, raises rlimits, spawns `buildah-chroot-runtime`.
  - `runUsingChrootMain()`: “grandparent” reexec; sets up PTY or pipes and async relay loop (`poll`/`read`/`write` buffers), then calls internal `runUsingChroot(...)`.
  - `runUsingChroot(...)`: sets intermediate mount namespace + bind mounts, spawns `buildah-chroot-exec`.
  - `runUsingChrootExecMain()`: “parent” reexec; containerizes process context (hostname/chroot/pivot hooks, LSM, rlimits, gids/uids, seccomp, capabilities), then `exec.Command`.
  - `parseRlimits`, `setRlimits`, `isDevNull`: shared helpers.
- **Dependencies:** OCI runtime spec, `unshare`/`reexec`, `bind.SetupIntermediateMountNamespace`, platform hooks (`setPlatformUnshareOptions`, `createPlatformContainer`, `setSeccomp`, `setSelinuxLabel`, `setApparmorProfile`, `setCapabilities`), `x/sys/unix`, `x/term`.
- **Integration role:** Central orchestrator; platform-specific files provide implementations for mount/ns/security primitives it invokes.
- **Risks:**
  - Complex FD relay logic (nonblocking poll + buffering) can be fragile under edge IO/hangup behavior.
  - Signal forwarding spans multiple subprocess layers; race/ordering bugs are possible.
  - Large number of `os.Exit` paths in reexec mains complicates composability/testing.
  - Security order is sensitive (seccomp/caps/setuid/setgid); regressions could reduce isolation.
- **Study notes:** Read with process model in mind: caller -> runtime reexec -> exec reexec -> payload. Track FD 3 config pipe and where each platform hook is invoked.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/run_freebsd.go`
- **Purpose:** FreeBSD-specific implementations for chroot runtime hooks: jail-based containerization, nullfs/devfs/fdescfs/tmpfs mount handling, FreeBSD rlimit mapping.
- **Important symbols/config:**
  - `runUsingChrootSubprocOptions` (FreeBSD variant, no uid/gid mapping fields).
  - `createPlatformContainer(...)`: creates/attaches a jail (`host.hostname`, `path`, inherited IP, `enforce_statfs`).
  - `setupChrootBindMounts(...)`: applies FreeBSD mount strategy, including nullfs file-mount emulation via copy/rename bookkeeping.
  - No-op security hooks: `setSelinuxLabel`, `setApparmorProfile`, `setCapabilities`, `setPlatformUnshareOptions`.
  - `setPdeathsig` sets SIGKILL on parent death.
- **Dependencies:** `buildah/pkg/jail`, storage `mount`/`fileutils`, `unshare`, `unix`.
- **Integration role:** Supplies platform behaviors required by `run_common.go` for FreeBSD builds.
- **Risks:**
  - File “bind” emulation for nullfs (copy/move) can diverge from Linux semantics.
  - Undo path has multiple mutable slices (`renames`, `unmounts`, `removes`); partial-failure cleanup correctness matters.
  - Security feature stubs are intentional but reduce parity with Linux hardening.
- **Study notes:** Compare `setupChrootBindMounts` with Linux version to understand cross-platform behavior gaps.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/run_linux.go`
- **Purpose:** Linux-specific namespace/mount/security plumbing: userns mappings, pivot_root path, bind/tmpfs/overlay mount setup, readonly/masked path enforcement, apparmor/capability handling.
- **Important symbols/config:**
  - `setPlatformUnshareOptions(...)`: sets `CLONE_NEWUTS|CLONE_NEWNS`, conditionally `CLONE_NEWUSER`, UID/GID mappings, `OOMScoreAdj`.
  - `createPlatformContainer(...)`: pivot_root workflow (`Open` old/new roots, `PivotRoot(".", ".")`, detach old root).
  - `setupChrootBindMounts(...)`: mounts `/dev` `/proc` `/sys`, applies spec mounts, reconciles mount flags, readonly paths, masked paths.
  - `setApparmorProfile`, `setCapabilities`, `makeRlimit`, `setPdeathsig`.
  - Diagnostics helpers: `logNamespaceDiagnostics`, flag-name utilities.
- **Dependencies:** `moby/sys/capability`, runc `apparmor`, storage `mount`, buildah `copier`, `unshare`, `unix`.
- **Integration role:** Primary hardening/isolation backend for Linux path of `run_common.go`.
- **Risks:**
  - Mount flag reconciliation/remount logic is intricate and kernel-dependent.
  - UID/GID mapping and setgroups interactions can fail in rootless/mixed environments.
  - Masking/readonly enforcement around symlinks and accessibility checks is subtle.
  - Uses retries on unmount; lingering busy mounts may still leak cleanup state.
- **Study notes:** Focus on `setupChrootBindMounts` in phases: base system mounts -> spec mounts -> readonly paths -> masked paths.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/seccomp.go`
- **Purpose:** Linux+seccomp implementation to translate OCI seccomp profile into libseccomp filter and load it.
- **Important symbols/config:**
  - `setSeccomp(spec)`: maps OCI actions/arches/operators, builds rules, sets `NoNewPrivileges`, loads filter.
  - Compatibility workaround: if conditional rule fails due to repeated equality checks on same arg, splits into per-condition rules (OR-like behavior).
- **Dependencies:** `libseccomp-golang`, OCI `specs-go`, `logrus`.
- **Integration role:** Invoked in `runUsingChrootExecMain()` before capability drop/setuid completion path.
- **Risks:**
  - Unknown syscall names are skipped with debug log (policy gaps possible).
  - Mapping failures or libseccomp behavior differences can cause runtime errors.
  - Rule-splitting workaround may not match author intent for complex logic.
- **Study notes:** Verify ordering with privilege transitions and test with representative OCI profiles.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/seccomp_freebsd.go`
- **Purpose:** FreeBSD+`seccomp` build-tag stub; explicitly disables seccomp behavior.
- **Important symbols/config:**
  - `const seccompAvailable = false`.
  - `setSeccomp(...)` returns `nil`.
- **Dependencies:** OCI `specs-go` type only.
- **Integration role:** Satisfies shared call sites without enforcing seccomp on FreeBSD.
- **Risks:** Silent no-op can surprise users expecting seccomp-equivalent confinement.
- **Study notes:** Treat as compatibility shim, not a security implementation.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/seccomp_unsupported.go`
- **Purpose:** Fallback for non-Linux/FreeBSD or builds without seccomp tag.
- **Important symbols/config:**
  - `setSeccomp(...)` errors only when a seccomp policy is configured; otherwise no-op.
- **Dependencies:** standard `errors`, OCI `specs-go`.
- **Integration role:** Guardrail to prevent silently ignoring configured seccomp where unsupported.
- **Risks:** `spec.Linux` dereference assumptions rely on call-site invariants.
- **Study notes:** Good place to check platform capability/error UX behavior.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/selinux.go`
- **Purpose:** Linux SELinux process-label application hook.
- **Important symbols/config:**
  - `setSelinuxLabel(spec)`: applies `spec.Process.SelinuxLabel` via `selinux.SetExecLabel` when SELinux enabled.
- **Dependencies:** `opencontainers/selinux`, OCI `specs-go`, `logrus`.
- **Integration role:** Called in exec reexec path before launching payload command.
- **Risks:** Label application failure is fatal; host policy/runtime mismatch can block execution.
- **Study notes:** Works on exec label only here; mount label handling is elsewhere in stack.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/selinux_unsupported.go`
- **Purpose:** Unsupported-platform SELinux guard.
- **Important symbols/config:**
  - `setSelinuxLabel(spec)` errors if mount/process SELinux labels are set without support.
- **Dependencies:** `errors`, OCI `specs-go`.
- **Integration role:** Prevents silent acceptance of SELinux config on unsupported OSes.
- **Risks:** Same `spec.Linux` field assumptions as other fallback files.
- **Study notes:** Useful for understanding expected validation behavior for unsupported security features.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/chroot/unsupported.go`
- **Purpose:** Whole-feature fallback for non-Linux/non-FreeBSD builds.
- **Important symbols/config:**
  - `RunUsingChroot(...)` always returns unsupported-platform error.
- **Dependencies:** OCI `specs-go`, `fmt`, `io`.
- **Integration role:** Compile-time stub ensuring explicit failure when chroot isolation backend is unavailable.
- **Risks:** Signature drift risk versus platform implementations if APIs evolve separately.
- **Study notes:** Confirms chroot isolation support matrix is intentionally narrow (Linux, FreeBSD).

