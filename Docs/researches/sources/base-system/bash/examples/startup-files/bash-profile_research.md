# Research: sources/base-system/bash/examples/startup-files/bash-profile

## Purpose
Sample login-shell profile (Chet Ramey variant) that defines user environment variables, prompt settings, editor/pager tools, mail/history handling, and then sources `~/.bashrc`.

## Important Symbols and Config
- Mail/history:
- `MAIL=~/mbox`, `MAILCHECK=30`
- `HISTFILE=~/.history/history.$HOSTNAME`
- PATH assembly across `PATH1`, `PATH2`, `PATH3` including hosttype-specific bin dirs and legacy system paths.
- Editor stack: `EDITOR`, `VISUAL`, `FCEDIT` all set to `/usr/local/bin/ce`.
- `SHELL=${SHELL:-${BASH:-/bin/bash}}`: shell fallback logic.
- Pager config: `PAGER=/usr/local/bin/less` and custom `LESS` prompt/options string.
- Identity/timezone: `LOGNAME=${USER-$(whoami)}`, `TZ=US/Eastern`.
- Bulk export of session variables, prompt definitions `PS1`/`PS2`, and `umask 022`.
- Conditional `stty intr ^c` for `/unix` systems.
- Sources `~/.bashrc` if present.

## Dependencies
- External commands: `whoami`, optional `stty`.
- Depends on local programs existing at hardcoded paths (`ce`, `less`).
- Integration dependency: `~/.bashrc` for interactive refinements.

## Integration Role
Login-time environment bootstrapper for the lowercase startup-file track. It establishes global session variables and delegates aliases/functions to bashrc.

## Risks and Caveats
- Hardcoded tool and path locations are likely stale on modern Linux setups.
- `TZ=US/Eastern` forces timezone regardless of host config.
- PATH includes `.` and legacy directories, increasing security and maintenance risk.
- Exports many variables unconditionally; may conflict with system-wide policy.

## Study Notes
- Demonstrates dense, all-in-one profile style common in older Unix environments.
- Contrasts with `Bash_profile` by doing much more upfront environment configuration.
