# Research: sources/virtualization-containers/moby/contrib/init/sysvinit-debian/docker.default

Source group: `group-032377-7e4f86ff6877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/contrib/init/sysvinit-debian/docker`

**Purpose**
Legacy Debian SysV init script for managing the Docker daemon (`dockerd`) via `service docker ...`.

**Important symbols / configuration**
- `DOCKERD`: daemon binary path (default `/usr/bin/dockerd`).
- `DOCKER_PIDFILE`: pidfile written by Docker (`/var/run/docker.pid`).
- `DOCKER_SSD_PIDFILE`: pidfile written by `start-stop-daemon` (`/var/run/docker-ssd.pid`).
- `DOCKER_LOGFILE`: daemon stdout/stderr sink (`/var/log/docker.log`).
- `DOCKER_OPTS`: extra daemon flags; can be overridden in `/etc/default/docker`.
- LSB init metadata (`BEGIN INIT INFO`) defines boot runlevels and soft deps (`cgroupfs-mount`, `cgroup-lite`).

**Dependencies**
- `/lib/lsb/init-functions` for logging/status helpers.
- `start-stop-daemon`, `ps`, `id`, `chgrp`, shell `ulimit`.
- Runtime expectation of `docker` group for log file group ownership.

**Integration role**
- Entry point for non-systemd Debian-style service lifecycle (`start|stop|restart|status`).
- Loads `/etc/default/docker` to inject environment/site-local daemon options without editing script.

**Risks / caveats**
- `set -e` makes startup brittle: missing `docker` group (`chgrp docker ...`) or failing `ulimit` can abort startup.
- Dual pidfile model can drift (Docker pidfile vs SSD pidfile), affecting stop/status behavior.
- Uses `--background --no-close` with log redirection; rotation/permissions must be handled externally.
- Script logic is SysV-specific and not suitable for systemd hosts.

**Study notes**
- Good example of pre-systemd daemon supervision patterns.
- Worth comparing with modern `dockerd.service` behavior (resource limits, restart policy, logging, cgroup handling).

---

### FILE: `sources/virtualization-containers/moby/contrib/init/sysvinit-debian/docker.default`

**Purpose**
Template/default config file for site-local customization of the SysV init script.

**Important symbols / configuration**
- `DOCKERD` override for nonstandard daemon path.
- `DOCKER_OPTS` for daemon CLI flags (example DNS settings).
- Optional `http_proxy` export for daemon network egress.
- Optional `DOCKER_TMPDIR` export for Docker temp data location.
- Explicit warning: this file is **not** for systemd setups.

**Dependencies**
- Sourced by the SysV init script at `/etc/default/docker`.
- Effective only when using the SysV init flow from the companion `docker` script.

**Integration role**
- Keeps deployment-specific settings decoupled from versioned init script code.
- Acts as operator-facing customization surface in Debian SysV environments.

**Risks / caveats**
- Options are shell-sourced, so syntax errors can break service startup.
- Sensitive values in options/env may be exposed via process listings or logs.
- Users on systemd may mistakenly edit this file and see no effect.

**Study notes**
- Minimal but important bridge between packaged defaults and host policy.
- Confirms this contrib path targets legacy init systems, not current default Linux service managers.

