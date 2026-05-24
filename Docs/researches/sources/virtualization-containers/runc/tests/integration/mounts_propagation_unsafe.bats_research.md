# Research: sources/virtualization-containers/runc/tests/integration/mounts_propagation_unsafe.bats

Source group: `group-037063-a1c6b237e1bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/tests/integration/README.md`
- **Purpose:** Defines scope of integration tests (end-to-end behavior), explicitly complementary to unit tests.
- **Important symbols/config:** Uses `bats` framework; entrypoints are `make integration`, `make localintegration`, `bats tests/integration`, and `TESTPATH` filtering.
- **Dependencies:** Docker path for easiest execution; host path requires sudo + local bats installation.
- **Integration role / risks / study notes:** Operational guide for contributors; drift risk if commands or helper paths change without doc updates.

## `sources/virtualization-containers/runc/tests/integration/bootstrap-get-images.sh`
- **Purpose:** Code generator for `get-images.sh`, producing architecture-resolved image download shell code.
- **Important symbols/config:** `images[]` pins official-image metadata commits; generated script defines `get()`, `arch` normalization (`arm` + `GOARM`), and emits `BUSYBOX_IMAGE` / `DEBIAN_IMAGE`.
- **Dependencies:** `bashbrew`, `curl`, `go env`, templated metadata from Docker official-images repos.
- **Integration role / risks / study notes:** Reproducibility anchor for test rootfs; risk is stale pinned commits or template assumptions (e.g., tarball extension consistency).

## `sources/virtualization-containers/runc/tests/integration/capabilities.bats`
- **Purpose:** Validates `run`/`exec` capability handling, unknown capability tolerance, ambient capability semantics, and `NoNewPrivs`.
- **Important symbols/config:** `update_config` on `.process.capabilities.*`, `.process.noNewPrivileges`; assertions on `/proc/self/status` fields (`CapInh`, `CapPrm`, `CapEff`, `CapBnd`, `CapAmb`, `NoNewPrivs`).
- **Dependencies:** `helpers` (`setup_busybox`, `runc`, bundle lifecycle), kernel capability reporting format.
- **Integration role / risks / study notes:** Guards OCI-to-kernel capability translation; fragile to capability bit-width/format changes and kernel policy differences.

## `sources/virtualization-containers/runc/tests/integration/cgroup_delegation.bats`
- **Purpose:** Tests cgroup-v2 ownership behavior during `exec` under userns/cgroupns and cgroupfs writability combinations.
- **Important symbols/config:** `requires root cgroups_v2 systemd`; UID/GID mappings to host 100000; `set_cgroup_mount_writable`; namespace list edits.
- **Dependencies:** systemd+cgroup v2 environment, `stat -c %U /sys/fs/cgroup`.
- **Integration role / risks / study notes:** Validates delegation correctness vs accidental host-side chown; sensitive to distro/systemd delegation policy.

## `sources/virtualization-containers/runc/tests/integration/cgroups.bats`
- **Purpose:** Broad cgroup behavior suite: rootless permission rules, v1/v2 resource semantics, exec cgroup joining, freezer/pause interaction, subcgroup cleanup, unified overrides.
- **Important symbols/config:** Frequent `set_cgroups_path`, `set_resources_limit`, `set_cgroup_mount_writable`; helper checks (`check_cgroup_value`, `check_systemd_value`, `check_cpu_*`); loop device setup for IO tests.
- **Dependencies:** Many capability gates via `requires` (`cgroups_v1/v2`, `cgroups_io_weight`, `cgroups_hugetlb`, `cgroups_swap`, `cgroups_pids`, etc.), `systemd` path handling.
- **Integration role / risks / study notes:** Core regression net for cgroup manager logic; high flake/portability risk due to kernel, scheduler (BFQ), systemd version, and host policy variance.

