# Research: sources/virtualization-containers/moby/contrib/init/openrc/docker.confd

Source group: `group-032375-6ee3277b9d94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/contrib/init/openrc/docker.confd`

- **Purpose**
  - User-editable OpenRC environment config for the Docker daemon init script (`/etc/init.d/docker`).
  - Centralizes runtime tunables without modifying the service script.

- **Important symbols / configuration**
  - `DOCKER_LOGFILE`, `DOCKER_OUTFILE`, `DOCKER_ERRFILE`: log routing (combined vs split stdout/stderr).
  - `DOCKER_PIDFILE`: PID file location.
  - `DOCKER_ULIMIT`: process limits applied by OpenRC (`rc_ulimit` in init script).
  - `DOCKER_RETRY`: shutdown signal timing policy (`TERM/.../KILL/...`).
  - `DOCKERD_BINARY`: path to daemon binary.
  - `CONTAINERD_SVC`: OpenRC service name dependency for containerd.
  - `DOCKER_OPTS`: extra daemon CLI options (default empty).

- **Dependencies**
  - Consumed by OpenRC init machinery and the paired `docker.initd`.
  - Assumes valid filesystem paths and service names used by OpenRC tools.

- **Integration role**
  - Acts as override layer feeding variables into `openrc-run` script defaults.
  - Enables distro/site-specific behavior (logging, limits, startup flags) via `/etc/conf.d/docker`.

- **Risks / gotchas**
  - Empty `DOCKER_OPTS` means behavior depends entirely on dockerd defaults unless explicitly set.
  - Invalid paths/permissions for log or pid files can break startup or logging.
  - Mismatch in `CONTAINERD_SVC` name can break dependency resolution.

- **Study notes**
  - This file is intentionally mostly commented; it documents supported knobs and expected semantics.
  - Practical behavior comes from how these vars are read in `docker.initd`.

---

### FILE: `sources/virtualization-containers/moby/contrib/init/openrc/docker.initd`

- **Purpose**
  - OpenRC service definition for managing `dockerd` lifecycle (start/background/reload/stop behavior via inherited defaults).

- **Important symbols / configuration flow**
  - `command="${DOCKERD_BINARY:-/usr/bin/dockerd}"`: daemon binary with conf.d override.
  - `pidfile="${DOCKER_PIDFILE:-/run/${RC_SVCNAME}.pid}"`: PID tracking.
  - `command_args="-p \"${pidfile}\" ${DOCKER_OPTS}"`: passes pidfile + user options to dockerd.
  - Log defaults:
    - `DOCKER_LOGFILE` default `/var/log/${RC_SVCNAME}.log`
    - `DOCKER_ERRFILE`/`DOCKER_OUTFILE` fall back to `DOCKER_LOGFILE`.
  - `start_stop_daemon_args` backgrounds process and redirects stdout/stderr.
  - `rc_ulimit` default `-c unlimited -n 524288 -u unlimited`.
  - `retry` default `TERM/60/KILL/10`.
  - `extra_started_commands="reload"` exposes custom reload action.
  - `depend()` requires `${CONTAINERD_SVC:-containerd}`.
  - `start_pre()` ensures log file exists with mode `0644`, owner `root:docker`.
  - `reload()` sends `HUP` to PID from pidfile.

- **Dependencies**
  - OpenRC runtime (`openrc-run`, `start-stop-daemon`, `checkpath`, `ebegin/eend`).
  - Container runtime dependency service (`containerd` by default).
  - System group `docker` for log file ownership in `start_pre`.

- **Integration role**
  - Bridges OpenRC service control and dockerd CLI/runtime expectations.
  - Uses `docker.confd` variables as primary customization interface.

- **Risks / gotchas**
  - `start_pre` assumes `docker` group exists; missing group can fail startup prep.
  - `reload` uses `HUP`; daemon behavior depends on dockerd’s signal handling.
  - Incorrect `DOCKER_OPTS` quoting/content can produce failed daemon invocation.
  - PID file drift/staleness can affect reload/stop correctness.

- **Study notes**
  - Script relies heavily on OpenRC conventions; most lifecycle behavior is inherited rather than reimplemented.
  - Useful audit points: signal semantics, log redirection paths, and dependency ordering with containerd.

