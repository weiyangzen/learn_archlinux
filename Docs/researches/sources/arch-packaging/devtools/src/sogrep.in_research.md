# Research: sources/arch-packaging/devtools/src/sogrep.in

## Purpose
Searches repository link databases (`*.links.tar.gz`) to find packages linked against a target shared library name.

## Important Symbols / Config
- Cache root: `SOCACHE_DIR` (default `${XDG_CACHE_HOME:-~/.cache}/sogrep`).
- Mirror selection:
  - `SOLINKS_MIRROR` override
  - repo server from `pacman-conf`
  - fallback `https://geo.mirror.pkgbuild.com`
- `recache()`: downloads/updates per-repo links dbs for supported arches.
- `is_outdated_cache()`: triggers refresh when db missing or older than one day.
- `search()`: extracts db tar to workdir, `grep -rZ` for library token, formats package output (verbose includes matched symbol line).
- Option parser from makepkg `parseopts` (`-v`, `-r`, `-h`).

## Dependencies
`lib/common.sh`, `lib/valid-repos.sh`, makepkg parse/util libs, `curl`, `pacman-conf`, `bsdtar`, `grep`, `sort`.

## Integration Role
Repository-level reverse dependency lookup tool, useful for SONAME bump impact assessment.

## Risks
- Search uses regex-capable `grep` input; unescaped patterns may broaden matches.
- Cache extraction/grep per run can be expensive for many repos.

## Study Notes
Designed around lightweight cached metadata, avoiding full package downloads for reverse-link discovery.
