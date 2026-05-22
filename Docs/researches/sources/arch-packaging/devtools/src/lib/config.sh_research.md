# Research: sources/arch-packaging/devtools/src/lib/config.sh

## Purpose
Handles persisted devtools configuration, currently focused on GitLab token management.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_CONFIG_SH`.
- Paths:
  - `XDG_DEVTOOLS_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/devtools"`
  - `XDG_DEVTOOLS_GITLAB_CONFIG="${XDG_DEVTOOLS_DIR}/gitlab.conf"`
- Default exported config: `GITLAB_TOKEN=""`.
- `load_devtools_config`:
  - permission fixups (`700` dir, `600` config)
  - prefers `DEVTOOLS_GITLAB_TOKEN` env override
  - otherwise parses token from config file.
- `save_devtools_config`:
  - secure umask `0077`
  - writes `GITLAB_TOKEN="..."`.

## Dependencies
- External commands: `chmod`, `grep`, `cut`, `mkdir`, `printf`.

## Integration role
Shared configuration IO used by GitLab API/auth-related modules.

## Risks
- Parsing via `grep|cut` is format-sensitive and may fail for unusual quoting/spacing.
- Stores long-lived token in plaintext config file (permission-protected but still sensitive).

## Study notes
Environment override allows ephemeral token injection without mutating on-disk config.
