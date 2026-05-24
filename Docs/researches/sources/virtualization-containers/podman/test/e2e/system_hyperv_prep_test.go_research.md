# Research: sources/virtualization-containers/podman/test/e2e/system_hyperv_prep_test.go

Source group: `group-034836-375de1c62868`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/e2e/run_volume_test.go`
- **Purpose:** Exhaustive e2e coverage of `podman run` volume/mount behavior (`-v`, `--mount`, tmpfs, copy-up, overlay, ownership/chown, `nocreate`, conflict detection, anonymous vs named volume lifecycle).
- **Important symbols/config:** `dest="/unique/path"`; helpers `getMountInfo()` (parses `/proc/self/mountinfo`) and `mountVolumeAndCheckDirectory()`; heavy use of options (`ro/rw`, `shared`, `tmpcopyup`, `U/chown`, `O`, `upperdir/workdir`, `nocopy`, `nocreate`).
- **Dependencies/integration:** Relies on integration harness (`podmanTest`, images/constants, skip helpers), runtime-specific behavior (`crun/runc` spec compatibility), and host state (`/etc/subuid`, rootless mount flags, overlay availability, running inside container).
- **Risks/study notes:** Very broad and environment-sensitive; many tests assert exact error strings and mountinfo fields, so CLI wording/runtime changes can cause churn. Good reference file for Podman’s mount semantics and regression history (copy-up, CVE fix, duplicate mount destinations, OCI spec mount options).

### `sources/virtualization-containers/podman/test/e2e/run_working_dir_test.go`
- **Purpose:** Validates working directory resolution for `podman run` (default `/`, explicit `--workdir`, image `WORKDIR`, symlinked workdir cases).
- **Important symbols/config:** Runtime-conditional matcher for symlink behavior (`crun` vs `runc`); overlay bind mount scenario with `:O` and `--workdir` under mounted path.
- **Dependencies/integration:** Uses image builds in-test and inspects runtime-specific failure behavior.
- **Risks/study notes:** Assertions depend on runtime error text/exit code differences; symlink target existence is runtime-enforced, not purely CLI-level.

### `sources/virtualization-containers/podman/test/e2e/runlabel_test.go`
- **Purpose:** Tests `podman container runlabel` execution/display/error handling.
- **Important symbols/config:** Inline Dockerfiles with label `RUN`; `--display` output normalization; name substitution in `podman run --name NAME IMAGE`.
- **Dependencies/integration:** Local image build/remove lifecycle; skips remote because runlabel unsupported there.
- **Risks/study notes:** Tight coupling to command string rendering (`podmanTest.PodmanBinary` path and image name normalization).

### `sources/virtualization-containers/podman/test/e2e/save_test.go`
- **Purpose:** Covers `podman save` formats, compression constraints, signature-policy flag, digest refs, and multi-image archive round-trip (`save` + `load`).
- **Important symbols/config:** `multiImageSave()` helper; format matrix (`oci-archive`, `oci-dir`, `docker-dir`, `docker-archive`), `--compress` validity rules.
- **Dependencies/integration:** Uses registry container, signing/GPG setup, local policy files, and image-store mutation (`rmi -af`).
- **Risks/study notes:** High external dependency surface (gpg, policy files, local registry, architecture guards). Signature-removal test checks an expected parse error path (`invalid reference format`) and can be brittle.

### `sources/virtualization-containers/podman/test/e2e/search_mock_registry.go`
- **Purpose:** In-process mock registry/search server used by search e2e tests (v1 search + v2 catalog/tags endpoints).
- **Important symbols/config:** `searchResults`, `mockRepoTags`, special pagination fixture `podmanStablePaginatedTags`; handlers `handleV1Search`, `handleV2`, `handleTagsList`; helper `CreateMockRegistryServer()`.
- **Dependencies/integration:** Serves predictable API responses for `search_test.go`; integrates with Ginkgo via `Eventually` readiness and `GinkgoRecover`.
- **Risks/study notes:** Regex-based wildcard matching and `map[string]any` type assertions can hide mistakes; map iteration order in `searchForResults` is non-deterministic if multiple keys match.

### `sources/virtualization-containers/podman/test/e2e/search_test.go`
- **Purpose:** Validates `podman search` across formatting, filters, list-tags, wildcard matching, TLS behavior, limits, insecure registry config, and remote/local differences.
- **Important symbols/config:** Registry config templates (`insecure=true/false`), mock registry server lifecycle, containerized registry helper and push helper.
- **Dependencies/integration:** Exercises both mock HTTP server and real registry container; uses `entities.ImageSearchReport` JSON decode to verify no truncation regression.
- **Risks/study notes:** Sensitive to output headers/columns, registry config reloading (remote service restart), and exact network/TLS error text.

### `sources/virtualization-containers/podman/test/e2e/secret_test.go`
- **Purpose:** Full CLI coverage for `podman secret` create/list/inspect/rm/exists, labels, env/stdin sources, driver opts, replace/ignore semantics, and events.
- **Important symbols/config:** `AfterEach` cleanup via `CleanupSecrets`; secret name validation tests; `--showsecret` gating secret material visibility.
- **Dependencies/integration:** Uses events stream, filesystem temp files, optional remote service restart for env propagation.
- **Risks/study notes:** Many exact error-string assertions; mixes UX contract and backend behavior. Good primary reference for secret-driver option behavior and flag conflict rules.

### `sources/virtualization-containers/podman/test/e2e/start_test.go`
- **Purpose:** Tests `start` command behavior for ids/names/multiple targets, attach/signal handling, `--rm` cleanup semantics, filters, pidfile, and HOME env handling.
- **Important symbols/config:** Negative tests for `--sig-proxy` without `--attach`; filter cases (`id`, `label`, status behavior); restart checks for HOME stability.
- **Dependencies/integration:** Leverages container create/start/restart/inspect paths and helper counters (`NumberOfContainers`).
- **Risks/study notes:** Error text and `HOME` env expectations are policy-sensitive; attach/exit-code propagation is runtime-path dependent.

### `sources/virtualization-containers/podman/test/e2e/stats_test.go`
- **Purpose:** Coverage for `podman stats` selectors, formatting (template/json), intervals, containers in varied network modes, memory-limit reporting, and `--all` semantics.
- **Important symbols/config:** Regression check for custom memory limits and `container update --memory`; format failure on invalid template field.
- **Dependencies/integration:** Uses running/created containers and parses numeric `MemLimit`.
- **Risks/study notes:** File itself notes quality gap: many tests check exit codes more than metric correctness. Future strengthening likely needed on value-level assertions.

### `sources/virtualization-containers/podman/test/e2e/stop_test.go`
- **Purpose:** Validates stop by id/name/short-id/all/latest/cidfile/filter plus timeout behavior, ignore behavior, and `StoppedByUser` state bit (`--service`).
- **Important symbols/config:** Distinguishes `-t/--time/--timeout`; checks single cleanup event occurrence on repeated stop.
- **Dependencies/integration:** Uses event stream and inspect state fields.
- **Risks/study notes:** Timing-sensitive timeout assertions and warning text can be flaky across environments/load.

### `sources/virtualization-containers/podman/test/e2e/system_connection_test.go`
- **Purpose:** Large suite for `podman system connection` and farms: add/list/rename/default/remove/remove-all, URI types (ssh/unix/tcp/tls), reverse-proxy path support, known_hosts heuristics.
- **Important symbols/config:** `setupConnectionsConf()` isolates config (`CONTAINERS_CONF`, `PODMAN_CONNECTIONS_CONF`); shared format command arrays; ordered SSH tests to avoid concurrent known_hosts mutation.
- **Dependencies/integration:** Integrates with remote client binary, API service, sshd/systemd presence, reverse proxy server, and farm subcommands.
- **Risks/study notes:** Highest environment dependency in this set (system services, ssh keys, user state). Exact tabular output comparisons are brittle but enforce CLI contract strongly.

### `sources/virtualization-containers/podman/test/e2e/system_df_test.go`
- **Purpose:** Tests `podman system df` summary, formatting (`json`, template), and a regression on volume reclaim percentage not exceeding 100%.
- **Important symbols/config:** Parses table rows via `strings.Fields`; checks `--format` vs `--verbose` incompatibility.
- **Dependencies/integration:** Creates containers/volumes/images to shape accounting state.
- **Risks/study notes:** Positional field parsing can break if output columns change.

### `sources/virtualization-containers/podman/test/e2e/system_dial_stdio_test.go`
- **Purpose:** Minimal smoke test for `podman system dial-stdio --help`.
- **Important symbols/config:** Only asserts help text contains example.
- **Dependencies/integration:** None beyond CLI availability.
- **Risks/study notes:** Explicit TODO indicates missing real protocol/connection test coverage.

### `sources/virtualization-containers/podman/test/e2e/system_hyperv_prep_test.go`
- **Purpose:** Windows-only tests for `podman system hyperv-prep` flag conflicts, registry entry creation/status/reset, and Hyper-V Administrators membership changes.
- **Important symbols/config:** Uses `vsock.CheckIfHVSockRegistryEntriesExist` and helper `isCurrentUserHyperVAdmin()`.
- **Dependencies/integration:** Requires elevated/admin shell, Windows local group queries via PowerShell.
- **Risks/study notes:** Highly privileged and stateful; test preconditions intentionally strict to avoid destructive overlap with existing host config.

### `sources/virtualization-containers/podman/test/e2e/system_reset_test.go`
- **Purpose:** Serial tests for destructive `podman system reset` behavior and complete cleanup of running containers/resources.
- **Important symbols/config:** `Serial` Ginkgo mode; custom network dir; reset timing regression check (`#21874`) ensuring forceful stop path.
- **Dependencies/integration:** Mutates global podman state (images, volumes, networks, containers, machines).
- **Risks/study notes:** Must remain isolated; flakiness risk if parallelized or if additional store behavior changes.

