# Research: sources/virtualization-containers/podman/test/system/195-run-namespaces.bats

Source group: `group-034875-e18b41bf7b7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/system/065-cp.bats`
- Purpose: exhaustive system coverage of `podman cp` for file/dir copy semantics across host↔container and container↔container.
- Important symbols/config: table-driven cases via `parse_table`; `defer-assertion-failures`; running vs created container states; `--overwrite`; dot notation (`dir/.`, `test1.`); stdin/stdout tar mode (`-`); wildcard/symlink edge paths.
- Dependencies: `helpers` (`run_podman`, `wait_for_ready`, `is_remote`, `is_rootless`, `is_cgroupsv2`, `safename`, etc.).
- Integration role: regression net for path resolution, ownership, volume/mount resolution, symlink traversal safety, and archive-stream behavior.
- Risks: very stateful and timing-sensitive; heavy filesystem assumptions (`/tmp` empty), backend/runtime differences, and message regex brittleness.
- Study notes: focus on source/dest normalization rules, created-container copy-up behavior, and security-oriented symlink/wildcard denial tests.

### `sources/virtualization-containers/podman/test/system/070-build.bats`
- Purpose: broad behavioral contract for `podman build`/`buildx` (CLI flags, context handling, caching, ignore rules, pull policies, metadata, security opts).
- Important symbols/config: dynamic Containerfiles, `CONTAINERS_CONF(_OVERRIDE)`, `BUILDAH_LAYERS`, `--pull=*`, `--layers`, `--ignorefile`, `--build-arg`, `--dns-search`, `--runtime`, `--logfile`, `--security-opt`, `--ulimit`.
- Dependencies: `helpers`, `helpers.network`, `helpers.registry`; registry setup and local HTTP server; `jq`, `tar`, `timeout`.
- Integration role: validates Podman↔Buildah integration and many historical regressions (cache invalidation, stdin handling, ignore precedence, remote/local differences).
- Risks: high flake potential from parallelism, network/registry reliance, output-format coupling, and runtime/storage-driver-specific expectations.
- Study notes: map tests by theme (input source, context filtering, cache/pull policy, runtime/security, inspect/tree output) to reduce cognitive load.

### `sources/virtualization-containers/podman/test/system/075-exec.bats`
- Purpose: verifies `podman exec` correctness for command execution, stdin/stdout integrity, tty/env behavior, identities, groups, and FD passing.
- Important symbols/config: leak checks (`find_exec_pid_files`), `-i/-t`, keep-id, umask propagation, `--preserve-fd`, `--user/--group-add`, `.ExecIDs` cleanup assertions.
- Dependencies: `helpers`; runtime gates (`crun` vs `runc`), remote skips.
- Integration role: guards exec session lifecycle and IO-path correctness (including large-data regression cases).
- Risks: runtime-specific behavior and platform differences in exit codes/messages.
- Study notes: the nested tty TERM matrix is key for precedence rules (`run -t`, `exec -t`, explicit `TERM` env).

### `sources/virtualization-containers/podman/test/system/080-pause.bats`
- Purpose: validates pause/unpause state transitions and side effects, including healthcheck-systemd timer/service handling.
- Important symbols/config: rootless+cgroupsv2 gating; `unpause --all`; healthcheck interval test with systemd unit lifecycle checks.
- Dependencies: `helpers`, `helpers.systemd`, `systemctl`.
- Integration role: ensures cgroup freezer behavior and healthcheck orchestration don’t leak units or corrupt state.
- Risks: systemd timing/race conditions, host-specific service behavior.
- Study notes: the log-gap delta check is a practical functional proxy that container execution truly paused.

### `sources/virtualization-containers/podman/test/system/085-top.bats`
- Purpose: smoke tests for `podman top` default and custom `-eo` formats.
- Important symbols/config: header/row regex validation for default and `pid,comm` argument variants.
- Dependencies: `helpers`.
- Integration role: catches regressions in process-list formatting and argument parsing.
- Risks: minor formatting variation risk across environments.
- Study notes: straightforward; good baseline test for CLI output schema stability.

### `sources/virtualization-containers/podman/test/system/090-events.bats`
- Purpose: end-to-end validation of `podman events` filtering, backend behavior, formatting, rotation, and event payload fields.
- Important symbols/config: `--events-backend` (`file`/`journald`/`none`), disjunctive filters, label/container filters, `--no-trunc`, `events_logfile_max_size`, inspect-data embedding.
- Dependencies: `helpers`, `helpers.network`; journald availability and local-only constraints for many cases.
- Integration role: core reliability checks for observability/event stream correctness under normal and rotation scenarios.
- Risks: backend exclusivity, ordering assumptions, and timing-sensitive streaming tests.
- Study notes: `_events_disjunctive_filters` and `_events_container_create_inspect_data` are reusable logic anchors worth tracing first.

