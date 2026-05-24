# Research: sources/virtualization-containers/podman/test/e2e/run_cgroup_parent_test.go

Source group: `group-034834-8d1907f52a3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/e2e/pull_test.go`
- **Purpose:** End-to-end validation of `podman pull` across tags, digests, manifest lists, archive/directory transports, platform selection, progress output, imagestore split, and decryption flows.
- **Important symbols/config:** heavy use of `ALPINE`, `ALPINELISTDIGEST`, `ALPINEARM64DIGEST`, `ALPINEARM64ID`; registry/cache branching via `UsingCacheRegistry()`; temporary storage override via `CONTAINERS_STORAGE_CONF_OVERRIDE`; helper `decryptionTestHelper`.
- **Dependencies:** Ginkgo/Gomega/gexec; integration helpers (`Podman`, `PodmanNoCache`, `WaitContainerReady`, `WriteRSAKeyPair`, `GetPortLock`); local registry container image.
- **Integration role:** Guards pull-path correctness across transports (`docker-archive:`, `oci-archive:`, `dir:`, `oci:`), image-reference normalization semantics, and repo digest/tag behavior that downstream commands (`inspect`, `rmi`, `run`) depend on.
- **Risks:** assertions include environment-sensitive error strings (401 vs 404 cache registry); architecture/remote skips can hide regressions; long test has many side effects (env vars, temp files, registry containers).
- **Study notes:** focus on digest-vs-tag identity expectations and `--arch/--platform` incompatibility checks; this file is the main contract for multi-arch pull semantics in e2e.

## FILE: `sources/virtualization-containers/podman/test/e2e/push_test.go`
- **Purpose:** E2E coverage for `podman push` across transports, compression behavior, local registry auth/TLS, encryption, digest file output, and multiple signing mechanisms (sigstore/sequoia).
- **Important symbols/config:** `testSequoiaKeyFingerprint`; compression flags `--compression-format`, `--force-compression`; signing flags `--sign-by-sigstore-private-key`, `--sign-by-sigstore`, `--sign-by-sq-fingerprint`; policy generation via `generatePolicyFile`.
- **Dependencies:** Ginkgo/Gomega/gexec; `simplesequoia`, `archive.DetectCompression`, external tools (`skopeo`, `htpasswd`, `docker`, `systemctl`), writable `/etc/containers/*` in some paths.
- **Integration role:** Validates push manifests/layers as consumed by registries and clients, especially around format/compression reuse semantics and signature enforcement.
- **Risks:** strong host coupling (docker daemon, systemd, rootful `/etc` writes, cert dirs); expected error text includes known upstream bug wording; remote/local feature disparity branches.
- **Study notes:** key coverage is “compression reuse unless force enabled” and signature policy enforcement round trips (unsigned reject, signed accept).

## FILE: `sources/virtualization-containers/podman/test/e2e/quadlet_test.go`
- **Purpose:** Comprehensive generator test harness for Quadlet conversion from `.container/.kube/.network/.image/.build/.pod/.volume/.artifact` inputs to systemd units.
- **Important symbols/config:** `quadletTestcase` struct; assertion dispatcher `doAssert`; parser-based checks (`assert-key-*`, `assert-podman-*`); service naming via `calcServiceName`; template handling `getGenericTemplateFile`.
- **Dependencies:** Quadlet test fixtures under `quadlet/`; `go-shellwords`, systemd unit `parser`, `version.Version`; extensive `DescribeTable` matrices.
- **Integration role:** Defines regression contract for Quadlet translation semantics, CLI arg rendering in generated unit `Exec*`, dependency wiring, warnings/errors, and dry-run output.
- **Risks:** very broad table-driven scope makes failures noisy; brittle string/regex assertions on generated units; fixture correctness is critical to trust.
- **Study notes:** treat this as the canonical behavior spec for Quadlet conversion; helper assertion APIs mirror conversion guarantees and are reusable mental model for debugging generator regressions.

## FILE: `sources/virtualization-containers/podman/test/e2e/rename_test.go`
- **Purpose:** Validate `podman rename` for nonexistent containers, invalid names, running containers, containers with exec sessions, and pod infra-member rename behavior.
- **Important symbols/config:** name regex enforcement (`[a-zA-Z0-9][a-zA-Z0-9_.-]*`); event check via `podman events --filter container=...`.
- **Dependencies:** basic container/pod lifecycle helpers and CLI calls.
- **Integration role:** Confirms rename updates identity references consistently across listing, events, and pod-related name reuse.
- **Risks:** event stream assertions can be timing-sensitive; name-collision scenarios are only partially covered.
- **Study notes:** last test verifies rename frees old/new names correctly after pod removal, useful for namespace ownership semantics.

