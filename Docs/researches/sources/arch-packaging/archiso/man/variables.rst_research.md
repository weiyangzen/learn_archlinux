# Research: `sources/arch-packaging/archiso/man/variables.rst`

## Purpose
Defines reStructuredText substitution variables used by Archiso man pages, centralizing default values and shared path constants.

## Important Symbols / Config
- `|iso_application|` -> `*mkarchiso iso*`
- `|pacman_conf|` -> `*/etc/pacman.conf*`
- `|install_dir|` -> `*arch*`
- `|iso_label|` -> `*MKARCHISO*`
- `|iso_publisher|` -> `*mkarchiso*`
- `|out_dir|` -> `*./out*`
- `|work_dir|` -> `*./work*`
- `|profile_dir|` -> `/usr/share/archiso`
- Includes `version.rst` for version substitution.

## Dependencies
- Used directly by `mkarchiso.1.rst` and potentially other man-page sources sharing the same token names.
- Depends on sibling `version.rst` include at render time.

## Integration Role
- Acts as a doc-level single source of truth for defaults shown in CLI docs.
- Reduces repeated literals across man pages, improving consistency during package updates.

## Risks
- If defaults here diverge from runtime defaults in `mkarchiso`, docs become misleading.
- Missing/renamed substitution tokens can break man-page rendering or leave unresolved placeholders.
- Inclusion of `version.rst` introduces a build-time dependency that must exist in documentation packaging.

## Study Notes
- File is small but structurally important: it controls perceived defaults across the man documentation surface.
- Any release that changes default paths/labels should update this file and validate rendered output.