### `sources/virtualization-containers/podman/test/e2e/systemd_activate_test.go`
- **Purpose:** Tests `podman system service` under `systemd-socket-activate`: service stop should not kill running containers; invalid systemd fd should fail cleanly.
- **Important symbols/config:** Locates `systemd-socket-activate`; builds explicit remote/local command wrappers; checks remote socket info formatting regression.
- **Dependencies/integration:** Needs both podman and podman-remote binaries, socket activation tool, TCP/UDP sockets.
- **Risks/study notes:** Timing and process-lifecycle sensitive; relies on real host process control/signals.

### `sources/virtualization-containers/podman/test/e2e/systemd_test.go`
- **Purpose:** Verifies systemd-mode detection/behavior in containers (`/sbin/init`, `CMD ...systemd`, `--systemd always`) and related runtime properties.
- **Important symbols/config:** Checks `Config.SystemdMode`, container readiness message, cgroup path exclusion of `init.scope`, case-insensitive `--systemd`.
- **Dependencies/integration:** Uses `SYSTEMD_IMAGE` and in-test builds.
- **Risks/study notes:** Startup/readiness and log-based assertions can be sensitive to image/runtime changes.

### `sources/virtualization-containers/podman/test/e2e/tag_test.go`
- **Purpose:** Basic tag behavior for short names/tags/default `latest` normalization.
- **Important symbols/config:** Asserts `RepoTags` include normalized `localhost/...` aliases.
- **Dependencies/integration:** Image inspect output contract.
- **Risks/study notes:** Narrow coverage; mainly protects name normalization regressions.

