# Research: sources/virtualization-containers/podman/test/e2e/network_connect_disconnect_test.go

Source group: `group-034831-1c55f5540c3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/e2e/logs_test.go`
- **Purpose:** Exhaustive e2e coverage for `podman logs` and `podman pod logs` across `k8s-file`, `journald`, and `json-file`.
- **Important symbols/config:**
  - `isEventBackendJournald()` gates `--follow` behavior for journald driver.
  - `setLangEnv()` temporarily rewires `LANG`/`LC_ALL` for non-ASCII tag tests.
  - Per-driver loop sets `logTimeout` (`1ms` normally, `1s` for journald) to reduce flakes.
- **Dependencies:** Ginkgo/Gomega, Podman test utils (`SkipIf...`, `Podman()`), `journalctl` via `exec.Command`, `stringid`.
- **Integration role:** Validates CLI contract for tail/since/until/timestamps/follow/latest, multi-container output prefixes, stdout+stderr split, partial-line handling, journald metadata fields, and remote/local divergence.
- **Risks:**
  - Timing-sensitive journald assertions still flaky under load.
  - Exact stderr matching is brittle across versions/platforms.
  - Environment mutation (`LANG`, `LC_ALL`) can leak if cleanup is skipped by hard failure.
- **Study notes:** Good regression anchors are issue-linked tests (`#25653`, `#18501`, `#10431`), plus the nanosecond timestamp regex contract.

### `sources/virtualization-containers/podman/test/e2e/manifest_test.go`
- **Purpose:** End-to-end validation of manifest list lifecycle: create/add/annotate/remove/inspect/push/rm/exists, including compression and auth paths.
- **Important symbols/config:**
  - `validateManifestHasAllArchs()` reads pushed manifest JSON (but currently only sets flags; does not assert all are present).
  - `verifyInstanceCompression()` checks per-arch descriptor annotations (zstd vs gzip expectations).
  - Constants pin known digests for multi-arch test image.
- **Dependencies:** `imgspec`/`imgspecv1`, `containers/image` refs/transports, `define.ManifestListData`, `archive.DetectCompression`, `skopeo`, local registry helper, temp `CONTAINERS_CONF`.
- **Integration role:** Protects compatibility across local vs remote clients, registry interactions, manifest schema/annotations, and compression semantics (`--add-compression`, `--force-compression`).
- **Risks:**
  - Network/registry-heavy tests are inherently flaky.
  - `validateManifestHasAllArchs()` appears under-validating.
  - `CONTAINERS_CONF` env set in-test can affect subsequent tests if not isolated.
- **Study notes:** Compression tests document an important `containers/image` behavior: blob reuse can violate requested compression unless `--force-compression`.

### `sources/virtualization-containers/podman/test/e2e/mount_rootless_test.go`
- **Purpose:** Confirms rootless mount behavior requires `podman unshare`, for both container and image mounts.
- **Important symbols/config:** `BeforeEach` enforces `rootless` + non-remote; `slices.Index` swaps `mount` to `unmount` for cleanup.
- **Dependencies:** Ginkgo/Gomega, Podman utils, Go `slices`.
- **Integration role:** Guards user-facing rootless UX/error messaging and the correct privileged workflow.
- **Risks:** If arg layout changes, `slices.Index(args, "mount")` cleanup logic could fail and leak mounts.
- **Study notes:** Cleanup unmount is critical; test explicitly documents leaked mountpoint risk in temp dirs.

### `sources/virtualization-containers/podman/test/e2e/mount_test.go`
- **Purpose:** Rootful mount/unmount behavior for containers and images, including list, format, multi-target, and `--all`.
- **Important symbols/config:** `BeforeEach` skips remote/rootless and preloads `ALPINE`; checks `--format=json` and invalid template error path.
- **Dependencies:** Ginkgo/Gomega, Podman test utils.
- **Integration role:** Regression coverage for CLI aliases (`container mount`, `--notruncate`) and mount listing semantics tied to container state.
- **Risks:**
  - Duplicate test title `"podman list mounted container"` reduces log clarity.
  - One multi-image test is skipped for known lookaside-store issue.
- **Study notes:** Useful for distinguishing container-mount vs image-mount codepaths and repeated mount/unmount refcount behavior.

### `sources/virtualization-containers/podman/test/e2e/negative_test.go`
- **Purpose:** Single negative smoke test for unknown top-level command handling.
- **Important symbols/config:** Remote vs local command name branch (`podman` vs `podman-remote`) in expected message.
- **Dependencies:** Ginkgo/Gomega, Podman test utils.
- **Integration role:** Locks CLI parser/user-error baseline (`Exit 125` + unrecognized command text).
- **Risks:** Very strict message string may drift with parser wording changes.
- **Study notes:** Minimal but high-signal guard for command-dispatch regressions.

