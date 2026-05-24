# Research: sources/virtualization-containers/moby/contrib/init/sysvinit-redhat/docker.sysconfig

Source group: `group-032378-504fc6a8d9db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/contrib/init/sysvinit-redhat/docker`

### Purpose
Legacy Red Hat SysV init script for managing the Docker daemon (`dockerd`) as a service (`start|stop|status|restart|...`), including lock/pid handling and basic startup logging.

### Important symbols / configuration
- `prog="docker"`: service name anchor for pid/lock/log paths.
- `exec="/usr/bin/dockerd"`: daemon binary path.
- `unshare=/usr/bin/unshare`: wraps daemon start with `-m` (mount namespace unshare).
- `pidfile="/var/run/docker.pid"`, `lockfile="/var/lock/subsys/docker"`, `logfile="/var/log/docker"`.
- Optional config import: `. /etc/sysconfig/docker` (loads `other_args`).
- `prestart()`: checks `cgconfig` service and starts it if not running.
- `check_for_cleanup()`: removes stale pidfile if recorded PID is not alive.
- Start path waits up to 10s for pidfile creation (workaround noted in inline comment referencing moby issue #5359).

### Dependencies
- Red Hat init helpers: `. /etc/rc.d/init.d/functions` (`killproc`, `status`, `success`, `failure`).
- External commands/services: `service`, `cgconfig`, `unshare`, `dockerd`, `ps`, shell arithmetic/sleep.
- Runtime assumptions: writable `/var/run`, `/var/lock/subsys`, `/var/log`.

### Integration role
Bridges Moby daemon into SysV boot/service lifecycle (`chkconfig` headers + LSB INIT INFO), enabling distro-era service management before systemd-native units.

### Risks / caveats
- Shebang is `/bin/sh` but uses `[[ ... ]]` in `prestart`; non-Bash `/bin/sh` would break.
- Uses `service cgconfig ...`; assumes cgroup config service exists and is compatible.
- Backgrounds daemon and relies on pidfile timing; startup can fail if pidfile is delayed/misconfigured.
- Logs appended to single file without rotation concerns handled here.
- Minimal argument safety around `$other_args` (expected simple admin-provided flags).

### Study notes
- Read alongside historical systemd unit migration to compare lifecycle semantics.
- Track how `dockerd` historically wrote pidfile and why polling was needed.
- Note namespace choice (`unshare -m`) as a distro packaging decision, not daemon intrinsic behavior.

---

## FILE: `sources/virtualization-containers/moby/contrib/init/sysvinit-redhat/docker.sysconfig`

### Purpose
Default SysV environment/config file for Docker service flags on Red Hat-style systems.

### Important symbols / configuration
- `other_args=""`: operator-editable extra CLI args appended by init script to `dockerd`.

### Dependencies
- Consumed by the init script via `. /etc/sysconfig/docker`.
- Effective only when SysV script path is used.

### Integration role
Provides separation of package-managed init logic vs. local admin runtime options (persistent service customization without editing init script).

### Risks / caveats
- Free-form shell string; malformed quoting/options can break daemon startup.
- No validation in this file; interpretation depends entirely on init script and daemon CLI behavior.

### Study notes
- Check historical docs/examples for expected `other_args` patterns (storage/network/debug flags, etc.).
- Compare with modern drop-in/environment config patterns in systemd-based deployments.