## `sources/virtualization-containers/runc/tests/integration/checkpoint.bats`
- **Purpose:** CRIU checkpoint/restore scenarios, including pre-dump, lazy-pages, external netns, hook/config interactions, cgroup remapping, and exec process persistence.
- **Important symbols/config:** helper pipelines (`setup_pipes`, `runc_run_with_pipes`, `runc_restore_with_pipes`, `simple_cr`), CRIU flags (`--pre-dump`, `--lazy-pages`, `--manage-cgroups-mode`), netns path injection.
- **Dependencies:** `requires criu root` plus specific `criu_feature_*`; `ip netns`, background process coordination, file descriptor plumbing.
- **Integration role / risks / study notes:** Validates advanced runtime lifecycle fidelity; risk in async timing, CRIU/kernel feature matrix, and external namespace cleanup correctness.

## `sources/virtualization-containers/runc/tests/integration/cpu_affinity.bats`
- **Purpose:** Verifies exec/run CPU affinity behavior (`execCPUAffinity initial/final`, reset semantics, cpuset interactions).
- **Important symbols/config:** `INITIAL_CPU_MASK`, `first_cpu`, `cpus_to_mask`; uses `taskset` and `--debug` output matching (`nsexec ... affinity`).
- **Dependencies:** `requires smp cgroups_cpuset`; optional rootless cgroup support.
- **Integration role / risks / study notes:** Protects affinity transitions between parent, cgroup cpuset, and exec process; noted known divergence with systemd cgroup driver.

## `sources/virtualization-containers/runc/tests/integration/create.bats`
- **Purpose:** Covers `runc create` lifecycle behaviors, pre-start exec, pid-file output, and FD leak detection.
- **Important symbols/config:** `is_allowed_fdtarget()` whitelist for `/proc/$pid/fd` symlink targets; shared-pidns+rootless warning case.
- **Dependencies:** `jq`, `find`, host `/proc`; helper wrapper and rootless feature checks.
- **Integration role / risks / study notes:** Security/robustness guard for unexpected open FDs; whitelist must be maintained as runtime internals evolve.

## `sources/virtualization-containers/runc/tests/integration/cwd.bats`
- **Purpose:** Validates cwd handling with user switching and permission boundaries during create/exec.
- **Important symbols/config:** `.process.cwd`, `.process.user.uid`, rootless auxiliary path checks (`ROOTLESS_AUX_DIR`, `ROOTLESS_AUX_UID`).
- **Dependencies:** root/rootless-idmap modes, bind mount config edits.
- **Integration role / risks / study notes:** Ensures correct order of credential setup vs `chdir`; regressions likely if init sequence changes.

## `sources/virtualization-containers/runc/tests/integration/debug.bats`
- **Purpose:** Confirms `--debug` logging routing and format for run.
- **Important symbols/config:** `check_debug()` checks key debug messages; tests `--log`, `--log-format text/json`.
- **Dependencies:** file logging and stderr capture through bats.
- **Integration role / risks / study notes:** Helps preserve operator diagnostics contract; brittle to debug string changes.

## `sources/virtualization-containers/runc/tests/integration/delete.bats`
- **Purpose:** Tests delete paths (`delete`, `--force`) across normal, paused, host-pidns, subcgroup, and failed-systemd-unit states.
- **Important symbols/config:** shared helper `test_runc_delete_host_pidns`; cgroup path checks and systemd state checks.
- **Dependencies:** freezer/cgroup features, systemd version behavior, rootless mode conditions.
- **Integration role / risks / study notes:** Ensures process/cgroup cleanup and state removal are reliable; major variance comes from systemd auto-clean and cgroup driver differences.

## `sources/virtualization-containers/runc/tests/integration/dev.bats`
- **Purpose:** Device-node and device-cgroup permission behavior; regression checks around systemd interactions.
- **Important symbols/config:** manipulates `.linux.resources.devices` allow/deny rules, `.linux.devices`, capability additions (`CAP_SYSLOG`, `CAP_MKNOD`).
- **Dependencies:** root for privileged device tests, gcc for helper binary, systemd for daemon-reload tests.
- **Integration role / risks / study notes:** Validates security boundaries for device access before/after `runc update`; sensitive to kernel cgroup/device semantics.

