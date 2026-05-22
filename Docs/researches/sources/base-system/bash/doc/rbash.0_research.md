# Research: sources/base-system/bash/doc/rbash.0

## Purpose
`rbash.0` is a preformatted manpage output describing restricted Bash behavior (`rbash`) and its enforced limitations.

## Important symbols/config
- Manpage identity: `RBASH(1)`, references `bash(1)`.
- Restricted mode activation:
- Invocation name `rbash` or `-r` option.
- Explicit disallowed operations include:
- `cd`; altering `SHELL`, `PATH`, `HISTFILE`, `ENV`, `BASH_ENV`.
- Command/file names containing `/` in key contexts (`.`, `history`, `hash -p`).
- Output redirections (`>`, `>|`, `<>`, `>&`, `&>`, `>>`).
- `exec`, certain `enable` operations, `command -p`, and disabling restricted mode.
- Startup nuance: restrictions applied after startup files are read.
- Execution nuance: when executing a shell script, spawned shell restrictions are turned off.

## Dependencies
- Content dependency on Bash runtime semantics (version noted as `Bash-5.2`, date `2021 November 22`).
- Generated/presented for man consumer tools.

## Integration role
- User-facing operational/security guidance for restricted shell usage.
- Complements source man macro file (`rbash.1`) and PDF rendering (`rbash.pdf`).

## Risks
- Security misconception risk: restricted shell is policy-limiting, not a hardened sandbox.
- The “restrictions dropped for shell scripts” behavior can surprise administrators.
- Preformatted overstrike text is harder to edit/maintain than macro source.

## Study notes
- For reliable deployment controls, combine `rbash` with OS-level confinement (permissions, containers, seccomp/AppArmor, etc.).
- Prefer editing `rbash.1`; treat `.0` as generated/consumption format.
