# Research: `schema.sh.in`

## Purpose
Declares canonical groups of PKGBUILD variable names (arrays/strings/arch-specific/overrides) and known checksum algorithms.

## Important Symbols / Config
- `known_hash_algos=({ck,md5,sha{1,224,256,384,512},b2})`.
- `pkgbuild_schema_arrays`: standard array attrs plus `${known_hash_algos[@]/%/sums}`.
- `pkgbuild_schema_strings`: scalar attrs (`pkgver`, `pkgrel`, `pkgdesc`, etc.).
- `pkgbuild_schema_arch_arrays`: attrs valid in `_<arch>` form.
- `pkgbuild_schema_package_overrides`: attrs allowed in split `package_*` functions.
- All schema arrays are marked readonly.

## Dependencies
- Sources `util/util.sh` (module-level dependency; no direct function usage in this file body).

## Integration Role
Shared schema definition used by PKGBUILD parsing/validation/extraction logic to determine allowed attribute classes and iteration targets.

## Risks
- Schema drift risk: missing new PKGBUILD attributes here can break extraction/validation coverage.
- Readonly declarations prevent runtime adjustment; changes must be made at source level.

## Study Notes
- Hash schema is generated programmatically from `known_hash_algos`, reducing duplication.
