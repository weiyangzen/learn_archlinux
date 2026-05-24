# Research: sources/base-system/sudo/docs/visudo.mdoc.in

Source group: `group-008244-1343010fabfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/docs/visudo.mdoc.in`

### Purpose
Manpage source (`mdoc`) for `visudo`, documenting safe editing and validation of `sudoers`. It defines operator-facing behavior, security caveats, CLI options, environment interaction, diagnostics, and plugin override arguments.

### Important symbols / configuration surface
- Template tokens expanded at build/install time:
  - `@mansectsu@`, `@mansectform@`, `@PACKAGE_VERSION@`
  - `@editor@`, `@env_editor@`
  - `@sysconfdir@`, `@sudoers_plugin@`
- Core behavior documented:
  - File locking to avoid concurrent edits.
  - Parse/validate before install.
  - Error recovery prompt: `e` (re-edit), `x` (discard), `Q` (save anyway, dangerous).
- Key runtime controls:
  - `editor` and `env_editor` sudoers settings.
  - Env vars: `SUDO_EDITOR`, `VISUAL`, `EDITOR`.
  - CLI flags: `-c`, `-f`, `-I`, `-O`, `-P`, `-q`, `-s`, `-V`.
- Plugin argument overrides (via `sudo.conf` plugin line):
  - `sudoers_file=...`, `sudoers_uid=...`, `sudoers_gid=...`, `sudoers_mode=...`.

### Dependencies
- Depends on `sudoers` policy grammar and parser behavior.
- Tied to `sudo.conf` plugin configuration semantics.
- References and aligns with other manpages: `sudo`, `sudoers`, `sudo.conf`, `vipw`, `vi`.
- Build system must substitute `@...@` placeholders correctly.

### Integration role
- Serves as authoritative user/admin contract for `visudo` behavior.
- Bridges compile-time defaults (`--with-editor`, `--with-env-editor`) to runtime expectations.
- Documents how include handling and strict alias checks map to parser/runtime behavior.
- Supports packaging/distribution consistency via shared templated paths/sections.

### Risks / sharp edges
- `env_editor` can enable command execution as root if unsafe editors/shell escapes are allowed.
- `Q` after syntax error can install broken policy (and `sudo` will fail similarly).
- Strict mode (`-s`) can escalate warnings (undefined/cyclic aliases) to hard errors.
- Potential confusion around include editing rules (`@include`/`#include` vs `@includedir`/`#includedir`).
- If docs drift from implementation, admins may misconfigure ownership/perms or plugin overrides.

### Study notes
- This is documentation, not executable logic, but it encodes expected behavior and security posture.
- Track it alongside:
  - `visudo` option parsing/validation code,
  - `sudoers` include and alias resolution logic,
  - `sudo.conf` plugin argument handling.
- Good verification targets:
  - `-c/-q/-s` exit codes and messages,
  - owner/perms enforcement defaults when `-f` is omitted,
  - behavior of environment editor selection with `env_reset` + `env_keep`.

