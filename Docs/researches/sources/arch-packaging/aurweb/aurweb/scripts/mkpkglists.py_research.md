# Research: sources/arch-packaging/aurweb/aurweb/scripts/mkpkglists.py

## Purpose
Builds and refreshes AUR package archive outputs (`packages.gz`, JSON metadata, pkgbase/user lists) plus SHA256 sidecar files.

## Important symbols/config
- `TYPE_MAP`: maps dependency/relation type names to RPC-style field names.
- Extended-data pipeline:
  - `get_extended_fields()` unions dependency/relation/group/license/keyword/comaintainer subqueries.
  - `get_extended_dict(query)` groups by package ID.
  - `EXTENDED_FIELD_HANDLERS = {"--extended": get_extended_fields}`.
- `as_dict(package)`: serializes base RPC metadata structure.
- `_main()` config-driven output names:
  - `[mkpkglists] archivedir`, `packagesfile`, `packagesmetafile`, `packagesmetaextfile`, `pkgbasefile`, `userfile`
  - `[options] snapshot_uri`
- Uses temp files (`*.tmp`) then `shutil.move` for atomic replacement intent.

## Dependencies
- External: `orjson`, SQLAlchemy ORM/literals.
- Internal: `aurweb.config`, `aur_logging`, `db`, `filters`, `models`, `util`, `Benchmark`, model classes.
- Standard: `gzip`, `hashlib`, `io`, `os`, `shutil`, `sys`.

## Integration role
- Data publication job for AUR search/index consumers and downloadable package datasets.

## Risks
- Extended mode triggered only by `sys.argv[1]`; no robust arg parser, so extra args/order are brittle.
- Entire package query loaded with `query.all()`; high memory use on very large datasets.
- `logger.warning` indicates deprecation, signaling future replacement risk.

## Study notes
- Writes JSON arrays by streaming object lines with explicit commas/suffix handling.
- Calculates SHA256 on temp source before moving into destination path.