## FILE: `sources/virtualization-containers/podman/test/e2e/restart_test.go`
- **Purpose:** Broad restart semantics for stopped/running/multiple/latest/all containers, pod member restart hostfile behavior, timeout handling, cidfile usage, and filters.
- **Important symbols/config:** `--all`, `--running`, `--latest`, `--cidfile`, `--filter`; state-change check via `StartedAt`; timeout path with `STOPSIGNAL=SIGKILL`.
- **Dependencies:** helpers `RunLsContainer`, `RunTopContainer`, `WaitForContainer`, `CreatePod`; remote-mode branching.
- **Integration role:** Protects operational guarantees for restart selector flags and lifecycle transitions used by automation scripts.
- **Risks:** time-based assertions (`>2s <10s`) can be flaky under load; remote behavior differs (`-l`/stderr expectations).
- **Study notes:** invalid flag-combination tests encode CLI contract boundaries; filter cases demonstrate only valid with `--all` patterns.

## FILE: `sources/virtualization-containers/podman/test/e2e/rm_test.go`
- **Purpose:** E2E tests for `podman rm` on created/stopped/running containers, force/all/latest/cidfile/ignore/filter modes, and dependency removal.
- **Important symbols/config:** mutual exclusion checks for `--all`, `--latest`, `--cidfile`; force with timeout `-t0`; filter labels including comma values.
- **Dependencies:** lifecycle helpers (`RunTopContainer`, counts via `NumberOfContainers`), CLI-only checks.
- **Integration role:** Validates container deletion semantics and selector behavior relied upon by cleanup tooling.
- **Risks:** output differences local vs remote (`--ignore` expectations) can obscure regressions if not run in both modes.
- **Study notes:** `rm -fa` dependency case is important for network namespace-linked containers (`--network container:<name>`).

