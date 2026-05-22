# Research: `sources/arch-packaging/aurweb/docker/scripts/run-smartgit.sh`

## Purpose
Runs Git Smart HTTP backend through uWSGI CGI over a Unix socket for internal service integration.

## Important symbols and config
- Socket and permissions:
  - `--socket /var/run/smartgit/smartgit.sock`
  - `--uid root`
  - `--gid http`
  - `--chmod-socket=666`
- CGI execution:
  - `--plugins cgi`
  - `--cgi /usr/lib/git-core/git-http-backend`

## Dependencies
- External command: `uwsgi`.
- uWSGI CGI plugin.
- Git HTTP backend binary path.
- Writable socket directory `/var/run/smartgit`.

## Integration role
- Provides internal Git HTTP transport endpoint likely proxied by nginx or consumed by aurweb/git features.
- Unix socket model suggests local inter-process routing rather than direct public bind.

## Risks
- World-writable socket mode `666` broadens local access surface; container/user boundary assumptions matter.
- Running as `root` can elevate impact of CGI/backend vulnerabilities.

## Study notes
- Designed for compatibility and ease of inter-service connection at cost of stricter least-privilege posture.
