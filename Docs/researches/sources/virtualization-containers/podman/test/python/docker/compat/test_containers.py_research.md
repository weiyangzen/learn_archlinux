# Research: sources/virtualization-containers/podman/test/python/docker/compat/test_containers.py

Source group: `group-034873-8a80bb2489b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/python/docker/compat/README.md`
- Purpose: Operator-facing guide for running Docker-compat regression tests (docker-py against Podman service).
- Important configuration: Uses `unittest` discovery under `test/python/docker`; includes class-level and method-level invocation patterns.
- Dependencies: `python3-docker` package and repository-root execution context.
- Integration role: Entry documentation for contributors validating Podman Docker API compatibility.
- Risks: Fedora version note (`32,33`) is stale and may mislead newer environments; no mention of required Podman service preconditions here.
- Study notes: Confirms suite is standard `unittest` (not pytest), so setup/teardown behavior in base classes is central.

## `sources/virtualization-containers/podman/test/python/docker/compat/__init__.py`
- Purpose: Package marker for `compat` test module namespace.
- Important symbols/configuration: None (empty file).
- Dependencies: Python import system/package discovery.
- Integration role: Enables imports like `from test.python.docker.compat import ...`.
- Risks: None directly; behavior depends entirely on sibling modules.
- Study notes: Useful checkpoint that package wiring is intentionally minimal.

## `sources/virtualization-containers/podman/test/python/docker/compat/common.py`
- Purpose: Shared fixtures/helpers and lifecycle management for all compat test cases.
- Important symbols/configuration: `DockerTestCase`, `run_top_container`, `remove_all_containers`, `remove_all_images`; hardcoded service endpoint `tcp:127.0.0.1:8080`; startup wait `time.sleep(2)`.
- Dependencies: `docker.DockerClient`, `test.python.docker.PodmanAPI`, compat constants (`ALPINE`), subprocess management.
- Integration role: Core test harness; every derived test relies on this class for Podman service bootstrapping, seeded image/container state, and cleanup.
- Risks: Fixed port `8080` can collide; fixed sleep can cause flaky readiness; force-removal cleanup can hide leakage/debug signals; `removeprefix("sha256:")` assumes API handling nuance noted by FIXME.
- Study notes: Per-test setup intentionally creates a running `top` container, so baseline container count assumptions across tests start at 1.

## `sources/virtualization-containers/podman/test/python/docker/compat/constant.py`
- Purpose: Central constants for image references and Docker API compatibility target.
- Important symbols/configuration: `ALPINE`, `ALPINE_SHORTNAME`, `ALPINE_TARBALL`, `BB`, `NGINX`, `DOCKER_API_COMPATIBILITY_VERSION="1.44"`.
- Dependencies: External registries (`quay.io/libpod/...`) and version expectations in schema validation tests.
- Integration role: Reduces duplication and keeps test data aligned across modules.
- Risks: Floating `:latest` tags can cause non-determinism; compatibility version can drift from vendored swagger version.
- Study notes: This file defines contract-level assumptions; changes here can silently shift many test expectations.

## `sources/virtualization-containers/podman/test/python/docker/compat/swagger.go`
- Purpose: Forces vendoring of Docker swagger spec via Go module dependency retention.
- Important symbols/configuration: Blank import `_ "github.com/moby/moby/api"`.
- Dependencies: Go vendoring workflow (`go mod vendor`) and Moby API package layout.
- Integration role: Bridges Go vendoring and Python tests by ensuring `vendor/.../swagger.yaml` exists for schema-driven validation.
- Risks: Upstream path/package changes in Moby can break vendored spec availability without Python code changes.
- Study notes: This is an infrastructure anchor file, not runtime logic; deleting it can break compatibility tests indirectly.

## `sources/virtualization-containers/podman/test/python/docker/compat/test_containers.py`
- Purpose: Broad container-behavior compatibility tests through docker-py against Podman service.
- Important symbols/configuration: `TestContainers`; many lifecycle tests (`start/stop/kill/restart/remove/pause/unpause`), mount/archive/workdir/build behaviors, `wait(condition="next-exit")`, schema validation with `OAS31Validator` and vendored swagger.
- Dependencies: `docker` SDK/models/errors, `yaml`, `jsonschema`, `openapi_schema_validator`, vendored `swagger.yaml`, shared harness in `common`.
- Integration role: Main behavioral regression surface for Docker API parity, including contract validation of inspect payload shape.
- Risks: Some assertions encode known Podman divergence (HTTP 500/304 comments) and may be brittle; uses thread+sleep timing; opens swagger file without context manager; likely bug in `if newversion := spec["info"]["version"] != DOCKER_API_COMPATIBILITY_VERSION` (`newversion` becomes bool, not version string).
- Study notes: The inspect-schema test is the strongest API contract check and likely the first to fail on Moby spec updates; test includes selective error suppression for `None` typing and Windows-only fields.

## `sources/virtualization-containers/podman/test/python/docker/compat/test_images.py`
- Purpose: Image operation compatibility tests (tag/list/search/remove/history/save/load/build).
- Important symbols/configuration: `TestImages`; build path `test/python/docker/build_labels`; tarball cache writes under `TestImages.podman.image_cache`.
- Dependencies: `docker.errors`, filesystem I/O, JSON parsing for low-level API build output, shared helpers/constants.
- Integration role: Verifies high-level and low-level image APIs behave as docker-py clients expect.
- Risks: Search tests depend on external registry/search behavior; count assertions rely on deterministic starting image set; `assert "errorDetail" not in parsed` uses bare `assert` (can be optimized out with `-O`).
- Study notes: Includes both object API (`self.docker.images.*`) and raw API stream (`self.docker.api.build`) coverage, which helps catch serialization/protocol mismatches.

## `sources/virtualization-containers/podman/test/python/docker/compat/test_system.py`
- Purpose: System/info/version compatibility checks for Podman service responses.
- Important symbols/configuration: `TestSystem`; asserts registry mirror details in `info()` and container count progression.
- Dependencies: Shared `DockerTestCase`; imports `constant` from `test.python.docker` (not compat constants).
- Integration role: Smoke-level validation for daemon metadata and version endpoint contract.
- Risks: Hardcoded registry config expectations (`localhost:5000`, mirror) can fail in differently configured environments; cross-module constant import may create coupling confusion if duplicate constants diverge.
- Study notes: Container count test relies on harness-created `top` container baseline, consistent with `common.DockerTestCase` design.

