# Research: sources/base-system/attr/include/Makemodule.am

## Purpose
Automake fragment that defines attr public/private header handling. It registers headers for build-time distribution and installs a subset into `$(pkgincludedir)` after token substitution.

## Important Symbols / Config
- `noinst_HEADERS`: tracks six include headers as build artifacts but not direct install targets.
- `SUBST_INSTALL_HEADER`: shell macro that:
  - strips directory from source path,
  - rewrites `EXPORT` to `extern` via `sed`,
  - installs transformed temp header to target include dir,
  - cleans temp file.
- Install targets:
  - `install-attributes_h`
  - `install-error_context_h`
  - `install-libattr_h`
  - `install-data-local` aggregates the three.
- `uninstall-local` removes only those three installed headers.

## Dependencies
- Automake variables/tools: `$(SED)`, `$(MKDIR_P)`, `$(INSTALL_HEADER)`, `$(RM)`, `$(DESTDIR)`, `$(pkgincludedir)`.
- Source headers in `include/`.

## Integration Role
Bridges internal symbol annotation (`EXPORT`) and consumer-facing headers. It ensures downstream users receive portable declarations (`extern`) without requiring project-specific macro definitions.

## Risks
- Token substitution is text-based; unexpected `EXPORT` occurrences could be rewritten unintentionally.
- Only three headers are installed; consumers needing `misc.h`, `nls.h`, or `walk_tree.h` may rely on transitive inclusion assumptions.
- Temp file naming (`include/<file>.t`) can conflict under unusual concurrent install workflows.

## Study Notes
- Build system deliberately separates API headers (`attributes.h`, `error_context.h`, `libattr.h`) from utility/internal headers.
- `install-data-local` indicates custom install logic beyond default automake header install paths.
