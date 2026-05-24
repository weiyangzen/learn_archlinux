# Research: sources/virtualization-containers/podman/test/system/032-sig-proxy.bats

Source group: `group-034874-c20a8988da8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/system/000-TEMPLATE`
- **Purpose:** Authoring template for new BATS system tests; documents house style and anti-patterns.
- **Important symbols/config:** `run_podman`, `safename`, `parse_table`, `basic_setup/basic_teardown`, optional `setup()/teardown()`, `bats test_tags=ci:parallel`.
- **Dependencies:** `helpers` library, BATS, optional `jq` in JSON examples.
- **Integration role:** Standardizes correctness, cleanup, naming, and parallel-safety across all system tests.
- **Risks:** If copied without trimming FIXMEs/examples, new tests can be noisy, brittle, or unsafe in parallel.
- **Study notes:** Treat this as policy + snippets; especially follow naming conventions and “never call `podman` directly”.

## `sources/virtualization-containers/podman/test/system/001-basic.bats`
- **Purpose:** Core smoke tests for CLI health (`version`, `info`, pull, remote mode, logging, `--noout/--out`, release string).
- **Important symbols/config:** Custom `setup()` sets `BATS_TEST_NAME_PREFIX`; heavy use of `is_remote`, `skip_if_remote`, `PODMAN_TIMEOUT`, `RELEASE_TESTING`.
- **Dependencies:** `helpers`, `helpers.network`, `jq`, network/registry reachability.
- **Integration role:** Fast early detector for catastrophic regressions before deeper suites run.
- **Risks:** Pull/network flakiness; output-format coupling; local vs remote divergence.
- **Study notes:** Good entry point to understand expected top-level CLI contracts.

## `sources/virtualization-containers/podman/test/system/005-info.bats`
- **Purpose:** Validates `podman info` text/json shape and environment-dependent defaults/policies.
- **Important symbols/config:** `CI_DESIRED_RUNTIME`, `CI_DESIRED_NETWORK`, `CI_DESIRED_STORAGE`, `CI_DESIRED_COMPOSEFS`, `CONTAINERS_CONF*`, `CONTAINERS_STORAGE_CONF`.
- **Dependencies:** `helpers`, `jq`, host `/etc/os-release`, storage/network backend behavior.
- **Integration role:** Enforces CI/gating invariants (runtime, storage, network) and config-override semantics.
- **Risks:** Distro-specific assumptions (RHEL/CentOS), rootless/remote restrictions, backend variability.
- **Study notes:** Useful map of which `.Host`/`.Store` fields are treated as stable API.

## `sources/virtualization-containers/podman/test/system/010-images.bats`
- **Purpose:** Comprehensive coverage for `images`/`image rm` behavior, formatting, filtering, history, pull-by-digest, and edge regressions.
- **Important symbols/config:** Many tests marked non-parallel; use `safename`, `_prefetch`, table/json format checks, additional-store config.
- **Dependencies:** `helpers`, `jq`, `skopeo`, buildah/build pipeline, local storage config.
- **Integration role:** Guards image listing semantics and lifecycle correctness under complex store/tag scenarios.
- **Risks:** Exact-output assertions are brittle; storage backend and timing differences can flake.
- **Study notes:** Read comments around known regressions (`#7651`, `#7199`) to understand historical failure modes.

## `sources/virtualization-containers/podman/test/system/011-image.bats`
- **Purpose:** Tests `podman image sign` and validates produced signatures.
- **Important symbols/config:** `setup()` creates temporary GPG home/keypair; `check_signature()` verifies expected signature path/file and `gpg --verify`.
- **Dependencies:** `helpers`, local `gpg`, local image store.
- **Integration role:** Security-focused coverage for image-signing flow and signature placement.
- **Risks:** Cryptographic tooling availability and local-only behavior (`skip_if_remote`).
- **Study notes:** Minimal but high-value test; useful reference for hermetic key generation in tests.