### `sources/virtualization-containers/podman/test/e2e/tls_test.go`
- **Purpose:** Matrix tests for global `--tls-details` behavior across TLS versions and PQC curves for login/logout/pull/push/run.
- **Important symbols/config:** `tlsConfigServer`, `expectedBehavior`, `teapotRegex`, helpers `podmanFailTLSDetails*`; remote path sets `podmanTest.RemoteTLSDetails` + restart service.
- **Dependencies/integration:** Local HTTPS test servers with custom `tls.Config`; cert trust handling (`--cert-dir` vs remote limitations).
- **Risks/study notes:** Network/TLS error-text matching can vary by Go/runtime; remote-vs-local differences are explicitly encoded and easy to regress.

### `sources/virtualization-containers/podman/test/e2e/toolbox_test.go`
- **Purpose:** Toolbox-focused integration tests for Podman behaviors Toolbox depends on (dns/hosts self-management, ulimits, keep-id, shared namespaces, privileged mounts, HOME handling).
- **Important symbols/config:** Rootless-heavy tests; distribution-specific skip (`debian`); uses host introspection (`df`, `rlimit`, current user/group).
- **Dependencies/integration:** Tight coupling to host namespace/filesystem/user setup and Toolbox usage model.
- **Risks/study notes:** Environment-sensitive and policy-sensitive; valuable as cross-project contract tests between Podman and Toolbox expectations.

