# Research: sources/virtualization-containers/runc/libcontainer/integration/checkpoint_test.go

Source group: `group-037038-ba41d37c8d5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/libcontainer/integration/bench_test.go`
- Purpose: Microbenchmarks `container.Run` exec-in behavior, both normal and very large environment payloads.
- Important symbols/configuration: `BenchmarkExecTrue`, `BenchmarkExecInBigEnv`, `genBigEnv`, persistent init process (`cat` with pipe), `LogLevel: "0"` to reduce log-forwarding overhead.
- Dependencies: `libcontainer.Process`, helper layer (`newTemplateConfig`, `newContainer`, `waitProcess`, `standardEnvironment`), `os.Pipe`, `strings.Builder`.
- Integration role: Guards performance-sensitive exec paths and env propagation correctness under stress (`5000` extra vars).
- Risks: Benchmark noise from host variability; env-output equality check is strict string match and assumes stable `env` output ordering.
- Study notes: Good reference for “keep container alive, then exec repeatedly” pattern and for measuring per-exec overhead separately from container startup.

## `sources/virtualization-containers/runc/libcontainer/integration/checkpoint_test.go`
- Purpose: End-to-end CRIU checkpoint/restore validation (including optional pre-dump and userns variant).
- Important symbols/configuration: `criuFeature`, `testCheckpoint`, `libcontainer.CriuOpts` (`PreDump`, `ImagesDirectory`, `ParentImage`), explicit distro workaround for `criu-3.17-[1-3].el9`.
- Dependencies: External `criu` binary and features, `rpm` command for version gating, `unix.Kill(pid, 0)` liveness probe.
- Integration role: Validates runtime state transitions (`Running -> Stopped -> Running`) and restoration of stdio pipe behavior across checkpoint/restore.
- Risks: Highly environment-dependent (CRIU version/features, distro packaging); fragile on CI hosts lacking CRIU/userns support.
- Study notes: Demonstrates practical restore verification by writing to restored stdin and asserting echoed output.

## `sources/virtualization-containers/runc/libcontainer/integration/doc.go`
- Purpose: Package doc marker for integration test package.
- Important symbols/configuration: Package comment only.
- Dependencies: None.
- Integration role: Declares package intent for tooling/docs.
- Risks: None meaningful.
- Study notes: Minimal file; no runtime behavior.

## `sources/virtualization-containers/runc/libcontainer/integration/exec_test.go`
- Purpose: Broad integration coverage for init-process container execution semantics, namespaces, cgroups, hooks, mounts, caps, fd leaks, and propagation behavior.
- Important symbols/configuration: Key clusters include namespace tests (`IPC/PID/CGROUP host vs private/join`), resource tests (`Rlimit`, `Pids`, `CpuShares`, `Unified`), lifecycle (`Pause/Resume`, `Signal(SIGKILL)`), hook pipeline (`Prestart`..`Poststop`), mount propagation (`MS_SLAVE`, `MS_PRIVATE`), fd leak detector (`fdList`, `pathrs.ProcThreadSelfOpen`), userns mapping path (`userns.GetUserNamespaceMappings`).
- Dependencies: `libcontainer`, `configs`, `cgroups`/`systemd`, `unix`, host tools (`findmnt`, shell utils), kernel namespace/cgroup support.
- Integration role: Primary behavioral contract suite for `container.Run`, `container.Set`, `container.State/Status`, namespace joining, and security/resource boundaries.
- Risks: Heavy host-coupling and flakiness potential (systemd presence, cgroup v1/v2 mode, mount/namespace privileges, timing races in hook/poststart visibility).
- Study notes: This is the central behavioral map of libcontainer integration assumptions; useful entry points are `TestHook`, `testCgroupResourcesUnified`, `testPidnsInitKill`, and mount propagation tests.

## `sources/virtualization-containers/runc/libcontainer/integration/execin_test.go`
- Purpose: Validates exec-in-to-running-container behavior (non-init processes) across env, rlimits, groups, oom_score_adj, userns, fd passing, and error paths.
- Important symbols/configuration: Long-lived init (`cat`) + additional `container.Run` calls; `TestExecInEnvironment` checks env dedup + implicit `HOME`; `TestExecInTTY` is skipped due known race.
- Dependencies: `libcontainer`, `configs.Rlimit`, `console` + `cmsg` for TTY/socket path, `utils.NewSockPair`.
- Integration role: Complements `exec_test.go` by focusing on secondary process injection semantics after container init is already running.
- Risks: TTY path historically racy (explicitly skipped); tests rely on shell/busybox command behavior and exact output patterns.
- Study notes: Good reference for modeling runtime “exec” semantics separate from initial init process launch.

