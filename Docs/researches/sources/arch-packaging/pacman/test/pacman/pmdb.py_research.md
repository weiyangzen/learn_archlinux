# Research: sources/arch-packaging/pacman/test/pacman/pmdb.py

## Purpose
Database model/serializer for pactest local and sync pacman databases.

## Important symbols/config
- Helpers:
  - `_getsection(fd)`: parse blank-line-delimited metadata sections.
  - `make_section(data, title, values)`: emit `%SECTION%` blocks.
- `pmdb` fields:
  - `treename`, `root`, `pkgs`, `option`, `syncdir`
  - local DB mode: directory-based entries in `var/lib/pacman/local`
  - sync DB mode: compressed `.db` archive in `var/lib/pacman/sync`
- Key methods:
  - `getverify()`: infers `SigLevel` (`Required`/`Optional`/`Never`) from treename substring.
  - `db_read(name)`: parses local DB `desc` and `files` entries into `pmpkg` object cache.
  - `db_write(pkg)`: emits serialized entry maps with local/sync field differences.
  - `generate()`: writes local entry dirs and/or builds sync tar.gz DB, then copies to served repo path.

## Dependencies
- Internal: `pmpkg`, `tap`, `util`.
- Standard: `tarfile`, `shutil`, `io.BytesIO`, `os`.

## Integration role
- Core persistence bridge between in-memory package definitions and on-disk ALPM DB formats used by pacman binary during tests.

## Risks
- Parsing assumes package directory naming split by final two `-` components; malformed names can break reads.
- Contains TODOs around libalpm DB-dir requirement and repo-copy behavior, indicating technical debt.
- Sparse validation for unexpected section content.

## Study notes
- Local and sync paths intentionally differ to mimic real pacman DB behavior while keeping fixture generation scriptable.