## `sources/virtualization-containers/runc/tests/integration/env.bats`
- **Purpose:** Environment variable precedence/default behavior for run and exec (`-p process.json`).
- **Important symbols/config:** HOME override cases, duplicate var dedup checks, newline env value test.
- **Dependencies:** shell env behavior and runc env merge logic.
- **Integration role / risks / study notes:** Prevents subtle compatibility regressions with Docker/container expectations; brittle where shell output formatting differs.

## `sources/virtualization-containers/runc/tests/integration/events.bats`
- **Purpose:** Tests `runc events` stats stream, interval behavior, PSI/hugetlb fields, and OOM events.
- **Important symbols/config:** helper `test_events(interval,retry)`, JSON assertions via `jq`, concurrent logger+killer subshells.
- **Dependencies:** cgroup support, root for some PSI/OOM paths, swap config for OOM forcing.
- **Integration role / risks / study notes:** Validates observability API contract; race/timing and host load can cause flakes.

## `sources/virtualization-containers/runc/tests/integration/exec.bats`
- **Purpose:** Exhaustive `exec` behavior: exit codes, pid-files, env/user/gids, fd preservation, debug logging, cgroup subpath semantics, fallback behaviors.
- **Important symbols/config:** `--user`, `--additional-gids`, `--preserve-fds`, `--cgroup`, `--process`; checks cgroup join restrictions and fallback to init cgroup.
- **Dependencies:** root/rootless-idmap/cgroup v1/v2 matrices, `jq`, helper wrappers.
- **Integration role / risks / study notes:** High-value lifecycle/API regression coverage; risk concentrated in cgroup-v2 domain-controller behavior and userns interactions.

## `sources/virtualization-containers/runc/tests/integration/get-images.sh`
- **Purpose:** Generated downloader resolving busybox/debian rootfs tarballs per architecture and exporting env vars.
- **Important symbols/config:** `arch` normalization, `case` per arch with pinned commit URLs, `get()` fetch with retry, outputs `BUSYBOX_IMAGE` and `DEBIAN_IMAGE`.
- **Dependencies:** `go`, `curl`, writable `testdata`.
- **Integration role / risks / study notes:** Foundational test fixture source; mismatched archive extension or dead pinned URLs can break all integration tests.

## `sources/virtualization-containers/runc/tests/integration/help.bats`
- **Purpose:** CLI help contract tests for global and subcommands.
- **Important symbols/config:** validates `NAME` banner and command usage lines for known commands list.
- **Dependencies:** root-only gating for stable environment assumptions.
- **Integration role / risks / study notes:** Low-level UX regression detector for CLI docs/help parsing consumers.

## `sources/virtualization-containers/runc/tests/integration/helpers.bash`
- **Purpose:** Central integration harness: environment setup, bundle/image prep, wrappers, requirement gating, cgroup/systemd helpers, cleanup utilities.
- **Important symbols/config:** core functions (`runc`, `__runc`, `update_config`, `requires`, `set_cgroups_path`, `setup_busybox/debian`, `teardown_bundle`, `check_*` validators); initializes image variables via `get-images.sh`.
- **Dependencies:** `jq`, `tar`, `systemctl`, `criu`, kernel feature files, helper binaries in `tests/cmd/_bin`.
- **Integration role / risks / study notes:** Single most critical integration glue layer; broad blast radius from helper changes; contains distro/kernel workarounds and feature-detection logic worth focused study.

## `sources/virtualization-containers/runc/tests/integration/hooks.bats`
- **Purpose:** Hook execution failure handling and behavior preservation tests.
- **Important symbols/config:** tests hook phases (`prestart`, `createRuntime`, `createContainer`, `startContainer`, `poststart`), hook argv preservation, env inheritance for `startContainer`.
- **Dependencies:** hook binaries in container (`/bin/true`, `/bin/false`, `/bin/busybox`, script in rootfs).
- **Integration role / risks / study notes:** Protects OCI hook semantics and backward compatibility; output may vary for poststart due to timing.

