# Research: sources/arch-packaging/aurweb/test/setup.sh

## Purpose
Bootstraps sharness integration-test environment: temp config, helper scripts, sqlite seed data, SSH context, and a namespaced git fixture repository.

## Important Symbols / Config
- Path exports to key scripts: `GIT_AUTH`, `GIT_SERVE`, `GIT_UPDATE`, `MKPKGLISTS`, `AURBLUP`, etc.
- Writes local `config` with sections: `[database]`, `[options]`, `[notifications]`, `[auth]`, `[serve]`, `[update]`, `[aurblup]`, `[mkpkglists]`, `[tracing]`.
- Exports `AUR_CONFIG=config` for tests.
- Defines SSH key fixtures (`AUTH_KEYTYPE_*`, `AUTH_FINGERPRINT_*`) and SSH env (`SSH_CLIENT`, `SSH_CONNECTION`, `SSH_TTY`).
- Seeds sqlite records for users, SSH pubkeys, bans, blacklist, official providers.
- Constructs `aur.git` with namespaces (`foobar`, `foobar2`, `forbidden`) and corresponding PKGBUILD/.SRCINFO histories.

## Dependencies
- Shell utilities: `sqlite3`, `git`, `sed`, `cat`.
- Python entrypoint: `python -m aurweb.initdb --no-alembic`.
- Executable helper stubs (`sendmail.sh`, `git-shell.sh`).

## Integration Role
Mandatory fixture for `t11xx/t12xx/t13xx/t14xx` sharness suites; provides deterministic stateful backend to exercise auth/serve/update hooks.

## Risks
- Assumes availability of `sqlite3` and git features like namespaced refs.
- Embedded static SSH keys/test data can drift from validation rules if auth logic changes.
- Heavy mutable global setup may be brittle under parallel shell test execution.

## Study Notes
- `USE_ALPM_PARSER` env gate enables parser-mode split for update tests.
- Script intentionally mirrors realistic AUR operations (adoption, blacklist, official providers).