### `sources/virtualization-containers/podman/test/e2e/network_connect_disconnect_test.go`
- **Purpose:** Validates `network connect`/`disconnect` success and failure paths on running/stopped containers, by name and ID.
- **Important symbols/config:**
  - Randomized network names via `stringid`.
  - Checks DNS (`/etc/resolv.conf`), interfaces (`eth0`/`eth1`), aliases, static IP/MAC, and network count via inspect templates.
- **Dependencies:** Ginkgo/Gomega (+ `types.GomegaMatcher`), Podman utils, `ip`/`cat` inside containers.
- **Integration role:** Ensures runtime network reconfiguration updates container networking state correctly and keeps `stats`/cleanup healthy.
- **Risks:**
  - Interface-order nondeterminism handled partially with conditional matcher.
  - Fixed subnet examples could collide in constrained CI environments.
- **Study notes:** Good reference for behavior differences between initial `--network` attach vs post-create `network connect`.

### `sources/virtualization-containers/podman/test/e2e/network_create_test.go`
- **Purpose:** Broad coverage of `network create` flags and validation logic (subnets, ranges, gateways, routes, ipv6, dual-stack, options, ignore, interface name).
- **Important symbols/config:**
  - `removeNetworkDevice()` runs `ip link delete` to clean bridge devices.
  - Uses `types.NoDefaultRoute` option key assertion.
  - Verifies inspect output fields (`Subnets`, `Routes`, `Options`, `IPv6Enabled`, etc.).
- **Dependencies:** `net`, `strings`, libnetwork `types`, Podman utils, random IDs.
- **Integration role:** Contract tests for netavark/cni-facing config parsing and resulting runtime network topology.
- **Risks:**
  - Host network state dependence can cause environmental flakes.
  - Cleanup relies on successful interface naming/lookup.
  - Exact error text assertions are version-sensitive.
- **Study notes:** Includes strong invalid-input matrix (CIDR, gateway, duplicate subnet, reserved names) useful for CLI validation boundaries.

### `sources/virtualization-containers/podman/test/e2e/network_test.go`
- **Purpose:** General network command suite: `ls`, filters, `inspect`, `rm`, `exists`, `prune`, aliases, and non-bridge drivers (macvlan/ipvlan).
- **Important symbols/config:**
  - Uses helper-generated network configs and custom network dir (`useCustomNetworkDir`).
  - Retry/backoff loops for eventual availability and DNS reachability.
  - `Serial` prune test avoids cross-test interference.
- **Dependencies:** Ginkgo/Gomega/gexec, Podman utils, `net`, `time`, random IDs.
- **Integration role:** End-to-end behavioral checks across discovery, filtering, lifecycle cleanup, and driver-specific inspect semantics.
- **Risks:**
  - DNS/service startup timing (nginx/curl alias tests) can be flaky.
  - Some assertions account for remote/local message differences; others remain strict.
- **Study notes:** Useful for studying filter grammar (`driver`, `name`, `label`, `dangling`, `id`) and prune safety semantics with active networks.

### `sources/virtualization-containers/podman/test/e2e/pause_test.go`
- **Purpose:** Verifies pause/unpause lifecycle behavior, invalid transitions, and flag combinations (`--all`, `--latest`, `--cidfile`, `--filter`).
- **Important symbols/config:**
  - `BeforeEach` checks freezer availability via `/proc/self/cgroup` + `cgroup.freeze`.
  - State constants `pausedState`, `createdState`.
  - Covers both `pause`/`unpause` and `container pause` subcommands.
- **Dependencies:** `os`, `filepath`, `strings`, Ginkgo/Gomega, Podman utils.
- **Integration role:** Guards container state-machine correctness and user-facing error contracts around paused/running/created transitions.
- **Risks:**
  - Kernel/cgroup layout assumptions may differ across environments.
  - Exact message matching is brittle.
  - Multi-container tests rely on cleanup sequencing to avoid residue.
- **Study notes:** Good source for option-conflict validation and filtering behavior by label/id/status.

### `sources/virtualization-containers/podman/test/e2e/play_build_test.go`
- **Purpose:** Tests `podman kube play` image-build integration (Dockerfile/Containerfile discovery, build skipping/forcing, env expansion behavior).
- **Important symbols/config:**
  - Build tag excludes remote (`!remote_testing`).
  - Inline YAML + per-app build contexts under `<pod-image-name>/`.
  - Cases: local image reuse, `--build=false`, `--build` override.
  - Env expansion test distinguishes `$(FOO)` interpolation vs escaped `$$(FOO)`.
- **Dependencies:** `os`, `filepath`, Ginkgo/Gomega/gexec, Podman utils (`writeYaml`, `RandomString`, `InspectContainerToJSON`).
- **Integration role:** Validates kube-play’s coupling with image build subsystem and command/env transformation into container args.
- **Risks:**
  - Depends on stderr progress strings that may change.
  - Changes cwd/env during tests; cleanup must always run.
- **Study notes:** The env-expansion case is especially informative for parsing semantics and precedence between pod spec env and host env.

