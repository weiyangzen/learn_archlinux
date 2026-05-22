# Research: sources/base-system/attr/doc/Makemodule.am

## Purpose
Small Automake fragment that declares which documentation and licensing files from `doc/` are included in distribution payloads.

## Important Symbols/Config
- `dist_doc_DATA += doc/CHANGES doc/COPYING doc/COPYING.LGPL`
- `EXTRA_DIST += %D%/INSTALL`
- `%D%` token indicates path-relative substitution used by modular Automake include patterns.

## Dependencies
- Consumed by project build/distribution system (Automake) through higher-level `Makefile.am` inclusion.
- Depends on existence of referenced files under `doc/`.

## Integration Role
Controls packaging completeness for documentation/legal artifacts in generated source distributions and installable doc data sets. Ensures changelog and both license files are shipped as doc data, with `INSTALL` forced into extra distribution list.

## Risks
- If path tokens or include wiring are incorrect at higher levels, files may be omitted from release tarballs.
- Distinction between `dist_doc_DATA` and `EXTRA_DIST` affects where files land and how they are installed; incorrect use can break downstream compliance expectations.
- Because this file is minimal, most behavior is implicit in parent build rules; maintainers can misread its impact without tracing inclusion chain.

## Study Notes
- Verify parent `Makefile.am` inclusion of this module when auditing release composition.
- Cross-check produced tarball contents to ensure `doc/CHANGES`, `doc/COPYING`, `doc/COPYING.LGPL`, and `doc/INSTALL` are present.
- Keep this file synchronized with any future documentation/license file renames.