## `sources/virtualization-containers/podman/test/system/012-manifest.bats`
- **Purpose:** Exercises manifest list creation/push/inspect, TLS/auth handling, compression variants, and artifact-manifest flags.
- **Important symbols/config:** `setup_file()` local registry login, `authfile`, helpers `validate_instance_compression` and `manifestListAddArtifactOnce`.
- **Dependencies:** `helpers`, `helpers.network`, `helpers.registry`, `jq`, `skopeo`, local registry.
- **Integration role:** Validates multi-arch/distribution-manifest correctness and OCI artifact metadata behavior.
- **Risks:** Registry/network sensitivity, remote incompatibilities, high combinatorial complexity.
- **Study notes:** Artifact flag matrix is the key deep logic; follow assertions around defaults vs explicit media types.

## `sources/virtualization-containers/podman/test/system/015-help.bats`
- **Purpose:** Recursive contract test for `podman --help`/subcommand usage grammar and argument validation.
- **Important symbols/config:** `check_help()` recursion over `_podman_commands`; enforces synopsis style (`[options]`, uppercase args, fixed/required arg behavior).
- **Dependencies:** `helpers`, shell text parsing (`grep`, `sed`, `expr`).
- **Integration role:** CLI UX/spec consistency gate across entire command tree.
- **Risks:** Very sensitive to help-text wording/layout changes; intentional strictness may require frequent updates.
- **Study notes:** High signal for parser/help regressions; includes special cases (`compose`, `help`, rootless exceptions).

## `sources/virtualization-containers/podman/test/system/020-tag.bats`
- **Purpose:** Verifies tagging/untagging normalization rules and untag-all semantics.
- **Important symbols/config:** `_tag_and_check`, short-name expansion (`localhost`, `:latest`), sort regression check (`#23803`).
- **Dependencies:** `helpers`, image presence.
- **Integration role:** Protects reference resolution and tag lifecycle behavior used by many workflows.
- **Risks:** One test is non-parallel because it temporarily removes tags from `$IMAGE`.
- **Study notes:** Compact file; good for understanding canonical name expansion expectations.

## `sources/virtualization-containers/podman/test/system/030-run.bats`
- **Purpose:** Large central suite for `podman run/create` semantics across flags, namespaces, logging, env, mounts, runtime, auth, and regressions.
- **Important symbols/config:** Heavy skip-gates (`remote/rootless/cgroups/runtime`), `safename`, `PODMAN_TIMEOUT`, `CONTAINERS_CONF_OVERRIDE`, many regression IDs.
- **Dependencies:** `helpers`, `helpers.network`, `helpers.registry`, `buildah`, `journalctl`, host kernel/cgroup/runtime capabilities.
- **Integration role:** Primary behavioral contract for container execution path.
- **Risks:** Broad environment coupling and timing-sensitive checks; multiple non-parallel sections and race-oriented tests.
- **Study notes:** Best read by topic clusters (pull/rmi, identity/userns, logging, mounts, restart/hooks, limits/resources).

## `sources/virtualization-containers/podman/test/system/032-sig-proxy.bats`
- **Purpose:** Validates signal proxying behavior for `run`, `start --attach`, and `attach`.
- **Important symbols/config:** Uses `_test_sigproxy` from `helpers.sig-proxy`; background execution via `${PODMAN_CMD[@]}`.
- **Dependencies:** `helpers`, `helpers.sig-proxy`.
- **Integration role:** Covers interactive signal-forwarding reliability.
- **Risks:** Process/timing sensitivity; intentionally bypasses `run_podman` for backgrounding.
- **Study notes:** Small but specialized; pair with helper implementation for full understanding.

## `sources/virtualization-containers/podman/test/system/035-logs.bats`
- **Purpose:** Extensive `podman logs` coverage (`tail`, `since/until`, `follow`, multi-container, restarted containers, journald/k8s-file behavior).
- **Important symbols/config:** Shared helpers `_log_test_*`, dynamic `--events-backend` adjustment, many driver-specific branches.
- **Dependencies:** `helpers`, journald availability, filesystem log paths, date/time utilities.
- **Integration role:** Ensures log retrieval semantics remain correct across drivers/backends and lifecycle states.
- **Risks:** Known non-parallel constraints with event backend mixing (`#23750`), journald lag flakiness, timing races.
- **Study notes:** Timestamp/time-window assertions are subtle; comments explain why sleeps/retries exist.