## `sources/virtualization-containers/runc/tests/integration/hooks_so.bats`
- **Purpose:** Validates hook-driven injection of shared libraries and runtime availability (`ldconfig` visibility).
- **Important symbols/config:** generated `.so` libraries, createRuntime/createContainer hooks mounting libs into container FS, `startContainer` runs `ldconfig`.
- **Dependencies:** root, no-systemd, Debian image, gcc, `nsenter`, mount operations.
- **Integration role / risks / study notes:** Exercises advanced hook/mount namespace behavior; fragile due to mount ordering and namespace assumptions.

## `sources/virtualization-containers/runc/tests/integration/host-mntns.bats`
- **Purpose:** Tests running without mount namespace isolation plus hook side effects.
- **Important symbols/config:** removes mount namespace from config; sets empty `maskedPaths`/`readonlyPaths`; checks host-side marker file creation.
- **Dependencies:** root, host mount cleanup workaround (`umount -R --lazy`).
- **Integration role / risks / study notes:** Validates dangerous/edge host-mntns mode; explicit teardown compensates for known unmount limitation.

## `sources/virtualization-containers/runc/tests/integration/idmap.bats`
- **Purpose:** Large matrix for idmapped mount behavior with/without userns, recursive flags (`idmap`, `ridmap`), multi-mapping cases, bind trees, implied mappings.
- **Important symbols/config:** setup helpers for mappings and host bind mounts, kernel/userns requirements, overflow UID/GID assertions.
- **Dependencies:** root, kernel >=5.12, filesystem idmap support (`requires_idmap_fs`), Debian image.
- **Integration role / risks / study notes:** Critical correctness surface for modern mount APIs; high complexity and susceptibility to kernel/filesystem-specific behavior changes.

## `sources/virtualization-containers/runc/tests/integration/ioprio.bats`
- **Purpose:** Confirms OCI `process.ioPriority` application for init and exec, with process-level override via `--process`.
- **Important symbols/config:** checks `ionice` output for class/priority.
- **Dependencies:** Debian image with `ionice`.
- **Integration role / risks / study notes:** Small but important scheduler/I/O QoS contract test.

## `sources/virtualization-containers/runc/tests/integration/kill.bats`
- **Purpose:** Signal delivery and cleanup semantics, including host-pidns/shared-pidns edge cases and init-gone scenarios.
- **Important symbols/config:** `test_host_pidns_kill` helper, optional `KILL_INIT`, cgroup process-list verification.
- **Dependencies:** freezer/cgroup support, rootless/systemd version conditional skips.
- **Integration role / risks / study notes:** Complements delete tests for process lifecycle correctness; sensitive to systemd auto-clean behavior.

## `sources/virtualization-containers/runc/tests/integration/list.bats`
- **Purpose:** Verifies `runc list` output in table, quiet, and JSON formats across alternate state root.
- **Important symbols/config:** uses `ALT_ROOT`, checks ordering/content patterns including bundle path and statuses.
- **Dependencies:** CLI output formats and state-root routing.
- **Integration role / risks / study notes:** Guards state listing API/UX; brittle to formatting changes.

## `sources/virtualization-containers/runc/tests/integration/mask.bats`
- **Purpose:** Tests masked path enforcement for files/directories, duplicate masking idempotence, symlink safety (`/proc`/`/sys`), shared tmpfs behavior.
- **Important symbols/config:** extends `.maskedPaths`, validates RO/op-not-permitted behavior and mount counts.
- **Dependencies:** root for some `/sys` behavior.
- **Integration role / risks / study notes:** Security-focused mount masking regression coverage (symlink attack prevention, consistency guarantees).

## `sources/virtualization-containers/runc/tests/integration/memorypolicy.bats`
- **Purpose:** Validates NUMA memory policy config parsing and syscall effects (`interleave`, `bind`, `preferred`, flags).
- **Important symbols/config:** `.linux.memoryPolicy {mode,nodes,flags}` and `/proc/self/numa_maps` output assertions.
- **Dependencies:** kernel NUMA policy support via container environment.
- **Integration role / risks / study notes:** Ensures input validation + runtime behavior; error-string checks may be brittle.

