# Research: sources/arch-packaging/aurweb/conf/config.defaults

## Purpose
Authoritative default configuration baseline for aurweb services (web app, FastAPI components, git serving/update hooks, notifications, maintenance, caching, auth/SSO, tracing, and archive jobs).

## Important Symbols and Config
- `[database]`: backend and connection defaults (`mysql`, socket path, DB/user names).
- `[options]`: core behavioral controls (username/password limits, cookie/login timeouts, file size limits, maintenance mode, rendering command, localization path, cache mode, bcrypt rounds, comment size).
- Public URI patterns used by UI/API: `source_file_uri`, `log_uri`, `commit_uri`, `snapshot_uri`.
- `[ratelimit]`: request/window policy with optional forced cache path.
- `[notifications]`: email transport and sender/reply identity; plus GitLab error issue reporting (`error-project`, `error-token`).
- `[fingerprints]`: SSH host key fingerprints (Ed25519/ECDSA/RSA) shown/validated in auth workflows.
- `[auth]`: allowed SSH key types, username regex, git-serve command, SSH restrictions.
- `[sso]`, `[fastapi]`, `[serve]`, `[update]`, `[aurblup]`, `[mkpkglists]`, `[git-archive]`, `[devel]`, `[votereminder]`, `[cache]`, `[tracing]` define specialized subsystem defaults.

## Dependencies
- MySQL (or alternate backend where supported), optional Redis.
- System binaries: `aurweb-rendercomment`, `aurweb-notify`, `aurweb-git-serve`, `aurweb-git-update`, `git-shell`, `pkgctl`.
- Git repositories and archive directories under `/srv/http/aurweb`.
- SMTP/sendmail and optional GitLab API token/project integration.
- Optional OTLP collector endpoint for tracing.

## Integration Role
Acts as shared contract for all environments; `config.dev` inherits and overrides it. Runtime services, maintenance jobs, and API/UI components read this schema to keep behavior aligned across deployment units.

## Risks
- Sensitive placeholders (`error-token`, DB creds, SSO secrets) require secure override; defaults are not deploy-safe alone.
- Regex/policy changes (e.g., `username-regex`, `repo-regex`) can cause auth or package naming regressions.
- `cache = none` and high limits (`max_rpc_results`, search/dependency caps) can stress DB under load.
- Maintenance and auto-orphan/delete timers can trigger unintended lifecycle actions if misconfigured.

## Study Notes
- This file is effectively aurweb’s configuration reference and compatibility surface.
- Any new subsystem option should be added here first to preserve inheritance behavior for other env configs.
