# Research: sources/virtualization-containers/buildah/chroot/seccomp_unsupported_test.go

Source group: `group-027244-99009d989422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/virtualization-containers/buildah/chroot/run_common.go
- **Purpose:** Core chroot runner for Linux/FreeBSD using a 3-stage reexec model (`buildah-chroot-runtime` -> `buildah-chroot-exec` -> target process), with stdio relay, signal forwarding, rlimit setup, and OCI-spec-driven process setup.
- **Important symbols/config:** `RunUsingChroot`, `runUsingChrootMain`, `runUsingChroot`, `runUsingChrootExecMain`, `parseRlimits`, `setRlimits`, `isDevNull`, `runUsingChrootCommand`, `runUsingChrootExecCommand`; writes runtime `config.json` into `bundlePath`.
- **Dependencies:** OCI runtime spec, `reexec`, `unshare`, `bind.SetupIntermediateMountNamespace`, PTY helpers, `unix` syscalls, `term` raw-mode handling, logging via `logrus`.
- **Integration role:** Orchestrates platform hooks from `run_linux.go` / `run_freebsd.go` (`setPlatformUnshareOptions`, `createPlatformContainer`, mounts, labels, caps, seccomp), then executes process with spec env/user/cwd/cap/rlimit constraints.
- **Risks/study notes:** FD relay loop is complex and hard to reason about under POLLHUP/error edges; capability handling assumes `spec.Process.Capabilities` is present; some helper paths call `os.Exit` in subprocesses (expected here, but complicates reuse/testing); verify behavior around stdin close and buffered relay drain.

## sources/virtualization-containers/buildah/chroot/run_freebsd.go
- **Purpose:** FreeBSD platform layer for chroot runtime, primarily jail setup and FreeBSD mount behavior.
- **Important symbols/config:** `rlimitsMap`, `runUsingChrootSubprocOptions`, `createPlatformContainer` (uses jail), `setupChrootBindMounts` (nullfs/devfs/fdescfs/tmpfs), `setPdeathsig`.
- **Dependencies:** `go.podman.io/buildah/pkg/jail`, storage `mount`/`fileutils`, `unshare`, `unix`.
- **Integration role:** Supplies FreeBSD implementations for platform hook points called by `run_common.go` (hostname/caps/seccomp/SELinux mostly no-op).
- **Risks/study notes:** File “mounts” under `nullfs` are emulated with copy/rename, not true bind semantics; `makeReadOnly` currently only checks `Statfs` and does not enforce remount; behavior diverges from Linux isolation guarantees.

## sources/virtualization-containers/buildah/chroot/run_linux.go
- **Purpose:** Linux platform layer implementing namespace/unshare options, pivot_root/chroot fallback plumbing, mount graph setup, readonly/masked path enforcement, capability and AppArmor handling.
- **Important symbols/config:** `setPlatformUnshareOptions`, `createPlatformContainer`, `setupChrootBindMounts`, `setCapabilities`, `setApparmorProfile`, `mountFlagNames`, `statFlagNames`, `mountFlagsForFSFlags`, `setPdeathsig`.
- **Dependencies:** `libcontainer/apparmor`, `moby/sys/capability`, storage `mount`, Buildah `copier`, `unix` syscalls.
- **Integration role:** Provides Linux-specific implementations used by `run_common.go` during subprocess setup before final exec.
- **Risks/study notes:** Heavy syscall/mount logic is failure-prone and privilege-sensitive; remount flag reconciliation is intricate; masked-path accessibility checks are subtle and deserve targeted tests; behavior depends on host mount topology and may vary in nested container environments.

## sources/virtualization-containers/buildah/chroot/run_linux_test.go
- **Purpose:** Unit tests for mount/stat flag name decoding helpers.
- **Important symbols/config:** `TestStatFlagNames`, `TestMountFlagNames`; validates one-flag and all-flags sorted output.
- **Dependencies:** `testify/assert`, Go `slices`.
- **Integration role:** Guards debug/diagnostic correctness for flag-string conversion used in Linux mount error paths.
- **Risks/study notes:** Narrow scope; does not validate mount behavior, only map-to-string functions.

## sources/virtualization-containers/buildah/chroot/run_test.go
- **Purpose:** Linux integration test suite for chroot execution path against generated OCI specs.
- **Important symbols/config:** `testMinimalWithPivot`, `testMinimal`, many `TestProcess*`/`TestMounts`/ID-mapping tests; uses `tests/testreport` binary in container rootfs; toggles `noPivot`.
- **Dependencies:** OCI `generate`, `reexec`, storage `mount`, `unix`, `testify`, buildah `util`.
- **Integration role:** End-to-end verification of spec propagation (env, cwd, user, caps, rlimits, seccomp no-new-privs, hostname, mounts, uid/gid mappings).
- **Risks/study notes:** Root-required and environment-dependent; limited negative-path coverage; relies on host kernel/filesystem features (can be flaky across CI/runtime contexts).

## sources/virtualization-containers/buildah/chroot/seccomp.go
- **Purpose:** Linux+seccomp implementation translating OCI seccomp profile into libseccomp filter and loading it.
- **Important symbols/config:** `setSeccomp`; internal mappers `mapAction`, `mapArch`, `mapOp`; supports conditional syscall argument rules and no-new-privileges bit.
- **Dependencies:** `libseccomp-golang`, OCI spec types, `logrus`.
- **Integration role:** Called in `runUsingChrootExecMain` before final capability/UID drop sequence completes process hardening.
- **Risks/study notes:** Unknown enum mapping logs then yields invalid actions/arch/op; fallback logic for duplicate equality checks depends on exact libseccomp error text, which is brittle across library versions.

## sources/virtualization-containers/buildah/chroot/seccomp_freebsd.go
- **Purpose:** FreeBSD+seccomp build target stub.
- **Important symbols/config:** `seccompAvailable = false`, no-op `setSeccomp`.
- **Dependencies:** OCI specs only.
- **Integration role:** Satisfies common call sites without enabling seccomp on FreeBSD.
- **Risks/study notes:** Intentional feature gap; callers must not assume seccomp enforcement on FreeBSD.

## sources/virtualization-containers/buildah/chroot/seccomp_test.go
- **Purpose:** Linux+seccomp test helper to populate `spec.Linux.Seccomp`.
- **Important symbols/config:** `seccompAvailable = true`, `setupSeccomp` handles `"unconfined"`, default profile, or profile file.
- **Dependencies:** `go.podman.io/common/pkg/seccomp`, OCI specs.
- **Integration role:** Used by chroot runtime tests to keep seccomp setup uniform.
- **Risks/study notes:** File-based profile path errors are surfaced directly; test behavior depends on default profile generation compatibility.

## sources/virtualization-containers/buildah/chroot/seccomp_unsupported.go
- **Purpose:** Fallback for non-Linux/non-FreeBSD or builds without seccomp support.
- **Important symbols/config:** `setSeccomp` returns error only if seccomp config was requested.
- **Dependencies:** OCI specs.
- **Integration role:** Protects against silently accepting seccomp config when feature is unavailable.
- **Risks/study notes:** Correctly fail-fast for misconfigured unsupported builds.

## sources/virtualization-containers/buildah/chroot/seccomp_unsupported_test.go
- **Purpose:** Unsupported-platform test helper for seccomp setup.
- **Important symbols/config:** `seccompAvailable = false`, `setupSeccomp` clears runtime-tools default seccomp if present.
- **Dependencies:** OCI specs.
- **Integration role:** Keeps tests from failing due to incidental default seccomp on unsupported targets.
- **Risks/study notes:** Minimal helper; does not test enforcement behavior.

## sources/virtualization-containers/buildah/chroot/selinux.go
- **Purpose:** Linux SELinux process label application.
- **Important symbols/config:** `setSelinuxLabel` checks `spec.Process.SelinuxLabel` and `selinux.GetEnabled()`, then `SetExecLabel`.
- **Dependencies:** `opencontainers/selinux`, OCI specs, `logrus`.
- **Integration role:** Invoked in exec-stage setup before launching target process.
- **Risks/study notes:** Only process exec label is handled here; failures are fatal to container start.

## sources/virtualization-containers/buildah/chroot/selinux_unsupported.go
- **Purpose:** Unsupported-platform SELinux guard.
- **Important symbols/config:** `setSelinuxLabel` errors if mount or process SELinux labels are configured.
- **Dependencies:** OCI specs.
- **Integration role:** Prevents silent misconfiguration where SELinux is unavailable.
- **Risks/study notes:** Explicit failure is desirable, but behavior differs from FreeBSD stubs that ignore some Linux-only features.

## sources/virtualization-containers/buildah/chroot/unsupported.go
- **Purpose:** Platform fallback indicating chroot isolation is unsupported.
- **Important symbols/config:** `RunUsingChroot` returns fixed error.
- **Dependencies:** OCI specs, `io`.
- **Integration role:** Compile-time alternative for non-Linux/non-FreeBSD targets.
- **Risks/study notes:** Signature differs from Linux/FreeBSD variant (`noPivot` missing), so cross-platform API consistency should be watched in callers/build-tagged code.

