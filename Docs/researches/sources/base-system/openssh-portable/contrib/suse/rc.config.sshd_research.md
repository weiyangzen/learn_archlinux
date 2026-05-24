# Research: sources/base-system/openssh-portable/contrib/suse/rc.config.sshd

Source group: `group-004282-cf0dd5e2fa15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/contrib/suse/openssh.spec`

- **Purpose:** RPM spec for SUSE-style packaging of OpenSSH (`openssh` + optional `askpass` subpackage), including build, install, service lifecycle hooks, file ownership/modes, and upgrade behavior.
- **Important symbols/configuration:**
  - `%define build_x11_askpass 1` with override `%{?skip_x11_askpass...}`.
  - Fixed privsep account IDs: `%define sshd_gid 65`, `%define sshd_uid 71`.
  - `Version: 10.3p1`, `Source0` main tarball, `Source1` x11 askpass tarball (`xversion 1.2.4.1`).
  - `%configure` flags: `--sysconfdir=/etc/ssh`, `--with-privsep-path=/var/lib/empty`, `--with-pam`, `--libexecdir=%{_libdir}/ssh`.
  - Scriptlets: `%pre` creates `sshd` user/group, `%post` runs `ssh-keygen -A`, service registration macros, `%preun/%postun` stop/restart hooks.
  - `%files` defines strict perms (e.g., `sshd_config` 0600, `ssh-keysign` setuid 4711).
- **Dependencies:**
  - Runtime `PreReq: openssl`; build deps include `openssl`, `zlib-devel`; conditional `XFree86-devel` for askpass.
  - Installs and depends on SUSE init/sysconfig/PAM integration files from `contrib/suse/*`.
- **Integration role:** Primary bridge from upstream OpenSSH source to SUSE system layout and service model (init.d + fillup/sysconfig + PAM), including package split and migration (`Obsoletes/Provides` for legacy `ssh` naming).
- **Risks:**
  - Legacy RPM metadata/macros (`BuildPrereq`, `BuildRoot`, old SUSE service macros) may be incompatible with modern build tooling.
  - Hardcoded UID/GID can collide in heterogeneous environments.
  - Host key generation occurs in both `%post` and init start script (redundant, though generally idempotent).
  - Mixed-era paths (`/var/adm/fillup-templates`, `/usr/X11R6/...`) indicate historical assumptions.
- **Study notes:**
  - Use this as the authoritative packaging contract for what binaries/docs/configs and permissions SUSE expects.
  - Changelog shows long-lived maintenance history and adaptation to upstream changes (e.g., `ssh-sk-helper` addition).

## FILE: `sources/base-system/openssh-portable/contrib/suse/rc.config.sshd`

- **Purpose:** Minimal legacy rc config toggle file with `START_SSHD="yes"`.
- **Important symbols/configuration:** Single variable `START_SSHD`.
- **Dependencies:** No direct code dependencies in this file; intended for SUSE rc configuration conventions.
- **Integration role:** Historical boot-time enablement knob for SSH daemon in older SuSE rc config workflows.
- **Risks:**
  - Potentially stale/unused in this tree: `rc.sshd` sources `/etc/sysconfig/ssh`, not `rc.config.sshd`.
  - Can confuse operators if both sysconfig styles coexist.
- **Study notes:** Treat as compatibility artifact unless another script explicitly reads it.

## FILE: `sources/base-system/openssh-portable/contrib/suse/rc.sshd`

- **Purpose:** SysV init script for managing `sshd` (`start/stop/restart/reload/status/probe`) on SUSE.
- **Important symbols/configuration:**
  - `SSHD_BIN=/usr/sbin/sshd`, `SSHD_SYSCONFIG=/etc/sysconfig/ssh`, `SSHD_PIDFILE=/var/run/sshd.init.pid`.
  - Sources `/etc/rc.status` and uses SUSE helpers: `startproc`, `killproc`, `checkproc`, `rc_status`, `rc_exit`.
  - Uses `SSHD_OPTS` from sysconfig; injects runtime `-o "PidFile=$SSHD_PIDFILE"`.
  - `start)` runs `ssh-keygen -A` before daemon startup.
- **Dependencies:**
  - Requires SUSE rc framework (`/etc/rc.status` and helper binaries/functions).
  - Requires readable `/etc/sysconfig/ssh`.
- **Integration role:** Operational service wrapper matching package install (`/etc/init.d/sshd`) and init runlevels declared in LSB header.
- **Risks:**
  - PID file override (`sshd.init.pid`) differs from common upstream defaults; mismatches can affect external tooling expectations.
  - Key generation at each start path (idempotent but startup-coupled).
  - SysV-only model; not aligned with modern `systemd` service management.
- **Study notes:** Behavior and status codes are SUSE-init semantics, not generic upstream OpenSSH daemon semantics.

## FILE: `sources/base-system/openssh-portable/contrib/suse/sysconfig.ssh`

- **Purpose:** SUSE sysconfig file for SSH server runtime options.
- **Important symbols/configuration:** `SSHD_OPTS=""` (free-form extra flags passed by init script).
- **Dependencies:** Consumed by `contrib/suse/rc.sshd` via `. /etc/sysconfig/ssh`.
- **Integration role:** Operator-facing config injection point without editing init script.
- **Risks:**
  - Unvalidated raw option string; malformed flags can prevent daemon start.
  - Option conflicts with `sshd_config` can create hard-to-debug precedence issues.
- **Study notes:** This is the only explicit tunable consumed directly by `rc.sshd` in this SUSE contrib set.

