# Research: sources/arch-packaging/packages/iproute2/LICENSES/0BSD.txt

## Purpose
Provides the Zero-Clause BSD-style license text used in this packaging subtree, granting broad rights to use, copy, modify, and distribute with an explicit warranty disclaimer.

## Important symbols/config
- License identifier implied by filename: `0BSD`.
- Copyright notice: `Copyright Arch Linux Contributors`.
- Core legal clauses:
  - Permission grant for any purpose, with or without fee.
  - Full "AS IS" disclaimer and liability exclusion.

## Dependencies
- Filesystem dependency: this file is a symlink to `sources/arch-packaging/packages/iproute2/LICENSE` (via `../LICENSE` from `LICENSES/`).
- Process dependency: compliance tooling may resolve by path name (`LICENSES/0BSD.txt`) rather than inode target, so symlink presence is operationally relevant.

## Integration role
- Acts as licensing evidence within the `iproute2` package source layout under `arch-packaging`.
- Supports distribution/legal review workflows that expect canonical license texts in a `LICENSES/` directory.

## Risks
- Symlink indirection can break if tree structure changes or if tooling does not follow links.
- If `../LICENSE` is edited without review, effective terms at this path change implicitly.
- Mixed-license repositories can be misinterpreted if scanners assume one license file applies globally.

## Study notes
- Size matches manifest (`646 bytes`) and target file size, confirming a direct mirror.
- Text is concise and permissive; obligations are minimal compared with copyleft licenses.
