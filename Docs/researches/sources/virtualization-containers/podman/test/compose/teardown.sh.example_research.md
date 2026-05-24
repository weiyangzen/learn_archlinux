# Research: sources/virtualization-containers/podman/test/compose/teardown.sh.example

Source group: `group-034807-4e808321f7bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/compose/README.md`

- Purpose: Defines the contract for Podman’s compose test harness targeting `docker-compose v2` only; explains per-test directory structure and execution lifecycle.
- Important conventions:
- Each test case is a subdirectory with `docker-compose.yml` plus any fixture files (`Containerfile`, copied assets, etc.).
- Optional hooks: `setup.sh` runs before `docker-compose up -d`; `teardown.sh` runs after `docker-compose down`.
- `tests.sh` typically uses `test_port <port> <op> <expect>` with `=` exact match and `~` substring regex-style check.
- Invocation: `sudo test/compose/test-compose [pattern]`; optional pattern filters subdirectories.
- Debug mode: `COMPOSE_WAIT=1` pauses before teardown so operators can inspect temp roots and logs.
- Dependencies and integration role: This README is the operator-facing spec for how test assets must be laid out to plug into `test-compose`.
- Risks/notes:
- Assumes `docker-compose` CLI availability and behavior compatible with Podman socket.
- Debug instructions rely on temp-directory discovery and manual inspection; no automated artifact indexing.

## `sources/virtualization-containers/podman/test/compose/setup.sh.example`

- Purpose: Minimal example of per-test setup hook.
- Important symbols/config:
- `ENV_PASSTHRU` exported from `random_string 20`.
- Depends on `random_string` being defined by harness (`test-compose`) before sourcing.
- Integration role: Demonstrates that `setup.sh` is sourced (not executed), so exported env vars propagate into compose/test steps in the same shell context.
- Risks/notes:
- If a test relies on this variable but forgets `export`, compose-time env passthrough may fail.
- Example is intentionally simple; real setup may need cleanup symmetry with teardown.

## `sources/virtualization-containers/podman/test/compose/teardown.sh.example`

- Purpose: Minimal example teardown hook.
- Important symbols/config:
- `unset ENV_PASSTHRU`.
- Integration role: Shows teardown is sourced on shell exit path (via trap in harness), allowing environment/process cleanup.
- Risks/notes:
- Comment explicitly says this example is unnecessary; real teardown should focus on side-effect cleanup (files, mounts, sockets), not only env unsets.

## `sources/virtualization-containers/podman/test/compose/test-compose`

- Purpose: Full compose test runner/harness that provisions isolated Podman service state, runs each compose fixture, evaluates checks, and emits TAP-like results.
- Important symbols/config:
- `TEST_ROOTDIR`, `PODMAN_BIN`, `DOCKER_SOCK` control paths/binaries.
- `WORKDIR` temp root under `${TMPDIR:-/var/tmp}`; per-run logs in `$TMPDIR/test-compose.log*`.
- Result accounting via files: `.testcounter`, `.failures` (subshell-safe counters).
- Rootless detection via `is_rootless`; rootless path uses `PODMAN_CONNECTIONS_CONF` + named connection `compose-sock`; root path exports `DOCKER_HOST`.
- `PODMAN_COMPOSE_WARNING_LOGS=false` suppresses compose warning noise for stderr-sensitive tests.
- Core helper APIs for tests: `is`, `like`, `_show_ok`, `test_port`, `podman`, `podman_compose`, `random_string`.
- Dependencies:
- External tools required: `curl`, `docker-compose`.
- Podman binary expected at `test/../../bin/podman` relative to script.
- Uses SELinux command `chcon`, mount cleanup (`umount`), and `podman unshare` for rootless cleanup.
- Integration role:
- Orchestrates each test directory lifecycle:
- Optional skip gates: `SKIP`, `SKIP_ROOT`.
- `start_service` launches `podman system service --time 0 unix://...`.
- Sources `setup.sh`, runs `podman_compose up -d`, sources `tests.sh`, optional pause (`COMPOSE_WAIT`), then `podman_compose down`.
- Applies teardown via EXIT trap if `teardown.sh` exists.
- Emits TAP header/footer (`TAP version 13`, `1..N`) and exits with failure count.
- Risks and weak points:
- Readiness check for socket is existence-only (`test -S`), not request/response health; race risk.
- Uses `expr` pattern matching in `like`; regex/shell escaping edge cases can produce false positives/negatives.
- Some TODO/FIXME areas: limited runroot path constraints, incomplete diagnostics on failures (`down` failure, missing automatic container logs), known EBUSY overlay workaround.
- Cleanup relies on environment (`PODMAN_TESTS_KEEP_WORKDIR` toggles deletion) and unmount behavior; failure could leak temp artifacts.
- `docker-compose` naming in variables (`docker_compose_rc`) is legacy terminology while actual runner may be `podman compose` in rootless path.
- Study notes:
- Good example of shell test harness design under subshell constraints (file-backed counters).
- Rootless vs root behavior is explicitly bifurcated and is key to understanding test portability.
- Hook sourcing (`setup.sh`/`teardown.sh`/`tests.sh`) means shared variable/function context; tests can call harness helpers directly.