### `sources/virtualization-containers/podman/test/system/110-history.bats`
- Purpose: verifies `podman history` output modes, formatting, JSON schema, and created-time compatibility with `image list`.
- Important symbols/config: `--format`, `--human=false`, `-qH`, `--no-trunc`, JSON field regex checks (`id`, `created`, `size`), `TZ=UTC`.
- Dependencies: `helpers`, `jq`.
- Integration role: keeps CLI/API presentation stable for tooling that parses history output.
- Risks: timestamp format variations and tag multiplicity under parallel test runs.
- Study notes: CreatedAt comparison logic intentionally normalizes format differences between commands.

### `sources/virtualization-containers/podman/test/system/120-load.bats`
- Purpose: tests image load paths (`-i`, stdin, URL) and interactions with save/scp/manifest format handling.
- Important symbols/config: custom teardown fully resets image store; helper funcs (`get_iid_and_name`, `verify_iid_and_name`); multi-image archives; corrupt payload checks.
- Dependencies: `helpers`, `helpers.network`, `skopeo`/`scp` paths for `image scp` cases.
- Integration role: validates restore/import pipeline semantics and robustness to archive-source variants.
- Risks: heavy destructive cleanup, remote/local divergence, and possible typo-risk in digest variable usage in SCP test block.
- Study notes: separate “by ID” vs “by name” expectations are critical (`<none>:<none>` tagging semantics).

### `sources/virtualization-containers/podman/test/system/125-import.bats`
- Purpose: validates `podman import` from exported container tarballs, including stdin and tagging behavior.
- Important symbols/config: `export -> import` roundtrip; `--change` CMD injection; tar mutation (`tar --delete`, `tar -rf`) before re-import.
- Dependencies: `helpers`, host `tar`.
- Integration role: protects compatibility of tar-based image migration and post-import runtime behavior.
- Risks: tar mutation commands are low-level and sensitive to tar implementation details.
- Study notes: second test is a practical integration regression harness for tar format handling.

### `sources/virtualization-containers/podman/test/system/130-kill.bats`
- Purpose: comprehensive signal-path tests for `podman kill` and related wait/stop interactions.
- Important symbols/config: FIFO-based capture, broad signal matrix (numeric and named), invalid signal parsing, `kill -a` output semantics, `StoppedByUser`.
- Dependencies: `helpers`; shell signal handling behavior.
- Integration role: verifies kill signal delivery, parser validation, and race handling with concurrent stop.
- Risks: timing/race in async container shutdown; runtime-dependent messaging.
- Study notes: FIFO FD-open pattern is an anti-deadlock testing technique worth reusing.

### `sources/virtualization-containers/podman/test/system/140-diff.bats`
- Purpose: checks `podman diff --format json` for expected added/changed/deleted paths.
- Important symbols/config: rootless `/sys/fs` exclusion workaround; also validates diff on Buildah-created container.
- Dependencies: `helpers`, `jq`, `buildah`.
- Integration role: ensures filesystem delta reporting consistency across Podman/Buildah artifacts.
- Risks: environment-specific transient changes under `/sys/fs`.
- Study notes: concise but high-value semantic test of diff classification.

### `sources/virtualization-containers/podman/test/system/150-login.bats`
- Purpose: end-to-end auth flow tests for login/logout, push/pull/search, credential storage, secret-based login, retries, and skopeo sharing.
- Important symbols/config: setup enforces local-only and starts test registry; `--authfile`, `--config`, `REGISTRY_AUTH_FILE`, `--creds`, retry flags and containers.conf defaults.
- Dependencies: `helpers`, `helpers.network`, `helpers.registry`, `jq`, optional `skopeo`.
- Integration role: validates registry auth integration and credential interoperability ecosystem.
- Risks: credential/registry state coupling, flakiness in pause/unpause registry retry timing, and potential variable typo paths.
- Study notes: `_push_search_test` and `_test_skopeo_credential_sharing` encapsulate key cross-tool contracts.

### `sources/virtualization-containers/podman/test/system/155-partial-pull.bats`
- Purpose: verifies zstd:chunked partial-image push/pull workflow and content integrity.
- Important symbols/config: `--pull-option enable_partial_images=true`, `--compression-format zstd:chunked`, debug log check for “Retrieved partial blob”, deterministic directory digest helper.
- Dependencies: `helpers`, `helpers.network`, `helpers.registry`, `skopeo`, `tar`, `sha256sum`.
- Integration role: regression safety for partial pull optimization and layer integrity after save/load cycles.
- Risks: storage-driver differences (VFS path), rootless/remote limitations, and registry dependence.
- Study notes: `dir_digest` + mount-based verification is the core integrity mechanism.

### `sources/virtualization-containers/podman/test/system/156-pull-policy.bats`
- Purpose: validates `podman pull --policy` behavior (`invalid`, `never`, `missing`, `always`, `newer`) in controlled registry conditions.
- Important symbols/config: isolated temporary image built from `$IMAGE` and pushed to local registry; explicit authfile/TLS flags.
- Dependencies: `helpers`, `helpers.network`, `helpers.registry`.
- Integration role: ensures policy semantics match documented pull decision matrix.
- Risks: relies on deterministic remote freshness and local cache state.
- Study notes: includes a dedicated remote-mode check for `never` on nonexistent image.

