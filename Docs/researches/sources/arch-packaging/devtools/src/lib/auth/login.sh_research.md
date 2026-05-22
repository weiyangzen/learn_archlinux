# Research: sources/arch-packaging/devtools/src/lib/auth/login.sh

## Purpose
Implements interactive login flow for `pkgctl auth login` against the configured GitLab host. It gathers a personal access token from terminal input, validates it through the GitLab API, and persists auth-related configuration.

## Important Symbols And Config
- Include guard: `DEVTOOLS_INCLUDE_AUTH_LOGIN_SH` prevents duplicate sourcing.
- Library root: `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- Imported modules:
  - `lib/common.sh` (messaging, `die`, formatting variables like `BOLD`, `GREEN`, `ALL_OFF`).
  - `lib/config.sh` (configuration persistence via `save_devtools_config`).
  - `lib/api/gitlab.sh` (`gitlab_api_get_user`, token/host variables).
- Public functions:
  - `pkgctl_auth_login_usage`: prints CLI help.
  - `pkgctl_auth_login`: parses flags and executes login.
- Parsed flags:
  - `-h|--help`
  - `-g|--gen-access-token` (opens GitLab PAT page via `xdg-open`).
- Runtime variables:
  - `GITLAB_HOST` used to build PAT URL.
  - `GITLAB_TOKEN` set from user-entered token before API verification.

## Dependencies
- Bash runtime compatible with the project’s `#!/hint/bash` shebang conventions.
- GitLab API helper function `gitlab_api_get_user` must return username on success and error text on failure.
- Desktop opener `xdg-open` is optional and errors are silenced (`2>/dev/null`).
- Writable config destination required for `save_devtools_config` to persist credentials/settings.

## Integration Role
This file is the authentication entrypoint for interactive setup. It bridges CLI UX (usage, prompts, help) and backend validation/persistence through shared devtools libraries. `status.sh` later consumes the same auth state to verify and display login status.

## Risks
- Plaintext token storage is supported; security posture depends on filesystem permissions unless env/vault flow is used.
- Typo in local variable name `GEN_ACESS_TOKEN` (missing “C”) is internally consistent, but increases maintenance risk.
- `set -e` can terminate on unexpected non-zero statuses from sourced helpers if not carefully handled.
- `xdg-open` is best-effort only; headless environments may not open browser despite flag use.

## Study Notes
- Option parser intentionally does not accept positional args; unknown input fails fast via `die`.
- Token prompt uses `read -s` to suppress echo and avoids accidental terminal leakage.
- Validation call `gitlab_api_get_user` is the gatekeeper before `save_devtools_config` is executed.
- Help text documents minimum required scopes: `api`, `write_repository`.