## `sources/virtualization-containers/podman/test/system/037-runlabel.bats`
- **Purpose:** Tests `container runlabel` command rendering and label-variable substitution.
- **Important symbols/config:** Builds image with `LABEL INSTALL ...`; validates `--display` output and missing-label error path.
- **Dependencies:** `helpers`, local build support.
- **Integration role:** Protects runlabel templating behavior used by image-driven install workflows.
- **Risks:** String-exact assertions can be fragile if formatting/ordering changes.
- **Study notes:** Focus on env expansion (`NAME`, `IMAGE`, `HOME`) and optional `--optN` handling.

## `sources/virtualization-containers/podman/test/system/040-ps.bats`
- **Purpose:** Validates `ps` output, filters, external-container visibility, and format fields (`Label`, `PodName`, JSON label encoding).
- **Important symbols/config:** Multi-state container setup, `--filter id/name/status/exited`, `--external`, buildah interoperability.
- **Dependencies:** `helpers`, `buildah`.
- **Integration role:** Guards container listing/query semantics relied on by scripts and UIs.
- **Risks:** Output-format and sort-order sensitivity; external container behavior depends on local storage state.
- **Study notes:** ID-filter prefix-vs-regex behavior is a key semantic contract captured here.

## `sources/virtualization-containers/podman/test/system/045-start.bats`
- **Purpose:** Covers `start` behavior for `--all`, `--filter`, output identity, restart policy interactions, and regressions.
- **Important symbols/config:** `restart-policy` filters, `+w` warning handling, rootless ulimit re-evaluation, `create --rm` attach case.
- **Dependencies:** `helpers`, local vs remote behavior differences.
- **Integration role:** Validates lifecycle restart/start semantics and CLI output guarantees.
- **Risks:** Timing/warning expectations and policy-filter behavior can vary across environments.
- **Study notes:** Good complement to stop/rm suites for full lifecycle model.

## `sources/virtualization-containers/podman/test/system/050-stop.bats`
- **Purpose:** Tests `stop` core semantics (`--all`, `--ignore`, signal handling, locking/state transitions, warnings, `--noout`).
- **Important symbols/config:** Timing assertions around SIGTERM→SIGKILL path, background stop race checks, CID file handling.
- **Dependencies:** `helpers`, signal/process behavior, runtime state introspection.
- **Integration role:** Ensures shutdown path is robust and user-facing diagnostics are correct.
- **Risks:** Time-based thresholds can flake under load; some tests intentionally non-parallel (`stop -a`).
- **Study notes:** `stopping` state lock-release regression coverage is especially important (#8501).

## `sources/virtualization-containers/podman/test/system/055-rm.bats`
- **Purpose:** Exercises container removal semantics including force, dependencies, external containers, and race scenarios.
- **Important symbols/config:** `--depend`, `--force`, healthcheck-induced stopping state helpers, conmon-killed cleanup.
- **Dependencies:** `helpers`, buildah (external container cases), host OCI runtime directories.
- **Integration role:** Protects cleanup correctness and prevents leaked processes/state.
- **Risks:** Async race tests and healthcheck timing can be flaky; environment/runtime path differences matter.
- **Study notes:** Strong historical regression coverage around `run --rm`/`rm -f` races.

## `sources/virtualization-containers/podman/test/system/060-mount.bats`
- **Purpose:** Validates container/image mount/umount behavior, `--mount` option variants (volume/image/glob/tmpfs/no-dereference), and config-driven mounts.
- **Important symbols/config:** Rootless/remote gating, storage-driver differences (`vfs`), `type=image|glob`, `no-dereference`, `CONTAINERS_CONF_OVERRIDE`.
- **Dependencies:** `helpers`, buildah external containers, filesystem/kernel features (tmpfs noswap), runtime support (`crun` for no-dereference).
- **Integration role:** Covers critical filesystem integration contracts and mount lifecycle cleanup.
- **Risks:** Highly environment-dependent (kernel, runtime, rootful privileges), plus mount leak sensitivity.
- **Study notes:** The symlink/no-dereference matrix is the most complex logic; comments explain expected behaviors well.