## `sources/virtualization-containers/runc/tests/integration/mounts.bats`
- **Purpose:** Wide mount behavior suite: tmpfs options/mode inheritance, bind mounts, symlink safety, cgroup mount ro checks, complex mount ordering including idmap and userns.
- **Important symbols/config:** helper functions (`test_ro_cgroup_mount`, `config_add_bind_mount`, `test_mount_order`, `test_mount_target`), many `update_config` mount mutations.
- **Dependencies:** kernel features (`cgroupns`, idmap requirements), root for some tests.
- **Integration role / risks / study notes:** Core mount correctness/security coverage (includes CVE-linked cases); complex ordering and host-kernel semantics are principal fragility points.

## `sources/virtualization-containers/runc/tests/integration/mounts_propagation.bats`
- **Purpose:** Checks `linux.rootfsPropagation=shared` effect inside container root mount.
- **Important symbols/config:** `findmnt` assertion on `/`.
- **Dependencies:** root + Debian.
- **Integration role / risks / study notes:** Simple propagation contract test for standard mode.

## `sources/virtualization-containers/runc/tests/integration/mounts_propagation_unsafe.bats`
- **Purpose:** Validates `rootfsPropagation=slave` using an isolated host mount namespace to avoid global side effects.
- **Important symbols/config:** namespace orchestration (`unshare`, `nsenter`), `runc_in_mount_namespace`.
- **Dependencies:** root and mount-namespace tooling availability.
- **Integration role / risks / study notes:** Safety harness around propagation tests; cleanup correctness is critical to avoid host leakage.

## `sources/virtualization-containers/runc/tests/integration/mounts_recursive.bats`
- **Purpose:** Tests recursive bind semantics (`ro` vs `rro`) and recursive atime option propagation (`ratime`, `rnoatime`, etc.).
- **Important symbols/config:** host tmpfs+submount volume fixture, `findmnt` option checks.
- **Dependencies:** root for external mounts, kernel >=5.12 for recursive readonly/atime flags.
- **Integration role / risks / study notes:** Covers newer recursive mount option behavior; can vary by kernel option support.

## `sources/virtualization-containers/runc/tests/integration/mounts_sshfs.bats`
- **Purpose:** Exercises bind-remount flag semantics against FUSE/sshfs mounts, especially locked flag behavior with/without userns.
- **Important symbols/config:** `setup_sshfs*`, `pass_sshfs_bind_flags`/`fail_sshfs_bind_flags`, extensive mount flag assertions.
- **Dependencies:** root, `sshfs` (with tmpfs fallback), `fusermount`, userns mapping support.
- **Integration role / risks / study notes:** Regression net for nuanced mount-flag translation/remount logic; inherently environment-sensitive and includes acknowledged FIXME semantics.

## `sources/virtualization-containers/runc/tests/integration/netdev.bats`
- **Purpose:** Tests `linux.netDevices` transfer/rename and attribute persistence (IP/MTU/MAC/scope) across container namespaces.
- **Important symbols/config:** netns setup helpers; config entries like `.linux.netDevices |= {"dummy0": {...}}`.
- **Dependencies:** root, `iproute2`, dummy netdev support.
- **Integration role / risks / study notes:** Validates network device handoff lifecycle; cleanup and namespace ownership handling are key reliability points.

## `sources/virtualization-containers/runc/tests/integration/no_pivot.bats`
- **Purpose:** Security check that `--no-pivot` run does not expose host-dangerous bare `/proc` behavior.
- **Important symbols/config:** container command attempts `mount -t proc ...` and `sysrq-trigger`; expects permission failure.
- **Dependencies:** root and capability setup.
- **Integration role / risks / study notes:** Narrow hardening test for legacy/no-pivot mode.

## `sources/virtualization-containers/runc/tests/integration/pause.bats`
- **Purpose:** Pause/resume state transition tests, including non-existent target behavior.
- **Important symbols/config:** `requires cgroups_freezer`, optional `set_cgroups_path` in rootless mode.
- **Dependencies:** freezer controller availability.
- **Integration role / risks / study notes:** Basic lifecycle command correctness around freezer integration.

