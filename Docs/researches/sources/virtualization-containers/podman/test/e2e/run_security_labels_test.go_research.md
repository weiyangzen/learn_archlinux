# Research: sources/virtualization-containers/podman/test/e2e/run_security_labels_test.go

Source group: `group-034835-13d7713f0f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/e2e/run_networking_test.go`
- **Purpose:** Exhaustive e2e coverage of `podman run` networking: DNS behavior, network modes, port publishing syntax/semantics, namespace joins, static IP/multi-IP assignment, rootless forwarders (`rootlessport`/`pasta`), and inspect output correctness.
- **Important symbols/config:** Helper closures (`configurePortForwarder`, `setupNetworkNs`, `checkNetworkNsInspect`, `sortBySubnet`, `pingTest`, `sendMessageToAddr`), large table-driven `multiIPTests`, and many `SkipIf*` gates (rootless, runtime, netavark version, remote, arch).
- **Dependencies:** Ginkgo/Gomega/gexec, `podmanTest` utilities, `netlink`, `netns`, stdlib networking/syscall/time, external binaries (`ip`, `pesto`, `nc`, `nslookup`), and images like `ALPINE`, `CITEST_IMAGE`, `NGINX_IMAGE`.
- **Integration role:** Primary regression net for Podman network stack and CLI UX; validates compatibility across backends and namespace modes, plus inspect/reporting contracts consumed by users/tools.
- **Risks:** High flake surface (timing, DNS readiness, host env search domains, proxy env, port races), strong host-kernel/runtime coupling, and implicit assumptions about available tools/features.
- **Study notes:** Focus first on table-driven blocks (`forwarder` and `multiIPTests`) and helper closures; they encode most invariants and expected inspect ordering behavior.

## `sources/virtualization-containers/podman/test/e2e/run_ns_test.go`
- **Purpose:** Validates namespace flags for `run` (`--pid`, `--ipc`, `--cgroupns`) including host/container joins and bad-mode error handling.
- **Important symbols/config:** Direct checks against `/proc/self/ns/*`, `/proc/self/cgroup`, `ipcmk/ipcs/ipcrm` flow for IPC sharing.
- **Dependencies:** Ginkgo/Gomega, `podmanTest`, host tools `ls`, `ipcmk`, `ipcs`, `ipcrm`.
- **Integration role:** Guards namespace isolation/join semantics and error messaging contracts.
- **Risks:** Tool availability (`ipcmk` suite) and host kernel namespace behavior can vary; tests rely on command output parsing.
- **Study notes:** The combined `--ipc=host --pid=host` inode/link-target comparison is the strongest correctness signal.

## `sources/virtualization-containers/podman/test/e2e/run_passwd_test.go`
- **Purpose:** Tests dynamic passwd/group file management under read-only roots, explicit users/groups, missing `/etc/passwd` images, and `--passwd-*`/`--group-entry` customization.
- **Important symbols/config:** `--passwd=false`, `--passwd-entry`, `--group-entry`, user/group resolution error paths.
- **Dependencies:** Ginkgo/Gomega, `podmanTest`, image builds with removed passwd/group files.
- **Integration role:** Verifies identity plumbing that many rootless/non-root workloads depend on.
- **Risks:** Behavior depends on base image user/group database contents and mount rendering (`mount` output checks).
- **Study notes:** Distinguish “inject files for unknown numeric IDs” vs “do not inject when explicitly disabled or already resolvable”.

## `sources/virtualization-containers/podman/test/e2e/run_privileged_test.go`
- **Purpose:** Confirms privileged/capability/security behavior: cap masks, device visibility, seccomp disablement, restart with changing host `/dev`, and `no-new-privileges`.
- **Important symbols/config:** `containerCapMatchesHost()` masks against `capability.ListKnown()`; tests for `--cap-add all`, `--cap-drop all`, `--privileged`, `--security-opt no-new-privileges`.
- **Dependencies:** `moby/sys/capability`, host `/proc/self/status`, `mknod`, device filesystem behavior.
- **Integration role:** Protects high-impact security semantics and host/container capability parity expectations.
- **Risks:** Rootless skips and runtime/host differences can hide regressions; `/dev` listing count thresholds are environment-sensitive.
- **Study notes:** The capability-mask helper explains why host may have extra unknown caps but tests still pass.

