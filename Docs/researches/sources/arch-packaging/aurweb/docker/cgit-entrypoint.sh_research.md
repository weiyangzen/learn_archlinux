# Research: sources/arch-packaging/aurweb/docker/cgit-entrypoint.sh

## Purpose
Initializes cgit runtime config for the aurweb container by templating `/etc/cgitrc` from a prototype and environment variables.

## Important Symbols / Config
- Creates data dir: `/var/data/cgit`.
- Source template: `conf/cgitrc.proto` copied to `/etc/cgitrc`.
- Key substitutions:
  - `clone-prefix=${CGIT_CLONE_PREFIX}`
  - `header=/aurweb/static/html/cgit/header.html`
  - `footer=/aurweb/static/html/cgit/footer.html`
  - `repo.path=/aurweb/aur.git`
  - `css=${CGIT_CSS}`

## Dependencies
- Requires `sed`, `cp`, and env vars `CGIT_CLONE_PREFIX`, `CGIT_CSS`.
- Expects aurweb static assets and bare git repo mounted at specified paths.

## Integration Role
Bridges cgit frontend display and clone URL generation to the Dockerized aurweb git service.

## Risks
- Unset/malformed env vars can produce invalid cgit config.
- Regex replacements assume template keys exist and match expected format.

## Study Notes
- Script is intentionally minimal and fully delegates cgit behavior to template + injected values.
