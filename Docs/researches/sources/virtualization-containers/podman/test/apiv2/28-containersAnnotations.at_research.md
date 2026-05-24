# Research: sources/virtualization-containers/podman/test/apiv2/28-containersAnnotations.at

Source group: `group-034793-71d74548e2a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/apiv2/00-TEMPLATE`
- **Purpose:** Stub/template for new `.at` APIv2 tests.
- **Important symbols/config:** Only shebang/modeline; placeholder FIXME for description.
- **Dependencies/integration:** Intended to be sourced by `test-apiv2` like other `.at` files.
- **Risks/study notes:** No executable tests; useful only as authoring scaffold.

## `sources/virtualization-containers/podman/test/apiv2/01-basic.at`
- **Purpose:** Earliest health/smoke tests for API liveness, version, method checks, and `/info` responsiveness.
- **Important symbols/config:** `t` helper calls for `_ping`, `version`, `info`; `runtime` switches (`runc` vs `crun`) based on `have_cgroupsv2`; timed loop over `/info`.
- **Dependencies/integration:** Relies on harness functions (`t`, `like`, `_show_ok`, `have_cgroupsv2`) and server default routing (`/v1.44` + `/v6.0.0/libpod`).
- **Risks/study notes:** `delta_t=$((t1 - t2))` appears inconsistent (likely intended `t0`), making timing assertion suspect; several TODO/FIXME indicate known incompleteness.

## `sources/virtualization-containers/podman/test/apiv2/10-images.at`
- **Purpose:** Broad image endpoint coverage (list/inspect/history/pull/push-like flows/prune/build/load/export/compat differences/versioned fields).
- **Important symbols/config:** `iid`, `IMAGE`, `PODMAN_TEST_IMAGE_*`; checks API-version-dependent fields (`VirtualSize`, `ContainerConfig`), compat vs libpod semantics, filter parsing, force-delete behavior, `pullProgress`.
- **Dependencies/integration:** Heavy dependency on external CLIs (`podman`, `jq`, `tar`, `skopeo`), local temp tar creation, and registry/cache env (`CI_USE_REGISTRY_CACHE`).
- **Risks/study notes:** Very large, multi-concern test file; high flake surface (network pulls, event timing, cache state). Contains explicit race workaround (`sleep 1`) and known behavior deltas vs Docker.

## `sources/virtualization-containers/podman/test/apiv2/12-imagesMore.at`
- **Purpose:** Additional image flows: tagging, pushing to local registry, manifest-list metadata visibility, SCP API behavior.
- **Important symbols/config:** `start_registry`; parsing line-delimited JSON push output; checks for `aux` trailer fields (`Tag`, `Digest`, `Size`); manifest list fields (`IsManifestList`, `Arch`, `Os`).
- **Dependencies/integration:** Uses local registry lifecycle helpers and podman system connection management.
- **Risks/study notes:** Push output parsing is ad hoc (line indexing); cert/TLS behavior intentionally exercised; SCP test expects platform-specific failure code (`exit status 125`).

## `sources/virtualization-containers/podman/test/apiv2/14-commit.at`
- **Purpose:** Focused commit endpoint test for libpod and compat APIs with config overrides.
- **Important symbols/config:** Temp `config` JSON (`Entrypoint`, `Cmd`, `Labels`); endpoint differences (`libpod/commit` 200 vs `commit` 201).
- **Dependencies/integration:** Uses `podman create` precondition and image inspect checks.
- **Risks/study notes:** Compact but useful as minimal commit behavior contract and cleanup example.

## `sources/virtualization-containers/podman/test/apiv2/15-manifest.at`
- **Purpose:** Manifest list lifecycle and artifact workflows across API versions.
- **Important symbols/config:** Versioned paths (`v3.4.0`, `v4.0.0`, `v6.0.0`), `operation=update|annotate`, mutually exclusive `annotation` vs `annotations`, artifact option matrix functions.
- **Dependencies/integration:** Requires local registry (`start_registry`), `skopeo inspect --raw`, `jq`, temporary blobs/files.
- **Risks/study notes:** Complex nested test matrix can be brittle; good reference for backward compatibility and OCI artifact semantics.