## `sources/virtualization-containers/podman/test/e2e/run_restart_test.go`
- **Purpose:** Minimal restart lifecycle checks after normal exit and signal kill.
- **Important symbols/config:** `WaitForContainer`, `kill -s 9`, `start --attach`.
- **Dependencies:** `podmanTest` utilities and standard run/start/kill commands.
- **Integration role:** Basic sanity gate for container restartability after different stop causes.
- **Risks:** Low coverage; does not validate restart policy logic (covered elsewhere).
- **Study notes:** Useful as a quick smoke test, not as deep restart-policy verification.

## `sources/virtualization-containers/podman/test/e2e/run_seccomp_test.go`
- **Purpose:** Validates `--seccomp-policy` parsing and image-labeled seccomp profile application (`default` vs `image`), including invalid JSON failure.
- **Important symbols/config:** `makeLabeledImage()` helper sets `io.containers.seccomp.profile` label; runtime-specific expected failures for `crun`/`runc`.
- **Dependencies:** Ginkgo/Gomega, podman commit/inspect/run behavior, OCI runtime differences.
- **Integration role:** Ensures policy selection and error surfaces remain stable across runtimes.
- **Risks:** Runtime-dependent exit codes/messages and arch-specific skip (`amd64` only for block-all test).
- **Study notes:** Most semantics here are about policy wiring and failure mode classification, not syscall allowlist correctness itself.

## `sources/virtualization-containers/podman/test/e2e/run_security_labels_test.go`
- **Purpose:** Tests capability-related image/container labels (`io.containers.capabilities`) and interaction with `--cap-add/--cap-drop/--privileged`.
- **Important symbols/config:** Empty label behavior, invalid capability warnings, image label inheritance via `commit -c label=...`.
- **Dependencies:** Ginkgo/Gomega/gexec, local vs remote stderr differences.
- **Integration role:** Guards label-to-effective-capabilities translation and precedence rules.
- **Risks:** Warning assertions differ remote/local; can miss regressions if warning path changes but resulting caps remain similar.
- **Study notes:** Good file for precedence matrix: image label, CLI caps, privileged mode.

## `sources/virtualization-containers/podman/test/e2e/run_selinux_test.go`
- **Purpose:** SELinux label behavior across run/exec/pod/shared namespaces/privileged/runtime variants, plus relabeling (`:Z`) and file-label checks.
- **Important symbols/config:** `BeforeEach` skip if SELinux disabled; checks of `/proc/self/attr/current`, file contexts (`container_file_t`), and runtime override expecting `container_kvm_t`.
- **Dependencies:** `opencontainers/selinux`, host SELinux policy/state, pod infra behavior, runtime restart for remote mode.
- **Integration role:** Core MAC-policy regression suite for Podman.
- **Risks:** Highly host-policy dependent; repeated duplicate tests (`--net=host` label check appears thrice) may indicate maintenance drift.
- **Study notes:** Namespace-sharing label expectations are nuanced: IPC/PID joins share labels, NET join explicitly does not.

## `sources/virtualization-containers/podman/test/e2e/run_signal_test.go`
- **Purpose:** Verifies `--sig-proxy` behavior by sending host signals to Podman client process and observing container trap handling.
- **Important symbols/config:** FIFO-based handshake (`READY`/`FOO`), `podmanTest.PodmanPID`, `sigCatch` scripts, fallback exit-code handling (2 or 134).
- **Dependencies:** `unix.Kill`, FIFOs, bash trap semantics, host architecture check (`ppc64le` skip).
- **Integration role:** Ensures interactive signal forwarding semantics remain correct for CLI-attached runs.
- **Risks:** Timing-sensitive polling loops and signal/traceback behavior differences across distros/build flags.
- **Study notes:** The two tests are complementary: positive forwarding and explicit non-forwarding with `--sig-proxy=false`.

