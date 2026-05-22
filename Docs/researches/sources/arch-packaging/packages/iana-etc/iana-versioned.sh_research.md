# Research: sources/arch-packaging/packages/iana-etc/iana-versioned.sh

## Purpose
Operational helper script to fetch IANA XML registries and save date-stamped local copies for packaging mirror ingestion.

## Important Symbols / Config
- `URLS`: service names/ports XML and protocol numbers XML endpoints.
- `DEST=/srv/ftp/other/packages/iana-etc` target mirror directory.
- `curl="curl --silent --fail --location"` reusable command options.
- `do_update()`:
  - Reads HTTP `Last-Modified` header.
  - Converts date to `YYYYMMDD` via `date -f- +%Y%m%d`.
  - Builds `${name}-${date}.${ext}` and downloads only if absent.
- Iterates over all URLs after `cd "$DEST"`.

## Dependencies
- System tools: `bash`, `curl`, `sed`, `date`.
- Requires network reachability to `iana.org` and write access to `DEST`.

## Integration Role
Supports maintainers in producing immutable versioned source snapshots that `PKGBUILD` can pin for reproducible package builds.

## Risks
- GNU/BSD `date` flag differences (`-f-`) can reduce portability.
- Reliance on `Last-Modified` header; absent/changed header prevents updates.
- No checksum/signature verification during fetch phase.

## Study Notes
- Script intentionally avoids overwrite; each dated artifact is append-only for auditability.
