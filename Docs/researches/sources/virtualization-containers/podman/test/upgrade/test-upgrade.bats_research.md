# Research: sources/virtualization-containers/podman/test/upgrade/test-upgrade.bats

Source group: `group-035100-4c169911c940`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/podman/test/upgrade/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/upgrade/README.md)
- **Purpose:** Defines the upgrade-test strategy (`podman-in-podman`) and why it exists (cross-version compatibility regressions such as JSON decode breakage with older-created containers).
- **Important symbols/configuration:** Documents `PODMAN_UPGRADE_FROM`, `PODMAN_UPGRADE_TEST_DEBUG`, and expected tag format (`vX.Y.Z` semver only); states practical lower bound for testable upgrade sources (`v5.3.1` as of the note).
- **Dependencies:** Relies on `quay.io/podman/stable` historical tags, BATS test entrypoint, host podman binary, and container runtime/network behavior that supports nested podman.
- **Integration role:** Serves as operator guidance for running and extending `test/upgrade` and for eventually wiring version loops into CI.
- **Risks:** Version matrix is hand-maintained; old images/runtime mismatches (e.g., cgroups v2/crun gaps) can block coverage; non-semver tags break selection logic.
- **Study notes:** Rootless mode and config-variation testing are explicitly unresolved; several tests are acknowledged incomplete/failing in historical notes.

### [sources/virtualization-containers/podman/test/upgrade/helpers.bash](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/upgrade/helpers.bash)
- **Purpose:** Provides tiny gating helpers for version-conditional test skipping.
- **Important symbols/configuration:** `skip_if_version_older`, `version_is_older_than`; uses `PODMAN_UPGRADE_FROM##v` normalization and `sort --version-sort --check`.
- **Dependencies:** Imports shared BATS helper libraries (`../system/helpers`, `../system/helpers.network`), and uses `skip` from BATS context.
- **Integration role:** Lets individual tests declare minimum supported source-version behavior without duplicating comparison logic.
- **Risks:** Name/behavior subtlety: comparison treats equality as “not newer” in sort-check terms, so callers must interpret threshold semantics carefully.
- **Study notes:** `setup()`/`teardown()` are placeholders; real lifecycle work is centralized in `test-upgrade.bats`.

### [sources/virtualization-containers/podman/test/upgrade/test-upgrade.bats](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/test/upgrade/test-upgrade.bats)
- **Purpose:** End-to-end upgrade compatibility harness: create state with old podman, then validate current podman can manage that state.
- **Important symbols/configuration:** `PODMAN_UPGRADE_WORKDIR`, `PODMAN_UPGRADE_FROM`, `_PODMAN_TEST_OPTS`, `CONTAINERS_CONF_OVERRIDE`, `PODMAN_UPGRADE_TEST_DEBUG`, generated random labels/ports/network names, and status file (`failed`/`OK`) to gate suite continuation.
- **Dependencies:** BATS >= 1.8; shared helper functions (`run_podman`, `wait_for_ready`, `assert`, `is`, `parse_table`, `random_string`, `skip_if_rootless`); host tools (`curl`, `mount`, `awk`, `grep`, `sed`); old image `quay.io/podman/stable:$PODMAN_UPGRADE_FROM`.
- **Integration role:** Acts as upgrade regression coverage for storage DB, container lifecycle, networking, logs/exec, pod operations, and cleanup behavior under shared storage roots across old/new podman.
- **Risks:** Highly environment-sensitive (`--privileged`, host namespaces, mount propagation, cgroup/UTS quirks); network pull flakiness (explicit retries); known skipped/TBI and FIXME paths reduce coverage; cleanup includes forced unmount loops that may hide lingering mount bugs.
- **Study notes:** Critical design choice is to keep shared storage “first-written” by old podman (avoids contamination by current podman). The `podman_parent` long-lived container preserves nested workloads until explicit `/stop` signaling and final teardown.

