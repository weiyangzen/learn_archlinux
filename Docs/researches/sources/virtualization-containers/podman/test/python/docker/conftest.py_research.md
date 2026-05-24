# Research: sources/virtualization-containers/podman/test/python/docker/conftest.py

Source group: `group-034871-5342cf6b6fe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/python/docker/__init__.py`

- **Purpose:** Provides a `PodmanAPI` helper class for Python integration tests that interact with Podman while using Docker-compatible client flows.
- **Important symbols/configuration:**
- `PodmanAPI.__init__`: Builds base Podman CLI (`PODMAN` env override, default `bin/podman`), forces `--storage-driver=vfs`, sets `--cgroup-manager` from `CGROUP_MANAGER` (default `systemd`), optional debug flags via `PODMAN_PYTHON_TEST_DEBUG`.
- Creates per-instance temp anchor directory and derives `--root`, `--runroot`, and `image_cache`.
- Mutates process env: `CONTAINERS_REGISTRIES_CONF` points to generated temp config.
- Registry config source switches from `./test/registries.conf` to `./test/registries-cached.conf` when `CI_USE_REGISTRY_CACHE` is set; appends a mirror stanza (`mirror.localhost:5000`).
- `open(...)`: `subprocess.Popen` wrapper with stdio redirected to `DEVNULL`.
- `run(...)`: `subprocess.run` wrapper, optional `check`, captures stdout/stderr.
- `restore_image_from_cache(client: DockerClient)`: Pulls `constant.ALPINE`, saves image tar as `constant.ALPINE_TARBALL`, or loads cached tar via `podman load`.
- `flush_image_cache()`: Deletes `*.tar` in cache.
- `tear_down()`: Removes temp environment directory.
- **Dependencies:**
- Standard library: `os`, `tempfile`, `subprocess`, `shutil`, `pathlib`, `json` (imported but unused in shown code).
- Third-party: `docker.DockerClient`.
- Local: `.compat.constant` for image/tarball constants.
- External runtime assumptions: local Podman binary, test registry config files at relative `./test/...`.
- **Integration role:** Central test harness utility that isolates Podman storage/runtime per test process, standardizes command invocation, and supports image reuse for faster/more-stable integration tests.
- **Risks/limitations:**
- Global env mutation (`CONTAINERS_REGISTRIES_CONF`) can leak across tests in same process.
- Hardcoded relative config paths may break if working directory differs.
- `open()` discards all output, which can hinder debugging failed background commands.
- Cache bootstrap pulls remote image when missing, adding network/registry dependency.
- `json` appears unused (possible cleanup target).
- **Study notes:** Trace callers of `PodmanAPI` and `.compat.constant` to confirm lifecycle discipline (`tear_down` usage), image cache invalidation expectations, and whether registry mirror assumptions are CI-only or required locally.

## FILE: `sources/virtualization-containers/podman/test/python/docker/conftest.py`

- **Purpose:** Pytest hook customization for this test area.
- **Important symbols/configuration:**
- `pytest_report_header(config)`: returns static header string `"python client -- DockerClient"`.
- **Dependencies:** Pytest hook discovery (`conftest.py` convention); no explicit imports required for this hook.
- **Integration role:** Adds contextual label to pytest output so runs indicate DockerClient-oriented Python integration tests.
- **Risks/limitations:** Minimal; static text can become stale if test client strategy changes.
- **Study notes:** Check sibling `conftest.py` files for conflicting/overlapping report headers in broader test tree.