## `sources/virtualization-containers/podman/test/apiv2/19-stats.at`
- **Purpose:** Container stats endpoint checks for CPU and network count behavior.
- **Important symbols/config:** Root-gated CPU online test; network cardinality assertions for single/multi-network containers.
- **Dependencies/integration:** Depends on runtime ability to create custom networks and running containers.
- **Risks/study notes:** Small and clear; rootless/root behavior divergence is explicitly handled.

## `sources/virtualization-containers/podman/test/apiv2/20-containers.at`
- **Purpose:** Primary, exhaustive container API suite (list/create/start/stop/top/logs/stats/commit/filters/prune/networking/healthchecks/config toggles).
- **Important symbols/config:** Extensive use of query/body permutations, API-version behavioral gates (headers, health fields), service restarts with alternate `containers.conf`.
- **Dependencies/integration:** Strong coupling to harness (`stop_service/start_service`), temp files/JSON payloads, network/volume/image side effects.
- **Risks/study notes:** High maintenance burden and flake potential; contains many regressions tied to GitHub issues, making it a key compatibility ledger.

## `sources/virtualization-containers/podman/test/apiv2/22-stop.at`
- **Purpose:** Stop endpoint semantics by name/ID across libpod and compat APIs.
- **Important symbols/config:** `t=-1` wait behavior in compat path.
- **Dependencies/integration:** Uses running `top` containers and explicit waits.
- **Risks/study notes:** Straightforward; verifies both identifier forms and cleanup expectations.

## `sources/virtualization-containers/podman/test/apiv2/23-containersArchive.at`
- **Purpose:** Archive API (`HEAD/GET/PUT /containers/{id}/archive`) round-trip validation.
- **Important symbols/config:** Tar with custom uid/gid; validates `X-Docker-Container-Path-Stat` header; exec-based in-container verification.
- **Dependencies/integration:** Uses `tar`, `base64`, `awk`, exec endpoints.
- **Risks/study notes:** Notes known uid/gid return mismatch on GET tar (`0/0`), documenting current behavior gap.

## `sources/virtualization-containers/podman/test/apiv2/25-containersMore.at`
- **Purpose:** Supplemental container endpoints (exists, pause/unpause, mount/unmount/export, prune, privileged annotation behavior).
- **Important symbols/config:** Root/cgroupsv2 conditional pause behavior; API v4.0 compatibility shape checks.
- **Dependencies/integration:** Uses container runtime features and tar inspection for export.
- **Risks/study notes:** Includes rootless cgroupsv1 error-path assertions; validates config non-leakage across creates.

## `sources/virtualization-containers/podman/test/apiv2/26-containersWait.at`
- **Purpose:** Wait endpoint conditions and post-removal exit-code retrieval behavior.
- **Important symbols/config:** Conditions `next-exit`, `not-running`, `removed`; timeout-header-first check via `APIV2_TEST_EXPECT_TIMEOUT`.
- **Dependencies/integration:** Uses background shell jobs to trigger start/remove transitions.
- **Risks/study notes:** Race-sensitive by design; explicitly checks remote-client expectation that ID-based wait may still return exit code after removal.

## `sources/virtualization-containers/podman/test/apiv2/27-containersEvents.at`
- **Purpose:** Event stream/collection validation for libpod vs compat schema differences.
- **Important symbols/config:** `since=$START`, status/action mapping (`died` vs `die`), v1.52 omission of `.status`.
- **Dependencies/integration:** Depends on deterministic event emission from one failing `podman run`.
- **Risks/study notes:** Event timing can flake; good reference for versioned schema migration.

## `sources/virtualization-containers/podman/test/apiv2/28-containersAnnotations.at`
- **Purpose:** Minimal compat create test verifying annotations round-trip.
- **Important symbols/config:** `HostConfig.annotations` input; `.HostConfig.Annotations.*` assertions.
- **Dependencies/integration:** Requires image pull and create/json endpoints.
- **Risks/study notes:** No cleanup in file itself; assumes broader suite cleanup behavior.

## `sources/virtualization-containers/podman/test/apiv2/30-volumes.at`
- **Purpose:** Volume CRUD/list/filter/prune tests for libpod and compat APIs.
- **Important symbols/config:** Label and `until` filters, prune invalid filters, mountpoint path from `libpod/info`.
- **Dependencies/integration:** Uses volume store path introspection and both endpoint namespaces.
- **Risks/study notes:** Contains TODO about `Options` null vs `{}` mismatch; strong filter-parsing coverage.