### `sources/virtualization-containers/podman/test/system/160-volumes.bats`
- Purpose: extensive coverage of volume lifecycle and mount semantics (bind/named/tmpfs/anonymous/import-export/prune/labels/userns/image-volume).
- Important symbols/config: setup/teardown aggressively clears containers/volumes; duplicate-destination checks; `:U`, `:z`, `:ro`, `--image-volume`, `NeedsCopyUp/NeedsChown`, format assertions.
- Dependencies: `helpers`, SELinux checks, `podman unshare`, tar extraction for stdout NUL stream.
- Integration role: primary safeguard for volume correctness across ownership, mount options, filtering, and cleanup semantics.
- Risks: high statefulness and host-policy sensitivity (SELinux, rootless mapping, mount behavior).
- Study notes: prune tests distinguish anonymous-only default vs `-a` named-volume pruning; important behavioral contract.

### `sources/virtualization-containers/podman/test/system/161-volume-quotas.bats`
- Purpose: validates XFS project-quota-backed volume size enforcement.
- Important symbols/config: loop device + XFS `pquota`; custom `--volumepath`; per-volume `-o o=size=...`; write-failure assertions (`No space left`).
- Dependencies: `helpers`, rootful local host tools (`losetup`, `mkfs.xfs`, `mount`).
- Integration role: verifies storage quota feature path not covered by generic volume tests.
- Risks: highly environment-dependent; known Fedora SELinux skip.
- Study notes: teardown includes loop-device cleanup safeguards; essential for preventing host pollution.

### `sources/virtualization-containers/podman/test/system/170-run-userns.bats`
- Purpose: tests user namespace/group mapping options across run/pod contexts.
- Important symbols/config: `--group-add keep-groups`, `--uidmap`, `userns=auto|nomap|keep-id`, config override, secrets with auto userns, namespace join via `--userns=ns:<path>`.
- Dependencies: `helpers`, `chroot`, subuid allocation on host, runtime-specific requirement (`crun`) for keep-groups behavior.
- Integration role: protects security/identity mapping semantics and regression around namespace join mappings.
- Risks: rootless/rootful and remote mode divergences; host `/etc/subuid` prerequisites.
- Study notes: explicit non-parallel notes on `userns=auto` due to ID exhaustion are operationally important.

### `sources/virtualization-containers/podman/test/system/180-blkio.bats`
- Purpose: tests `--blkio-weight-device` propagation into cgroup controls.
- Important symbols/config: loop device setup; BFQ scheduler prerequisite; cgroup v1/v2 path-specific assertions.
- Dependencies: `helpers`, rootful host access to `/sys/fs/cgroup` and scheduler controls.
- Integration role: covers low-level IO throttling configuration correctness.
- Risks: kernel/scheduler/runtime support variability (explicit skips for unsupported cases).
- Study notes: distinguishes cgroups v2 `io.bfq.weight` vs v1 `blkio.bfq.weight_device`.

### `sources/virtualization-containers/podman/test/system/190-run-ipcns.bats`
- Purpose: validates IPC namespace modes (`host`, `none`, `private`, `shareable`, `container:<id>`).
- Important symbols/config: namespace link comparison via `/proc/self/ns/ipc`; shareability failure checks; inspect verification of `HostConfig.IpcMode`.
- Dependencies: `helpers`.
- Integration role: guards namespace-isolation and namespace-sharing contract.
- Risks: mode-specific defaults and donor-container state assumptions.
- Study notes: `private` donor rejection path is a key negative case.

### `sources/virtualization-containers/podman/test/system/195-run-namespaces.bats`
- Purpose: generalized namespace consistency test for cgroup/ipc/net/pid/uts host vs private/share semantics.
- Important symbols/config: table-driven namespace-option mapping; container-to-container namespace join checks; rootless+runc PID output normalization workaround.
- Dependencies: `helpers`, `parse_table`.
- Integration role: broad regression safety for namespace option wiring.
- Risks: runtime-specific output formatting and host namespace visibility nuances.
- Study notes: this is a high-leverage meta-test; useful as a baseline before debugging per-namespace suites.

### `sources/virtualization-containers/podman/test/system/200-pod.bats`
- Purpose: major pod feature suite covering create/list/top/inspect/rm, networking, infra customization, resource limits, filtering, and exit policies.
- Important symbols/config: pod options matrix (`--infra-*`, `--share`, DNS/hostnames/ports/labels/MAC, `--exit-policy`, cgroup limits); helper `thingy_with_unique_id`; loop device for IO limit tests.
- Dependencies: `helpers`, `helpers.network`, system tools (`nc`, `ping`, `losetup`, cgroup fs reads).
- Integration role: central integration layer for multi-container pod behavior and pod-level policy inheritance.
- Risks: many non-parallel/race-prone scenarios, host network/cgroup dependencies, and mixed local/remote behavior.
- Study notes: prioritize reading tests around infra container behavior, pod `ps --filter` semantics, and cgroup cleanup/limit persistence after restart.

