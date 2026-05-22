# Research: sources/arch-packaging/aurweb/conf/cgitrc.proto

## Purpose
Template cgit configuration for serving AUR Git repository browsing and clone endpoints under `/cgit/`.

## Important Symbols and Config
- `virtual-root=/cgit/`: URL prefix for cgit routes.
- `clone-prefix=https://aur.archlinux.org`: advertised clone origin.
- UI/static refs: `favicon`, `css`, `header`, `footer` point to aurweb-hosted assets.
- Cache controls: `cache-root`, `cache-size`, and TTL keys (`cache-dynamic-ttl`, `cache-repo-ttl`, etc.).
- Repository declaration:
  - `repo.url=aur.git`
  - `repo.path=/srv/http/aurweb/aur.git`
  - `repo.desc=AUR Package Repositories`
- Content limits: `max-repodesc-length=50`, `max-blob-size=2048`, `max-stats=year`.

## Dependencies
- `cgit` runtime.
- Filesystem paths for repository and HTML partials under `/srv/http/aurweb/...`.
- Writable cache path `/var/cache/cgit`.
- AUR web static assets (`/images/favicon.ico`, `/css/cgit.css`).

## Integration Role
Bridges aurweb’s Git backend to a read-oriented web frontend; linked by URIs in aurweb defaults (`source_file_uri`, `log_uri`, `commit_uri`, `snapshot_uri`) that assume `/cgit/aur.git/...` routes.

## Risks
- Hardcoded absolute paths can break in nonstandard deployments.
- `enable-http-clone=1` exposes anonymous clone over HTTPS; expected for AUR, but still broad exposure.
- Tight `max-blob-size` may truncate large file browsing views.
- Cache TTL mis-tuning can serve stale repo metadata.

## Study Notes
- Treat this as a production-oriented proto with explicit branding and cache policy.
- Verify consistency with aurweb `options.*_uri` entries whenever cgit mount path changes.
