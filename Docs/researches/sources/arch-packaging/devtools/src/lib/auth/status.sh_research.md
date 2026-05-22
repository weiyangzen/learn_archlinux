# Research: sources/arch-packaging/devtools/src/lib/auth/status.sh

## Purpose
Implements `pkgctl auth status`, validating current GitLab authentication and displaying login identity plus token visibility (masked by default).

## Important Symbols And Config
- Include guard: `DEVTOOLS_INCLUDE_AUTH_STATUS_SH`.
- Library root: `_DEVTOOLS_LIBRARY_DIR` defaults to `@pkgdatadir@`.
- Imported modules:
  - `lib/common.sh` (output helpers and formatting constants).
  - `lib/api/gitlab.sh` (auth token/host state and `gitlab_api_get_user`).
- Public functions:
  - `pkgctl_auth_status_usage`: prints command help.
  - `pkgctl_auth_status`: parses options and reports auth state.
- Parsed flags:
  - `-h|--help`
  - `-t|--show-token` (prints raw token).
- Runtime variables:
  - `GITLAB_HOST` printed as target auth host.
  - `GITLAB_TOKEN` shown or masked depending on `SHOW_TOKEN`.

## Dependencies
- GitLab API helper `gitlab_api_get_user` must perform token-backed identity lookup.
- Shared formatting/message functions from `common.sh` (`msg_success`, `die`, style vars).
- Relies on token source already set (config or environment) before invocation.

## Integration Role
Acts as post-login verifier in the auth workflow. It consumes state established by login/config and provides quick operational checks for scripts/users before package workflows requiring authenticated GitLab operations.

## Risks
- `--show-token` exposes full token in terminal/log capture contexts.
- `set -e` may cause abrupt exits if downstream helpers change error behavior.
- Command exits immediately on API lookup failure, so partial diagnostics depend on `gitlab_api_get_user` error messaging quality.

## Study Notes
- Default output masks token with fixed asterisks, balancing confirmation with secrecy.
- API check is authoritative: successful identity lookup determines “logged in” status.
- Unknown arguments are rejected through common `die` path, preserving strict CLI behavior.