## `sources/virtualization-containers/podman/test/e2e/run_staticip_test.go`
- **Purpose:** Validates static IP/IPv6 assignment (`--ip`, `--ip6`, `--network ...:ip=`), bad input handling, and duplicate-IP rejection.
- **Important symbols/config:** `GetSafeIPAddress()`, custom IPv6 network creation, HTTP readiness loop against static-IP nginx.
- **Dependencies:** net/http client with proxy disabled, `stringid`, Podman network/IPAM.
- **Integration role:** Regression coverage for IPAM allocation correctness and user-facing error messaging.
- **Risks:** Startup/readiness race and environment networking quirks; duplicate-IP message includes container ID (string-sensitive).
- **Study notes:** Distinguish “invalid IP syntax” vs “valid but outside subnet” vs “already allocated”.

## `sources/virtualization-containers/podman/test/e2e/run_test.go`
- **Purpose:** Broad catch-all suite for `podman run`: image selection/pull behavior, rootfs mode, init, seccomp/mask/unmask, users/caps/groups, mounts/volumes, pods, cgroups, hooks, secrets, logging, restart policy, decryption, and many CLI edge cases.
- **Important symbols/config:** Local helper `forbidLinkSeccompProfile`; many env/config overrides (`CONTAINERS_CONF`, `CONTAINERS_CONF_OVERRIDE`, `PODMAN_USERNS`, `NOTIFY_SOCKET`), runtime/remote/rootless conditional paths.
- **Dependencies:** Extensive: Podman CLI, OCI runtimes, cgroups, host filesystems, registries, hooks, cryptography utilities, networking, test images.
- **Integration role:** Main behavioral contract suite for `run`; likely highest regression-detection value across subsystem boundaries.
- **Risks:** Very high complexity and flake potential (timing, host distro differences, remote/local divergence, reliance on exact error strings). Also mixes unit-like checks with integration-heavy workflows.
- **Study notes:** Best navigated by thematic clusters (pull/auth, security, mounts, cgroups, secrets, logging). Many tests encode historical regressions via comments/issues.

## `sources/virtualization-containers/podman/test/e2e/run_transient_test.go`
- **Purpose:** Verifies storage placement differences with default vs `--transient-store`, including `--rm` behavior and backend-specific DB files.
- **Important symbols/config:** Paths derived from `podmanTest.Root/RunRoot`, backend branching (`sqlite` vs bolt).
- **Dependencies:** Filesystem assertions, Podman store configuration, remote skip for transient-store override.
- **Integration role:** Guards persistence/volatility semantics for container metadata/state.
- **Risks:** Tight coupling to internal store file layout/names; backend changes can require test updates.
- **Study notes:** Useful for understanding where Podman persists container state under different storage modes.

## `sources/virtualization-containers/podman/test/e2e/run_userns_test.go`
- **Purpose:** Covers user namespace modes and mappings: explicit `uidmap/gidmap`, `keep-id`, `auto` sizing/mapping options, `container:` joins, env/config defaults, and pod inheritance.
- **Important symbols/config:** `createContainersConfFileWithCustomUserns()`, repeated `/etc/subuid` prechecks, `PODMAN_USERNS` env behavior, pod-level mapping inheritance assertions.
- **Dependencies:** `os/user`, `/proc/self/uid_map`, `/etc/subuid`, storage constants (`AutoUserNsMinSize`), runtime-specific skips (`runc` idmap gap).
- **Integration role:** Critical coverage for rootless/rootful identity isolation and compatibility with volumes/pods/build.
- **Risks:** Strong host configuration dependency (subuid/subgid availability), rootless variance, and output-format-sensitive map assertions.
- **Study notes:** Pay attention to precedence: CLI `--userns`, env `PODMAN_USERNS`, containers.conf defaults, and pod-inherited mappings.