## `sources/virtualization-containers/runc/libcontainer/integration/init_test.go`
- Purpose: Test-binary bootstrap glue so `libcontainer.Init()` runs when invoked with `init` arg.
- Important symbols/configuration: `init()` argument gate, side-effect imports for devices and nsenter, `TestMain`.
- Dependencies: `libcontainer.Init`, blank imports enabling required runtime hooks.
- Integration role: Critical harness wiring; enables reexec/init stage expected by libcontainer internals during tests.
- Risks: If binary invocation shape changes, init path can break many integration tests.
- Study notes: Small but foundational; explains why this package has custom init behavior.

## `sources/virtualization-containers/runc/libcontainer/integration/seccomp_test.go`
- Purpose: Seccomp rule behavior verification, including errno overrides and conditional argument matching.
- Important symbols/configuration: `config.Seccomp` with `DefaultAction: Allow`; syscall rules for `syslog` and `write`; conditional `Args` filters (`EqualTo`, `NotEqualTo`); library version gate for multi-arg support.
- Dependencies: Build tags `linux && cgo && seccomp`, `libseccomp-golang`, container command behavior (`dmesg`, `ls`).
- Integration role: Ensures libcontainer seccomp translation/enforcement works for simple and conditional filters.
- Risks: Output string assertions may vary by userspace tooling; feature differences across libseccomp versions are explicitly handled but still environment-sensitive.
- Study notes: Useful examples for composing seccomp policies with argument predicates and expected stdout/stderr side effects.

## `sources/virtualization-containers/runc/libcontainer/integration/template_test.go`
- Purpose: Defines canonical base container config used by most integration tests.
- Important symbols/configuration: `standardEnvironment`, `defaultMountFlags`, `tParam`, `newTemplateConfig`; default namespaces, caps, devices, mounts, network loopback, `RLIMIT_NOFILE=1025`, userns/systemd forks.
- Dependencies: `configs`, `specconv.AllowedDevices`, `cgroups`, `unix`.
- Integration role: Shared configuration contract; test behavior largely derives from this template and small per-test mutations.
- Risks: Centralized defaults mean subtle changes here can cascade across many tests; time-based cgroup naming may complicate deterministic debugging.
- Study notes: First file to read when interpreting any integration test assumptions.

## `sources/virtualization-containers/runc/libcontainer/integration/update_test.go`
- Purpose: Stress-tests live `container.Set` updates of cgroup device permissions.
- Important symbols/configuration: `testUpdateDevices` loops 300 times toggling `config.Cgroups.Resources.Devices` between default allowlist and empty list.
- Dependencies: `libcontainer`, cgroups devices rules, optional systemd manager.
- Integration role: Verifies runtime mutability of device access policy and correctness of enforcement for `/dev/full` and `/dev/null`.
- Risks: Relies on specific stderr text and shell behavior; repeated toggling can expose timing/manager inconsistencies.
- Study notes: Good scenario for validating dynamic policy updates against already-running containers.

## `sources/virtualization-containers/runc/libcontainer/integration/utils_test.go`
- Purpose: Test harness utilities for image setup, container lifecycle helpers, assertions, and common run/wait flows.
- Important symbols/configuration: `init()` image bootstrap via `tests/integration/get-images.sh`, `busyboxTar`, `newRootfs`, `copyBusybox`, `traversePath`, `newContainer`, `runContainer`, `runContainerOk`, `needUserNS`.
- Dependencies: External shell tools (`sh`, `tar`), busybox image tar path extraction, `libcontainer.Create`.
- Integration role: Core plumbing used by nearly every integration test; defines execution/exit-code semantics and environment setup.
- Risks: Hard fail (`panic`) during package init if image/bootstrap script unavailable; test binary relocation can break relative path discovery.
- Study notes: Central place for understanding how commands are launched, how errors are surfaced, and why tests assume a busybox-based rootfs.

