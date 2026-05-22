# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/MANIFEST.in

## Purpose
Controls what extra files are included in source distributions for the Python bindings.

## Important Symbols / Config
- `include btrfsutilpy.h`
- `include version.py`

## Dependencies
- `version.py` is generated from `version.py.in` during configure/build stages.
- `btrfsutilpy.h` is the central C header shared by extension translation units.

## Integration Role
Ensures sdists have enough source context to compile and expose the extension API without missing header/version metadata.

## Risks
- Missing generated `version.py` in sdist packaging would break install/version resolution in `setup.py`.

## Study Notes
- Minimal manifest is intentional because most files are included by setuptools defaults plus extension `sources` in `setup.py`.
