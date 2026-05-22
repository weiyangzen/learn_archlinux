# Research: sources/base-system/bash/RBASH

## Purpose
Documents restricted-shell (`rbash`) behavior and its limitations, describing what operations are blocked and where restrictions do not apply.

## Important Symbols and Config
- Restricted mode entry: invocation name `rbash`, or options `--restricted` / `-r`.
- Core restrictions include prohibiting:
  - `cd`,
  - mutating `SHELL`, `PATH`, `HISTFILE`, `ENV`, `BASH_ENV`,
  - command names or selected builtin filename args containing `/`,
  - output redirections (`>`, `>|`, `<>`, `>&`, `&>`, `>>`),
  - `exec`, privileged `enable` operations, `command -p`, and disabling restricted mode.
- Restriction enforcement point: after startup files.
- Critical caveat: when `rbash` executes a shell script, restrictions are disabled in the spawned shell.

## Dependencies
- Depends on invocation path/flags and startup environment design (`PATH`, working directory, exported variables).
- Security posture depends heavily on external system controls, not just shell flags.

## Integration Role
- Baseline reference for legacy restricted-shell setups and controlled command environments.
- Useful for understanding what rbash can and cannot enforce by itself.

## Risks
- Document explicitly warns restricted shell is only one component; alone it is insufficient for robust isolation.
- Script execution caveat can bypass expected restrictions if policy is not layered.
- Modern alternatives (jails/zones/containers) are recommended for stronger isolation.

## Study Notes
- If used operationally, pair with strict command curation, non-writable directories, environment scrubbing, and script execution controls.
- Treat `rbash` as policy friction, not a security boundary.