## FILE: `sources/virtualization-containers/podman/test/e2e/rmi_test.go`
- **Purpose:** E2E coverage for image removal: by tag/short/fq name/id, forced removal rules, parent-child image graphs, pruning behavior, alias command parity, and concurrent removals.
- **Important symbols/config:** `CACHE_IMAGES` baseline counts; force requirement when multiple tags; `--no-prune`; concurrent goroutine removal stress.
- **Dependencies:** image build/commit flows, shared-layer images, `sync.WaitGroup`.
- **Integration role:** Defines safety and consistency guarantees for image GC/removal under both normal and race-prone conditions.
- **Risks:** image-count assertions depend on architecture cache set (many AMD64 skips); concurrent test is race-sensitive by design.
- **Study notes:** failure text for “delete by ID with multiple tags” is explicit API contract; concurrent test targets historical storage race class.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_aardvark_test.go`
- **Purpose:** Validates DNS/service discovery behavior from Aardvark DNS across varying network topologies, aliases, and reverse lookup behavior.
- **Important symbols/config:** network creation via `createNetworkName`; name/IP assertions through `digShort`; reverse PTR checks include short container ID names.
- **Dependencies:** custom networks, running `NGINX_IMAGE`, `dig` inside containers.
- **Integration role:** Ensures podman network DNS integration behaves predictably for single/multi-network attachment and aliasing.
- **Risks:** networking timing and DNS propagation may cause flakes; many moving pieces (multiple networks/containers).
- **Study notes:** tests 4/5/6 map connectivity boundaries and bridge cases between disjoint and shared networks.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_apparmor_test.go`
- **Purpose:** Confirms AppArmor profile behavior for default, privileged, explicit profile, invalid profile, unconfined mode, and disabled-host behavior.
- **Important symbols/config:** `skipIfAppArmorEnabled/Disabled`; default `apparmor.Profile`; profile load via `apparmor_parser -Kr`.
- **Dependencies:** host AppArmor availability, local profile parser tool, inspect field `AppArmorProfile`.
- **Integration role:** Validates runtime security profile wiring and expected failure mode when profile is unavailable.
- **Risks:** host-security-feature dependence; profile parser availability and permissions can vary.
- **Study notes:** tests clearly separate enabled-vs-disabled host semantics; privileged behavior intentionally strips default profile unless explicitly set.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_cgroup_parent_test.go`
- **Purpose:** Verifies `--cgroup-parent` behavior across cgroupfs/systemd managers and containerized/non-containerized environments.
- **Important symbols/config:** `cgroupRoot=/sys/fs/cgroup`; checks on `/proc/self/cgroup` / `/proc/1/cgroup`; explicit manager override `--cgroup-manager=cgroupfs`.
- **Dependencies:** host cgroup layout and permissions; skip logic on manager/mode/remote.
- **Integration role:** Guards placement semantics for container cgroups, critical for resource hierarchy control.
- **Risks:** highly environment-specific; directly manipulates cgroup directories/files and may fail on restrictive hosts.
- **Study notes:** “always honor `--cgroup-parent`” case is key regression guard for explicit user override precedence.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_cleanup_test.go`
- **Purpose:** Ensures mount cleanup after detached containers are stopped and explicitly cleaned up, in both rootful and rootless (`unshare`) paths.
- **Important symbols/config:** `container cleanup` command; mount visibility checks via system `mount` and `podman mount --no-trunc`.
- **Dependencies:** remote/rootless gating, `podman unshare`, mount namespace behavior.
- **Integration role:** Protects against mount leakage after container exit, important for storage stability.
- **Risks:** mount output parsing by substring can be brittle; namespace differences between rootful/rootless.
- **Study notes:** explicit cleanup step is required for unmount in test logic, reflecting lifecycle nuance.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_cpu_test.go`
- **Purpose:** Tests CPU/cpuset-related runtime limits and flag conflict/error behavior.
- **Important symbols/config:** pre-check enables `+cpuset` in `cgroup.subtree_control`; validates `cpu.max`, `cpu.weight`, `cpuset.*.effective`; conflict checks for `--cpus` with period/quota.
- **Dependencies:** cgroup v2 files and controller availability; skip when cpuset unavailable.
- **Integration role:** Verifies mapping of CLI resource flags to effective cgroup enforcement and validation logic.
- **Risks:** requires writable cgroup controller configuration; behavior differs across cgroup versions/kernels.
- **Study notes:** `cpu-rt-*` tests assert warning behavior (not hard fail) on cgroup v2.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_device_test.go`
- **Purpose:** Covers device passthrough syntax/permissions, directory devices, privileged defaults, CDI device injection, and denial of non-default device access.
- **Important symbols/config:** helper `createContainersConfFileWithDevices`; device spec forms (`host[:ctr][:mode]`); CDI selectors (`vendor.com/device=myKmsg`); `CONTAINERS_CONF` override.
- **Dependencies:** host `/dev` nodes, root/rootless distinctions, optional `/etc/cdi`, external `cp`, remote service restart for config propagation.
- **Integration role:** Validates core security/compatibility behavior of `--device` and CDI integration paths.
- **Risks:** host kernel/device policy variance (`/dev/kmsg`, capabilities); tests include TODOs where negative-path verification is incomplete.
- **Study notes:** includes rare race mitigation comments around reading `/dev/kmsg`; useful context for flaky failures.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_dns_test.go`
- **Purpose:** Validates DNS-related run flags and host mappings (`--dns`, `--dns-search`, `--dns-opt`, `--add-host`, `--hostname`) plus conflict rules with network modes.
- **Important symbols/config:** checks `/etc/resolv.conf`, `/etc/hosts`, `/etc/hostname`; conflict expectations for `--network container|none`.
- **Dependencies:** container filesystem content and CLI validation logic.
- **Integration role:** Confirms container name-resolution configuration behavior and CLI guardrails.
- **Risks:** host resolver defaults may influence baseline lines, though tests mostly assert specific injected entries.
- **Study notes:** `--network host` with `--dns` is explicitly allowed in this suite.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_entrypoint_test.go`
- **Purpose:** Tests precedence and edge cases for image `ENTRYPOINT`/`CMD` vs user command/`--entrypoint`.
- **Important symbols/config:** dynamically built images; special handling for legacy `crun` exit-126 case; regex-based not-found expectations.
- **Dependencies:** image build helper and runtime behavior from OCI runtime.
- **Integration role:** Defines command-resolution contract for run execution path.
- **Risks:** runtime-version-specific errors (crun compatibility branch); output line-count assertions depend on image content stability.
- **Study notes:** key semantic checks are override precedence and explicit empty `--entrypoint` behavior.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_env_test.go`
- **Purpose:** Verifies environment variable propagation/override, merge semantics, host-env import, and proxy forwarding behavior.
- **Important symbols/config:** `--env`, `--env-merge`, `--env-host`, `--http-proxy`; remote service restart in proxy test to separate client/server env.
- **Dependencies:** host env state (`os.Setenv`/`Unsetenv`), remote service control helpers.
- **Integration role:** Protects env construction logic and precedence model used by many workloads.
- **Risks:** mutable global env can leak between tests if cleanup fails; remote-mode behavior differs (e.g., `--env-host` unsupported).
- **Study notes:** `--env-merge` uses existing image env expansion; unset source vars produce empty substitutions.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_exit_test.go`
- **Purpose:** Confirms run exit-code mapping for generic CLI errors, cannot-invoke errors, command-not-found, and container process exit propagation.
- **Important symbols/config:** constants from `define` (`ExecErrorCodeGeneric`, `ExecErrorCodeCannotInvoke`, `ExecErrorCodeNotFound`).
- **Dependencies:** runtime error-message variants handled via regex.
- **Integration role:** Encodes user-facing contract for standardized exit codes in scripting/automation contexts.
- **Risks:** error text varies by runtime/backend, hence regex complexity.
- **Study notes:** this file is a compact “exit code contract” reference.

## FILE: `sources/virtualization-containers/podman/test/e2e/run_memory_test.go`
- **Purpose:** Tests memory-related limits (`memory.max`, `memory.low`, `memory.swap.max`) and OOM state reporting.
- **Important symbols/config:** flags `--memory`, `--memory-reservation`, `--memory-swap`, `--oom-score-adj`; inspect fields `State.OOMKilled` and `State.ExitCode`.
- **Dependencies:** cgroup memory files; host `vm.overcommit_memory` setting for OOM test gate.
- **Integration role:** Validates resource-limit enforcement and postmortem status reporting used by operators/monitoring.
- **Risks:** OOM behavior is kernel/host dependent; test gates reduce but do not eliminate flakiness.
- **Study notes:** distinguishes true OOM kill (`true 137`) from normal exit (`false 0`) as explicit regression signal.