## `sources/virtualization-containers/podman/test/apiv2/35-networks.at`
- **Purpose:** Network create/list/inspect/prune/connect flows across compat/libpod, including container-attached inspections.
- **Important symbols/config:** Subnet/gateway validation, label/id/name filters, duplicate behavior, macvlan checks, `until` prune tests.
- **Dependencies/integration:** Uses podman network + container operations and cross-endpoint schema checks.
- **Risks/study notes:** Network state leaks can affect later tests; includes older Docker filter shape compatibility check.

## `sources/virtualization-containers/podman/test/apiv2/36-quadlets.at`
- **Purpose:** Comprehensive Quadlet API tests (list/get/exists/install/update/delete; tar/multipart/replace/force cases).
- **Important symbols/config:** Rootless/root install dir resolution, extension validation, `replace=true`, delete `ignore`/`force`, pod filters.
- **Dependencies/integration:** Depends on `podman quadlet` CLI, filesystem writes in user/system quadlet dirs, optional `systemctl --user`.
- **Risks/study notes:** Host-environment sensitive (DBus/systemd availability); includes cleanup sweep for residual asset files.

## `sources/virtualization-containers/podman/test/apiv2/40-pods.at`
- **Purpose:** Pod lifecycle and pod-specific operations (exists/start/stop/restart/pause/top/stats/filtering/specgen).
- **Important symbols/config:** Pod and infra-container expectations; root/cgroupsv2 gating for stats/pause.
- **Dependencies/integration:** Ties pods with container API and stats stream behavior; uses generated spec for create-from-spec.
- **Risks/study notes:** Includes known TODO around prune semantics; streaming timeout checks may be environment-sensitive.

## `sources/virtualization-containers/podman/test/apiv2/44-mounts.at`
- **Purpose:** HostConfig mount/tmpfs compatibility and validation tests.
- **Important symbols/config:** Tmpfs option parsing, bind mount option rejection, `VolumeOptions.Subpath` behavior.
- **Dependencies/integration:** Requires running container and log capture parsing (`application/octet-stream` cleanup with `tr -d \0`).
- **Risks/study notes:** Useful targeted regression checks for mount option translation.

## `sources/virtualization-containers/podman/test/apiv2/45-system.at`
- **Purpose:** System endpoints (`system/df`, `libpod/system/df`, `system/prune`) and volume/image usage accounting.
- **Important symbols/config:** Version-gated `VirtualSize` checks (`v1.43` vs `v1.44+`), volume refcount transitions.
- **Dependencies/integration:** Relies on volume create/use/delete across container lifecycle, plus image build for df data.
- **Risks/study notes:** Contains hardcoded expected sizes (e.g., `LayersSize=12180391`) that may be fragile across image updates.

## `sources/virtualization-containers/podman/test/apiv2/47-subnet-pools.at`
- **Purpose:** Verifies `containers.conf` `default_subnet_pools` conversion into Docker-compatible `info.DefaultAddressPools`.
- **Important symbols/config:** Temporary config file and service restart.
- **Dependencies/integration:** Uses `stop_service/start_service` to inject config.
- **Risks/study notes:** Cleanly isolated; must restore default service config to avoid cross-test contamination.

## `sources/virtualization-containers/podman/test/apiv2/50-secrets.at`
- **Purpose:** Secret CRUD/list/filter/exists tests for compat and libpod endpoints.
- **Important symbols/config:** Base64 `Data`, name collisions, unsupported filter/error behavior, label inspect.
- **Dependencies/integration:** Uses Swarm-like compat secret schema and libpod secret list endpoint.
- **Risks/study notes:** Confirms `update` unimplemented (`501`), preserving explicit compatibility expectations.

## `sources/virtualization-containers/podman/test/apiv2/60-auth.at`
- **Purpose:** Registry auth endpoint tests against local TLS+htpasswd registry.
- **Important symbols/config:** `start_registry htpasswd`, wrong host/password/no-user/no-password cases, success status.
- **Dependencies/integration:** Needs local registry with generated cert and credentials from harness.
- **Risks/study notes:** Error-message matching includes environment/network-specific strings.

