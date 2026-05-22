# meson.build Research

## Purpose
Defines Meson source list for building `libalpm`.

## Important Symbols And Config
- `libalpm_sources = files(...)` enumerates core modules and headers integrated in library build.
- Includes this manifest’s files (`conflict/db/deps/diskspace/dload/...`) plus related backends and sandbox/signing/sync/transaction/util files.

## Dependencies
- Meson build system and local file tree under `lib/libalpm`.

## Integration Role
- Build-time source-of-truth for libalpm compilation unit inclusion.

## Risks
- Missing entries or stale filenames break build or silently exclude functionality.

## Study Notes
- Confirms researched files are active build members, not archival leftovers.
