# Research: sources/base-system/bash/MANIFEST

## Purpose
Master distribution manifest describing the packaged Bash tree: directories, files, selected permissions, and file-type markers.

## Important Symbols / Config
- Entry format: `path <tab> type [source|mode]`.
- Type markers observed:
  - `d` directory
  - `f` regular distributed file
  - `F` generated/parser-critical entries (e.g., `y.tab.c`, `y.tab.h`, `parser-built`; comment says order is important)
  - `c` copy/link-style entry (e.g., `ChangeLog c CWRU/changelog`)
- Includes permission annotations for executable scripts/binaries (`755`) and read-only artifacts (`444`).
- Contains commented-out entries (`#...`) indicating historically excluded/optional files.

## Dependencies
- Reflects and coordinates contents across core source, libs, docs, i18n (`po`), support tooling, examples, and extensive tests.
- Must stay aligned with release/build scripts and install packaging logic.

## Integration Role
- Canonical inventory for what constitutes a Bash source release payload.
- Useful for auditing release completeness, provenance, and reproducibility.
- Shows subsystem boundaries and breadth (notably very large `tests/` surface).

## Risks
- Stale manifest can cause incomplete or inconsistent release archives.
- Special ordering and type semantics (`F`, `c`) can be mishandled by naive tooling.
- Commented entries may confuse automation if parsers do not handle comments correctly.

## Study Notes
- The manifest doubles as an architectural map of the Bash codebase.
- Test coverage appears intentionally first-class: hundreds of scripted tests and runners are enumerated explicitly.
