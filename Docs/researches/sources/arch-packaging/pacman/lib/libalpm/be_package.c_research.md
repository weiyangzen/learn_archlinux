# Research: sources/arch-packaging/pacman/lib/libalpm/be_package.c

## Purpose
Backend for package files (`*.pkg.tar.*`): loading metadata/file lists, validation (checksum/signature), and changelog streaming from archive.

## Important Symbols / Config
- `_alpm_pkg_load_internal`: archive scan, `.PKGINFO` parse, optional full filelist/mtree extraction.
- `parse_descfile`: key-value parser for package metadata fields.
- `_alpm_pkg_validate_internal`: checksum/signature checks based on siglevel and available metadata/signatures.
- `alpm_pkg_load`: public loader wrapper with key import flow and validation.
- `build_filelist_from_mtree`: preferred low-cost filelist construction when `.MTREE` is present.
- `get_file_pkg_ops`: extends default package ops for changelog access via archive.

## Dependencies
- libarchive for package traversal and entry reads.
- Signature/keyring helpers (`_alpm_check_pgp_helper`, key extraction/import).
- Dependency parser (`alpm_dep_from_string`), filelist sorter, package metadata helpers.

## Integration Role
- Front door for turning package archives into in-memory `alpm_pkg_t` objects used by transaction logic.
- Security-critical bridge between downloaded files and installable package objects.

## Risks
- Metadata parser tolerates unknown keys with warnings; malformed key formatting can reduce data fidelity.
- Validation policy complexity (optional signatures, fallback checksums) can be misconfigured by callers.
- Mixed full/non-full load modes can surprise callers expecting filelists unconditionally.

## Study Notes
- Includes constrained detached signature file read limit (`MAX_SIGFILE_SIZE 16384`).
- Optimizes filelist derivation from `.MTREE` when available, otherwise falls back to expensive archive walk.
