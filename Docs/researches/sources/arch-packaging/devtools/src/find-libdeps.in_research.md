# Research: sources/arch-packaging/devtools/src/find-libdeps.in

## Purpose
ELF shared-library relationship extractor used in two modes (`find-libdeps` and `find-libprovides`) depending on script name.

## Important Symbols / Config
- Mode detection via script basename suffix (`deps` vs `provides`).
- Optional `--ignore-internal` suppresses unversioned internal `.so` references.
- Accepts either package archive or extracted package directory.
- For each ELF file:
  - reads class (`ELF32`/`ELF64`) as `soarch`.
  - parses DT_NEEDED (deps) or SONAME/provided filename (provides).
  - emits normalized tokens like `libfoo.so=1-64` with de-duplication.

## Dependencies
`lib/common.sh`, `bsdtar`, `readelf`, `find`, shell extended globs.

## Integration Role
Core utility feeding SONAME analysis workflows (`checkpkg`, repository link checks, dependency QA).

## Risks
- Filename-to-SONAME heuristics may miss unusual binaries.
- Non-ELF or stripped metadata cases are skipped silently.

## Study Notes
The script is intentionally dual-purpose to keep dependency/provide parsing logic identical across both command entrypoints.
