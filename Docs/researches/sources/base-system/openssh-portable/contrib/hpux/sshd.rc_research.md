# Research: sources/base-system/openssh-portable/contrib/hpux/sshd.rc

Source group: `group-004279-2cabd24d887a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/contrib/hpux/README`
- **Purpose**: Operational guide for deploying HP-UX init integration files for OpenSSH (`sshd*`) and optional EGD entropy daemon (`egd*`).
- **Important symbols/config**: Documents expected tunables in config files and scripts: `WHAT_PATH`, `WHAT_PID`, `SSHD_ARGS`, `EGD_ARGS`, `EGD_LOG`.
- **Dependencies**: HP-UX SysV-style init layout (`/sbin/init.d`, `/sbin/rc1.d`, `/sbin/rc2.d`), writable `/etc/rc.config.d`, and for EGD a dedicated `egd` user/group plus `/etc/opt/egd`.
- **Integration role**: Defines install locations, permissions, and boot/shutdown symlink ordering (`K*` and `S*`) so services participate in runlevel transitions.
- **Risks**: Path assumptions are installation-specific; wrong `WHAT_PATH`/`WHAT_PID` breaks lifecycle actions. EGD account/dir setup is mandatory for daemon startup.
- **Study notes**: Confirms this contrib is legacy OS packaging glue, not core SSH behavior; useful for understanding historical service management patterns.

### `sources/base-system/openssh-portable/contrib/hpux/egd`
- **Purpose**: Default config file consumed by `egd.rc`.
- **Important symbols/config**: `EGD_START=1` enables service; `EGD_ARGS='/etc/opt/egd/entropy'` sets socket/path argument; `EGD_LOG=` allows override (falls back in script).
- **Dependencies**: Requires EGD runtime account/environment (`egd` user/group, `/etc/opt/egd` ownership/perms).
- **Integration role**: Decouples local policy from script logic; allows safe site-specific tuning without editing init script.
- **Risks**: Empty or incorrect `EGD_ARGS` can make daemon unusable; comments imply security-sensitive filesystem permissions that must be preserved.
- **Study notes**: Minimal variable surface suggests script-driven defaults are expected; config is intentionally sparse.

### `sources/base-system/openssh-portable/contrib/hpux/egd.rc`
- **Purpose**: HP-UX startup/shutdown controller for EGD (`egd.pl`) with checklist-compatible exit codes.
- **Important symbols/config**: `WHAT_PATH=/opt/perl/bin/egd.pl`, `WHAT_CONFIG=/etc/rc.config.d/egd`, `WHAT_LOG=/etc/opt/egd/egd.log`, runtime return accumulator `rval`, helper `set_return()`.
- **Dependencies**: Shell tools (`ps`, `awk`, `kill`, `su`, `nohup`), config file sourcing, executable EGD Perl script, `egd` account.
- **Integration role**: On `start`, sources config then `su egd -c "nohup ..."`; on `stop`, locates EGD-owned PID via `ps -fuegd` and signals it. Supports `start_msg`/`stop_msg` for HP-UX boot checklist UX.
- **Risks**: 
  - PID discovery by user scan may kill wrong process if multiple `egd` user processes exist.
  - Unquoted expansions (`$WHAT_CONFIG`, `$WHAT_PATH`, `$EGD_ARGS`) can misbehave with whitespace/special chars.
  - Uses `/opt` path though comments warn runstate mount timing; startup order must ensure required FS availability.
- **Study notes**: Uses “skip” (`rval=2`) semantics when disabled/missing binary, matching HP-UX init conventions rather than hard failure.

### `sources/base-system/openssh-portable/contrib/hpux/sshd`
- **Purpose**: Default rc config values for `sshd.rc`.
- **Important symbols/config**: `SSHD_START=1` gate; `SSHD_ARGS=` optional daemon flags.
- **Dependencies**: Consumed by `/etc/rc.config.d/sshd` when installed.
- **Integration role**: Site-level switch and argument injection point for OpenSSH daemon launch.
- **Risks**: Misconfigured `SSHD_ARGS` can prevent daemon start or weaken security if unsafe flags are added.
- **Study notes**: Simplicity indicates most operational behavior lives in `sshd.rc` and sshd defaults.

### `sources/base-system/openssh-portable/contrib/hpux/sshd.rc`
- **Purpose**: HP-UX init script for OpenSSH daemon lifecycle with checklist-style status handling.
- **Important symbols/config**: `WHAT_PATH=/opt/openssh/sbin/sshd`, `WHAT_PID=/var/run/sshd.pid`, `WHAT_CONFIG=/etc/rc.config.d/sshd`, `set_return()` error mapper.
- **Dependencies**: Executable sshd binary, readable PID file, rc config file, standard shell utilities.
- **Integration role**: `start` sources config and launches sshd if enabled; `stop` kills PID from `WHAT_PID`; emits `start_msg`/`stop_msg` for init framework.
- **Risks**:
  - `stop` assumes PID file exists and is valid; stale/missing PID causes failure or wrong-target signal.
  - Backtick `kill \`cat $WHAT_PID\`` and largely unquoted vars reduce robustness.
  - Startup correctness depends on `/opt` and `/var` availability at runlevel execution time.
- **Study notes**: This is a thin wrapper around daemon binary, relying on sshd’s own process/PID management; modern service hardening features (respawn, dependency graphing) are absent due to SysV-era model.