## `sources/virtualization-containers/runc/tests/integration/personality.bats`
- **Purpose:** Validates Linux personality (`LINUX32`/`LINUX`) on run and exec, including seccomp-blocked `personality` syscall case.
- **Important symbols/config:** `.linux.personality`, optional `.linux.seccomp` denying `personality`.
- **Dependencies:** `arch_x86_64` requirement.
- **Integration role / risks / study notes:** Ensures runtime sets personality independent of in-container syscall access path.

## `sources/virtualization-containers/runc/tests/integration/pidfd-socket.bats`
- **Purpose:** Tests `--pidfd-socket` handling for create/run/exec and signal-driven process termination.
- **Important symbols/config:** helper daemon (`setup_pidfd_kill`, `pidfd_kill`), exec sub-cgroup placement checks.
- **Dependencies:** root, kernel >=5.3, cgroup v1/v2 variants.
- **Integration role / risks / study notes:** Validates pidfd integration and async control path correctness.

## `sources/virtualization-containers/runc/tests/integration/ps.bats`
- **Purpose:** Verifies `runc ps` outputs (default, json, `-e -x`) and behavior after container stop.
- **Important symbols/config:** setup runs a detached container; rootless requires cgroup support.
- **Dependencies:** host `ps` format expectations.
- **Integration role / risks / study notes:** Basic observability/UX coverage; output-format fragility expected.

## `sources/virtualization-containers/runc/tests/integration/rlimits.bats`
- **Purpose:** Validates RLIMIT_NOFILE application for run and exec across equal/above/below host hard limits.
- **Important symbols/config:** helpers `run_check_nofile`, `exec_check_nofile`; config `.process.rlimits`.
- **Dependencies:** `prlimit`, root needed for above-hard-limit cases.
- **Integration role / risks / study notes:** Protects resource-limit propagation and privilege behavior.

## `sources/virtualization-containers/runc/tests/integration/root.bats`
- **Purpose:** Confirms `--root` state directory isolation between default and alternate roots.
- **Important symbols/config:** `ALT_ROOT` state path and cross-root state visibility assertions.
- **Dependencies:** dual running containers with different state roots.
- **Integration role / risks / study notes:** Ensures multi-root isolation semantics for operators/tools.

## `sources/virtualization-containers/runc/tests/integration/run.bats`
- **Purpose:** Core `run` behavior: `--keep`, cgroup existence semantics, hostname/domainname, tmpfs permission behavior, `/proc/self/exe` clone mode, namespace-joining flows.
- **Important symbols/config:** many `update_config` mutations; helper checks for cgroups/systemd; namespace join uses target container PID paths.
- **Dependencies:** optional root/rootless-idmap/timens/cgroup features; fsopen capability detection.
- **Integration role / risks / study notes:** Central end-to-end run coverage; includes compatibility and security-relevant regressions (execve error handling, HOME default).

## `sources/virtualization-containers/runc/tests/integration/scheduler.bats`
- **Purpose:** Tests process scheduler attribute application and conflict detection with CPU affinity/cpuset constraints.
- **Important symbols/config:** `.process.scheduler` (policies, flags, runtime/deadline/period); validates via `chrt`.
- **Dependencies:** root, SMP for conflict test.
- **Integration role / risks / study notes:** Guards scheduler config plumbing and user-facing error clarity for invalid combinations.

## `sources/virtualization-containers/runc/tests/integration/seccomp-notify-compat.bats`
- **Purpose:** Compatibility guard for kernels `<5.6`: seccomp notify should fail with clear unsupported error.
- **Important symbols/config:** gate via `is_kernel_gte 5.6`; profile uses `SCMP_ACT_NOTIFY` and listener path.
- **Dependencies:** x86_64 and seccomp agent setup.
- **Integration role / risks / study notes:** Prevents silent misbehavior on old kernels by enforcing explicit failure path.

## `sources/virtualization-containers/runc/tests/integration/seccomp-notify.bats`
- **Purpose:** Full seccomp-notify behavior matrix: run/exec paths, listener handling, important syscall interception, flag handling, agent failure modes, hooks FD isolation.
- **Important symbols/config:** `scmp_act_notify_template`, listener socket/metadata, optional `SECCOMP_FILTER_FLAG_WAIT_KILLABLE_RECV`.
- **Dependencies:** kernel >=5.6, x86_64, seccomp agent helper, root for exec paths.
- **Integration role / risks / study notes:** High-value coverage of userspace notification integration; async agent lifecycle and kernel/libseccomp version variability are key risks.