### `sources/virtualization-containers/podman/test/e2e/top_test.go`
- **Purpose:** Tests `podman top`/`container top` on valid/invalid states, field formats, ps-option passthrough, uid/huid mapping, privileged caps output.
- **Important symbols/config:** Distinguishes remote/local bogus-container error prefix; checks fallback behavior when in-container `ps` missing with `CAP_SYS_PTRACE`.
- **Dependencies/integration:** Uses multiple base images (`ALPINE`, `FEDORA_MINIMAL`) to exercise differing `ps` implementations.
- **Risks/study notes:** Strongly tied to `ps` behavior and exact stderr text; option parsing differences across images/runtimes can affect stability.

### `sources/virtualization-containers/podman/test/e2e/tree_test.go`
- **Purpose:** Smoke tests for `podman image tree` and `--whatrequires`.
- **Important symbols/config:** Builds simple derived image from `cirros` before tree checks.
- **Dependencies/integration:** Local-only (`SkipIfRemote`).
- **Risks/study notes:** Minimal assertions (exit success), so it validates command health more than tree correctness.

### `sources/virtualization-containers/podman/test/e2e/trust_test.go`
- **Purpose:** Ordered tests for `podman image trust show/set` including table, JSON, and raw policy output.
- **Important symbols/config:** Uses test registry path + policy file fixtures; JSON output is regrouped by repo key to avoid order dependence.
- **Dependencies/integration:** Local-only (remote unsupported), reads/writes policy JSON.
- **Risks/study notes:** Order-sensitive upstream behavior is handled, but exact schema/field names remain a compatibility contract.

### `sources/virtualization-containers/podman/test/e2e/unshare_test.go`
- **Purpose:** Validates rootless `podman unshare` namespace behavior and exit-code mapping for various command failures.
- **Important symbols/config:** Preconditions on `/proc/self/uid_map`; explicit remote error test for unsupported command.
- **Dependencies/integration:** User-namespace support on host kernel; rootless mode.
- **Risks/study notes:** Good canonical mapping of exec failure codes (`125/126/127`) under `unshare`.

### `sources/virtualization-containers/podman/test/e2e/untag_test.go`
- **Purpose:** Tests untagging all tags and tag normalization symmetry between `tag` and `untag`.
- **Important symbols/config:** Matrix of user tag forms to normalized references.
- **Dependencies/integration:** Uses `image exists` as verification oracle.
- **Risks/study notes:** Focused and deterministic; protects ref-normalization logic and multi-tag removal behavior.

