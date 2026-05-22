# Research: sources/arch-packaging/pacman/scripts/libmakepkg/srcinfo.sh.in

## Purpose
Generates `.SRCINFO` content from PKGBUILD metadata for tooling/repository consumers.

## Important Symbols / Config
- Guard: `LIBMAKEPKG_SRCINFO_SH`
- Imports: `util/pkgbuild.sh`, `util/schema.sh`
- Output helpers: `srcinfo_open_section`, `srcinfo_separate_section`, `srcinfo_write_attr`
- Extraction helper: `pkgbuild_extract_to_srcinfo`
- Section writers: `srcinfo_write_global`, `srcinfo_write_package`, `srcinfo_write_section_details`
- Final API: `write_srcinfo_header`, `write_srcinfo_content`, `write_srcinfo`
- Notable behaviors:
  - Normalizes whitespace in attribute values with temporary `extglob` enablement.
  - Emits per-arch multivalue attributes except special-case `arch=any`.
  - Header timestamp derives from `SOURCE_DATE_EPOCH` for reproducible metadata.

## Dependencies
- Depends on schema arrays (`known_hash_algos`, etc.) and PKGBUILD accessor API (`get_pkgbuild_attribute`).
- Uses `date --date="@$SOURCE_DATE_EPOCH" -u` from coreutils.

## Integration Role
Canonical serializer between PKGBUILD runtime structures and static `.SRCINFO` representation used by ecosystem services (e.g., package indexing workflows).

## Risks
- Correctness depends on completeness/accuracy of schema lists and PKGBUILD accessor semantics.
- `eval "$shellopts"` restore pattern is safe in expected flow but can be brittle if shell option capture is altered.

## Study Notes
- This file is the densest logic in the manifest and encodes several policy choices (field inclusion, arch handling, normalization).