## `sources/virtualization-containers/runc/tests/integration/seccomp.bats`
- **Purpose:** Traditional seccomp action coverage (`ERRNO`, explicit errnoRet, `KILL`, filter flags) plus syscall compatibility and hook enforcement checks.
- **Important symbols/config:** compiles static test binaries from `testdata`; `flags_value()` computes expected numeric debug flags.
- **Dependencies:** gcc/static toolchain, seccomp support, `jq` in some paths.
- **Integration role / risks / study notes:** Core syscall-filter correctness suite; debug-string and flag-support variability can affect stability.

## `sources/virtualization-containers/runc/tests/integration/selinux.bats`
- **Purpose:** SELinux integration checks for container run/exec labels and session keyring label behavior, with and without userns.
- **Important symbols/config:** relabels copied `runc` and rootfs (`chcon`), checks helper `key_label` output; gathers AVC logs in teardown.
- **Dependencies:** root, SELinux enabled, `ausearch` optional.
- **Integration role / risks / study notes:** Critical MAC-policy compatibility verification; environment-specific labeling policies may affect reproducibility.

## `sources/virtualization-containers/runc/tests/integration/spec.bats`
- **Purpose:** Validates generated spec usability and schema conformance against runtime-spec reference.
- **Important symbols/config:** derives runtime-spec ref from `go.mod`; builds `validate.go`; validates `config.json`.
- **Dependencies:** git, go toolchain, network access for clone.
- **Integration role / risks / study notes:** Ensures OCI spec compatibility; brittle to external repo availability and version pin interpretation.

## `sources/virtualization-containers/runc/tests/integration/start.bats`
- **Purpose:** Minimal create/start lifecycle validation.
- **Important symbols/config:** checks state transitions created -> running -> deleted.
- **Dependencies:** standard helper setup/teardown.
- **Integration role / risks / study notes:** Baseline command path sanity test.

## `sources/virtualization-containers/runc/tests/integration/start_detached.bats`
- **Purpose:** Detached run behavior including non-root uid/gid and pid-file emission (including changed CWD).
- **Important symbols/config:** `-d`, `--pid-file`, uid/gid rewrites via `update_config`.
- **Dependencies:** rootless-idmap for non-root user case.
- **Integration role / risks / study notes:** Verifies detached lifecycle interface and metadata output correctness.

## `sources/virtualization-containers/runc/tests/integration/start_hello.bats`
- **Purpose:** Basic run output checks plus edge cases: non-root exec-bit with `CAP_DAC_OVERRIDE`, rootfs `"."`, pid-file, rootless host pidns, redundant seccomp rules.
- **Important symbols/config:** mutable uid/gid, capability expansion, rootfs path rewrite, proc bind workaround for rootless host pidns.
- **Dependencies:** root for ownership/permission case; rootless feature gating.
- **Integration role / risks / study notes:** Mix of smoke and targeted regressions around startup compatibility and historical issues.

## `sources/virtualization-containers/runc/tests/integration/state.bats`
- **Purpose:** `state` command behavior across absent, running, stopped, paused, resumed, and deleted lifecycle stages.
- **Important symbols/config:** combines `kill/delete` and `pause/resume` flows.
- **Dependencies:** root for pause/resume path due to cgroup expectations in this test.
- **Integration role / risks / study notes:** Ensures state reporting consistency with lifecycle actions.

## `sources/virtualization-containers/runc/tests/integration/timens.bats`
- **Purpose:** Tests time namespace offset validation and propagation for run/exec, with and without userns.
- **Important symbols/config:** `.linux.namespaces += {"type":"time"}`, `.linux.timeOffsets` for `monotonic` and `boottime`.
- **Dependencies:** kernel timens support; root for userns+timens case.
- **Integration role / risks / study notes:** Covers newer namespace feature correctness and misconfiguration error paths.

