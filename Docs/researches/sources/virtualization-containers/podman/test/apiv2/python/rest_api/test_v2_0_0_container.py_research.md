# Research: sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_container.py

Source group: `group-034795-2771b1335545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/__init__.py`
- **Purpose:** Package marker for `rest_api` tests.
- **Important symbols/config:** None (empty file).
- **Dependencies:** Python package import mechanics only.
- **Integration role:** Enables relative imports like `from .fixtures import APITestCase` across sibling test modules.
- **Risks:** None directly; accidental removal can break package-relative imports in some runners.
- **Study notes:** Treat as structural glue, not behavior-bearing code.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_artifact.py`
- **Purpose:** End-to-end API tests for artifact lifecycle and behavior (`add`, `add_local`, `inspect`, `list`, `pull`, `push`, `remove`, `extract`) on libpod v2 REST endpoints.
- **Important symbols/config:** `ArtifactTestCase(APITestCase)`, fixture helpers `Artifact`/`ArtifactFile`; query flags like `replace`, `append`, `artifactMIMEType`, `fileMIMEType`, `annotations`, `retry`, `retryDelay`, `ignore`, `all`.
- **Dependencies:** `requests`, `tarfile`, filesystem writes (`test.tar`), fixture layer from `.fixtures.api_testcase`; external registries (`quay.io`, localhost fake refs).
- **Integration role:** Validates artifact API contract, schema fields (`Manifest`, `layers`, annotations), MIME detection, and negative-path error messaging.
- **Risks:** High flake potential from remote registry/network/auth behavior; error text assertions are strict; shared artifact names can couple tests by state.
- **Study notes:** Good map of API semantics and edge cases, especially replace vs append incompatibility and extraction-by-title behavior.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_container.py`
- **Purpose:** Broad compatibility/libpod container API coverage: list/filter, inspect, lifecycle, stats/top/logs/attach, prune, host config options, and network namespace inspect behavior.
- **Important symbols/config:** `ContainerTestCase`, `ContainerCompatibleAPITestCase`; helpers `execute_process`, `create_named_network_ns`, `delete_named_network_ns`; explicit API versions (`/v1.40`, one `/v1.4.0/libpod/...`).
- **Dependencies:** `requests`, `dateutil.parse`, threading/queue/multiprocessing, subprocess shelling to `ip netns`, root privilege for namespace test, APITestCase `podman.run`.
- **Integration role:** Exercises Docker-compatible and libpod endpoints, including streaming behaviors (`top`, `attach`) and config translation (`Healthcheck`, `HostConfig`, memory/port bindings/cgroupns).
- **Risks:** Significant nondeterminism from timing (`sleep`, polling), streaming/WebSocket-like behaviors, root-only path, shell command reliance, possible cleanup gaps.
- **Study notes:** Valuable for protocol-level behavior (status codes 200/204/304/409/101), and for understanding how inspect output should represent user-supplied host/container config.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_image.py`
- **Purpose:** Tests image listing/inspect/delete/pull/create/search/history/tree across compatibility endpoints.
- **Important symbols/config:** `ImageTestCase`; helper `check_response_keys` for pull stream stanza validation; `mp.set_start_method('fork')` in search tests.
- **Dependencies:** `requests`, `json`, `dateutil.parse`, `multiprocessing`; external registry availability for pull/search/create.
- **Integration role:** Verifies Docker v1.40 schema compatibility and output framing (line-delimited JSON in pull responses).
- **Risks:** External network/registry dependencies and platform assumptions (`platform=linux/amd64...`) can cause environmental flakes; start-method setting may conflict if repeated in same process.
- **Study notes:** Pull test matrix is useful to understand quiet vs non-quiet response shape and non-existing image error envelope keys.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_manifest.py`
- **Purpose:** Minimal negative test for manifest creation with invalid image name.
- **Important symbols/config:** `ManifestTestCase.test_manifest_409` (despite name, expects HTTP 400).
- **Dependencies:** `requests`, `APITestCase`.
- **Integration role:** Guards basic error handling path on `/manifests/create`.
- **Risks:** Test name/status mismatch can confuse maintainers.
- **Study notes:** Candidate for rename or expanded assertions if doing test hygiene work.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_network.py`
- **Purpose:** Network API CRUD/connect/prune verification for compatibility endpoints.
- **Important symbols/config:** `NetworkTestCase`; tests for network create, post-create connect, inspect, delete, prune; randomized names.
- **Dependencies:** `requests`, `random`, running container/image availability (`alpine:latest`).
- **Integration role:** Confirms network state is reflected in container inspect (`NetworkSettings.Networks.*.NetworkID`) and network lifecycle operations work.
- **Risks:** Assumes default environment networking behavior; TODOs indicate incomplete alias/multi-network assertions; one assertion likely typo (`self.assertEqual(create.status_code, 201, prune_create.text)`).
- **Study notes:** Good baseline for network compatibility behavior, but coverage depth is limited for advanced network options.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_pod.py`
- **Purpose:** Regression test for pod start conflict on host port collision (issue reference in docstring).
- **Important symbols/config:** `TestApi.test_pod_start_conflict`; creates two pods with same host port mapping and verifies second start gets `409` plus non-empty `Errs`.
- **Dependencies:** `requests`, `random`, `APITestCase`, image `quay.io/libpod/alpine:latest`.
- **Integration role:** Validates scheduler/network conflict handling and error reporting when pod infra/container start collides.
- **Risks:** Depends on host port availability (`127.0.0.1:8889`); potential interference if port already used by environment.
- **Study notes:** Focused, high-signal regression case; narrow scope.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_system.py`
- **Purpose:** System-level API tests: info, events, ping, version, disk-usage (`df`), reference-id propagation.
- **Important symbols/config:** `SystemTestCase`; compares `/info` output with CLI `podman info` parsed via `yaml`; checks compatibility headers on `/_ping`.
- **Dependencies:** `requests`, `yaml`, `uuid`, `json`, APITestCase `podman.run`.
- **Integration role:** Bridges API/CLI consistency checks and ensures compatibility metadata headers and deprecated event fields are present.
- **Risks:** Relies on exact `SecurityOptions` behavior and CLI output shape; potential breakage if event schema or component naming evolves.
- **Study notes:** `test_version` uses `oci_name` without guaranteed initialization before assertion; logic assumes at least one `OCI Runtime*` component.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/test_v2_0_0_volume.py`
- **Purpose:** Volume CRUD and prune semantics tests for compatibility and libpod volume endpoints, including label handling precedence.
- **Important symbols/config:** `VolumeTestCase`; tests `Label` vs `Labels`, and `filters={"all":{"true":True}}` behavior for pruning named volumes.
- **Dependencies:** `requests`, `json`, filesystem writes under returned `Mountpoint`, random naming.
- **Integration role:** Validates API schema compatibility and current Podman/Docker prune behavior distinctions.
- **Risks:** Writes directly into mountpoint paths; assumes host filesystem permissions and mountpoint accessibility; prune semantics may shift over versions.
- **Study notes:** Clear documentation-through-tests of label field normalization and override precedence.

## `sources/virtualization-containers/podman/test/apiv2/python/rest_api/v1_test_rest_v1_0_0.py`
- **Purpose:** Legacy v1.0.0 libpod API smoke/integration suite with self-managed `podman system service` lifecycle.
- **Important symbols/config:** Global `PODMAN_URL`, `_url`, `podman()`, `ctnr()`, class-level service setup/teardown; helper `validateObjectFields` (module-level, called as instance method style).
- **Dependencies:** `requests`, `subprocess`, `multiprocessing.Process`, `dateutil.parse`; local podman binary (`PODMAN_BINARY` or `bin/podman`), TCP service on `localhost:8080`.
- **Integration role:** End-to-end test harness that boots service, seeds images/containers, and validates broad v1 endpoints.
- **Risks:** Heavy environmental coupling (port 8080, binary path, timing sleeps), potential race conditions and brittle service health checks; helper placement/style is unconventional.
- **Study notes:** Useful historical baseline for API compatibility evolution; contrasts with newer APITestCase-based v2 suite architecture.

