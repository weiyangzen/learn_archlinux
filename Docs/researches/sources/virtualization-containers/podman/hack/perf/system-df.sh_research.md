# Research: sources/virtualization-containers/podman/hack/perf/system-df.sh

Source group: `group-034632-bb0483c0f4ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/hack/perf/README.md`
- **Purpose**: Defines this directory as a micro-benchmark suite for comparing two container engines (default: Podman vs Docker).
- **Important config/symbols**: `ENGINE_A`, `ENGINE_B`, `RUNS`, `NUM_CONTAINERS`, `IMAGE`; execution pattern `sudo sh $script.sh`.
- **Dependencies**: Assumes shell scripts in same folder and working container CLIs.
- **Integration role**: Entry-point documentation that standardizes benchmark knobs across all scripts.
- **Risks**: Explicit destructive behavior (`system prune`) can remove local artifacts; `sudo` requirement increases blast radius.
- **Study notes**: README says “systemd prune” but scripts use `system prune`; verify wording consistency.

### `sources/virtualization-containers/podman/hack/perf/bz-2162111.sh`
- **Purpose**: Specialized benchmark reproducing/measuring a complex container lifecycle scenario (likely tied to bug/perf issue `bz-2162111`) across create/start/stop/remove phases.
- **Important symbols/config**: dynamic temp files/scripts via `mktemp`; shared names `volume_name`, `container_name`, `network_name`; heavy `container_cmd` with network aliases, bind mounts, named volume, caps/ulimits, timeout.
- **Dependencies**: `helpers.bash` (`echo_bold`, env defaults), `hyperfine`, both engines supporting `network create`, `volume`, and identical CLI flags.
- **Integration role**: Extends generic perf suite with a realistic/high-complexity workload beyond simple `run/create`.
- **Risks**: 
  - Script is `sh` but uses `source` (non-POSIX in many `/bin/sh` implementations).
  - Uses `--suffix` in `mktemp` (GNU behavior; portability concern).
  - Network is created but not explicitly removed (left to prune).
  - Output label says `$NUM_CONTAINERS`, but operations act on one named container per run.
- **Study notes**: Good pattern for benchmark isolation using generated `--prepare` scripts; validate fairness because preparation work differs by phase.

### `sources/virtualization-containers/podman/hack/perf/create.sh`
- **Purpose**: Benchmarks container creation latency (`create` only) between engines.
- **Important symbols/config**: `setup`; `hyperfine --warmup 10 --runs $RUNS`; commands `$ENGINE_A create $IMAGE` vs `$ENGINE_B create $IMAGE`.
- **Dependencies**: `helpers.bash`, `hyperfine`, engine CLIs.
- **Integration role**: Baseline lifecycle metric used alongside run/start/stop/rm scripts.
- **Risks**: Repeated creates without per-iteration cleanup may accumulate state during benchmark window.
- **Study notes**: Post-run `system prune` ensures directory-level hygiene for subsequent scripts.

### `sources/virtualization-containers/podman/hack/perf/helpers.bash`
- **Purpose**: Shared configuration and helper routines for all perf scripts.
- **Important symbols/config**: default envs (`ENGINE_A/B`, `RUNS`, `NUM_CONTAINERS`, `IMAGE`); `echo_bold`; `setup`; `pull_image`; `create_containers`.
- **Dependencies**: `tput`, both container engines, shell brace expansion/eval behavior.
- **Integration role**: Centralizes pre-test cleanup/image pull and common workload generation.
- **Risks**:
  - `create_containers` loop `"{0..$NUM_CONTAINERS}"` yields `NUM_CONTAINERS+1` iterations (off-by-one vs label).
  - `eval` in loop generation is unnecessary and fragile.
  - `tput` may fail in non-interactive/minimal terminals.
- **Study notes**: This file defines benchmark semantics; any default change here affects the whole suite.

### `sources/virtualization-containers/podman/hack/perf/ps.sh`
- **Purpose**: Compares `ps -a` performance with many pre-created containers.
- **Important symbols/config**: `create_containers` before `hyperfine`; benchmark commands `ps -a`.
- **Dependencies**: `helpers.bash`, `hyperfine`.
- **Integration role**: Measures listing/metadata query overhead under container-count pressure.
- **Risks**: Container population relies on helper loop behavior (including off-by-one).
- **Study notes**: Useful for control-plane scaling analysis, not runtime workload performance.

### `sources/virtualization-containers/podman/hack/perf/rm.sh`
- **Purpose**: Benchmarks repeated removal of a single named container pattern.
- **Important symbols/config**: fixed name `123`; `hyperfine --prepare "<engine> create --name=123 $IMAGE"` then `<engine> rm 123`.
- **Dependencies**: `helpers.bash`, `hyperfine`.
- **Integration role**: Isolated teardown-path benchmark in lifecycle suite.
- **Risks**: Hard-coded name may collide with external runs if cleanup is interrupted.
- **Study notes**: Good micro-benchmark for delete-path latency with minimal confounders.

### `sources/virtualization-containers/podman/hack/perf/run.sh`
- **Purpose**: Benchmarks `run` performance in two modes: normal (`run`) and ephemeral (`run --rm`).
- **Important symbols/config**: two `hyperfine` blocks separated by `setup`; fixed container name `123`; pre-clean with `rm -f 123 || true`.
- **Dependencies**: `helpers.bash`, `hyperfine`.
- **Integration role**: Captures high-frequency “create+start+exec+exit” path and cleanup-on-exit path.
- **Risks**: Re-running `setup` between phases prunes system again, potentially making phase-to-phase comparisons non-contiguous.
- **Study notes**: Distinguishing `--rm` vs non-`--rm` is valuable because cleanup strategy often changes engine behavior.

### `sources/virtualization-containers/podman/hack/perf/start.sh`
- **Purpose**: Benchmarks `start` latency for pre-created stopped containers.
- **Important symbols/config**: per-iteration `--prepare` removes prior container and recreates named container `123` with `true`.
- **Dependencies**: `helpers.bash`, `hyperfine`.
- **Integration role**: Focuses specifically on startup path excluding image pull and heavy runtime setup.
- **Risks**: Depends on engines supporting identical `create ... true` semantics.
- **Study notes**: Useful complement to `run.sh` when separating create-vs-start costs.

### `sources/virtualization-containers/podman/hack/perf/stop.sh`
- **Purpose**: Benchmarks stopping a running container.
- **Important symbols/config**: per-iteration prep runs detached container `top` then benchmarks `stop 123`.
- **Dependencies**: `helpers.bash`, `hyperfine`, container image containing `top` (alpine does).
- **Integration role**: Teardown runtime-path metric in lifecycle coverage.
- **Risks**: If container command exits unexpectedly, stop benchmark may measure error paths.
- **Study notes**: Using `top` keeps container alive predictably for stop timing.

### `sources/virtualization-containers/podman/hack/perf/system-df.sh`
- **Purpose**: Compares storage/accounting command performance (`system df`) after creating many containers.
- **Important symbols/config**: `create_containers` prepopulation; benchmark `system df`.
- **Dependencies**: `helpers.bash`, `hyperfine`.
- **Integration role**: Measures engine metadata/storage-reporting scalability.
- **Risks**: Results sensitive to local storage driver and host filesystem state.
- **Study notes**: Complements `ps.sh`; both are introspection workloads rather than container execution workloads.