## `sources/virtualization-containers/podman/test/apiv2/70-short-names.at`
- **Purpose:** Short-name resolution behavior in compat API, with and without Docker Hub enforcement.
- **Important symbols/config:** `test_build` helper; service restart with custom `containers.conf`; checks tag/get/history/push/create/commit paths.
- **Dependencies/integration:** Depends on global short-name policy and restartable service config.
- **Risks/study notes:** Resolution behavior is policy-sensitive; this file is key for preventing regressions in name normalization semantics.

## `sources/virtualization-containers/podman/test/apiv2/80-kube.at`
- **Purpose:** Kube generate/play endpoints (legacy and current paths), including tar-upload and build-from-tar workflows.
- **Important symbols/config:** `libpod/generate/kube`, `libpod/kube/play`, `libpod/play/kube`, `replace=true`, `build=true`.
- **Dependencies/integration:** Combines container IDs, temp YAML/tar artifacts, cleanup via delete-play endpoints.
- **Risks/study notes:** Multi-step orchestration; output assertions are pattern-based to tolerate YAML variability.

## `sources/virtualization-containers/podman/test/apiv2/90-build.at`
- **Purpose:** Build endpoint tests for compat `/build` and `libpod/local/build`.
- **Important symbols/config:** `cleanBuildTest`, local context dir checks, custom dockerfile, additional build contexts, path validation guards.
- **Dependencies/integration:** Requires tar/context creation and image inspect for label verification.
- **Risks/study notes:** Good security-adjacent coverage for path traversal rejection (`../../../etc/passwd`).

## `sources/virtualization-containers/podman/test/apiv2/README.md`
- **Purpose:** Human-facing guide for APIv2 test framework usage and test authoring.
- **Important symbols/config:** Documents `t` helper semantics, path version-prefix behavior, payload modes (`.tar/.yaml/.json`), timeout pattern.
- **Dependencies/integration:** Canonical onboarding doc for this directory and `test-apiv2`.
- **Risks/study notes:** Mentions default `/v1.40` prefix, but harness currently defaults non-libpod paths to `/v1.44`; doc/code drift should be tracked.

## `sources/virtualization-containers/podman/test/apiv2/containers.conf`
- **Purpose:** Test-only config disabling compat API Docker Hub enforcement.
- **Important symbols/config:** `[engine] compat_api_enforce_docker_hub=false`.
- **Dependencies/integration:** Used by short-name tests after service restart.
- **Risks/study notes:** Critical for alternate short-name resolution branch coverage.

## `sources/virtualization-containers/podman/test/apiv2/containers.host-netns.conf`
- **Purpose:** Test config forcing container netns default to host.
- **Important symbols/config:** `[containers] netns="host"`.
- **Dependencies/integration:** Used in container create/network-mode compatibility tests.
- **Risks/study notes:** Must be applied via controlled restart and then reverted.

## `sources/virtualization-containers/podman/test/apiv2/containers.no_hosts.conf`
- **Purpose:** Test config enabling `no_hosts`.
- **Important symbols/config:** `[containers] no_hosts=true`.
- **Dependencies/integration:** Used to validate `/etc/hosts` behavior in container creation/init tests.
- **Risks/study notes:** Cross-test contamination risk if service config not restored.

## `sources/virtualization-containers/podman/test/apiv2/test-apiv2`
- **Purpose:** Main harness runner: starts service/registry, provides assertions/helpers, dispatches `.at` files, reports TAP-like output.
- **Important symbols/config:** `t` core HTTP helper; default routing (`/v1.44`, `/v6.0.0/libpod`); lifecycle helpers (`start_service`, `start_registry`, cleanup traps); env knobs (`PODMAN_TEST_IMAGE_*`, `CI_USE_REGISTRY_CACHE`).
- **Dependencies/integration:** Requires `curl`, `jq`, `podman`; sources each `.at` test in-process; manages shared `WORKDIR` logs/artifacts.
- **Risks/study notes:** Central single point of failure. Notable details: strict `ERR` trap cleanup, per-test context tagging, and format-sensitive parsing logic in `t` that all tests rely on.

