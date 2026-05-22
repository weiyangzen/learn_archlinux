# Research: sources/base-system/attr/tools/Makemodule.am

## Purpose
Automake fragment that wires CLI tool targets for the `attr` package into the build. It centralizes linker inputs and declares the three binaries produced from the `tools/` directory.

## Important Symbols / Config
- `tools_ldadd`: shared linker flags for all three tools; expands to `$(LDADD) libattr.la libmisc.la $(LTLIBINTL)`.
- `bin_PROGRAMS += attr`, `getfattr`, `setfattr`: appends three installable executables.
- `<tool>_SOURCES`: maps each binary to one C source file.
- `<tool>_LDADD`: applies the common link dependency set.

## Dependencies
- Build-time Automake variables/macros (`bin_PROGRAMS`, `LDADD`, per-target `_SOURCES`/`_LDADD`).
- Internal libraries: `libattr.la` (attribute APIs), `libmisc.la` (shared utility helpers).
- `$(LTLIBINTL)` for gettext/i18n linkage.

## Integration Role
This file is the glue between source files (`tools/attr.c`, `tools/getfattr.c`, `tools/setfattr.c`) and the final binaries installed by the package build. It ensures all tools get the same baseline libraries and message catalog linkage.

## Risks
- If `tools_ldadd` diverges from actual symbol usage, link failures can appear in one or more tools.
- Per-tool single-source mapping means any future source split must also update this file; otherwise compile units are silently omitted.
- Because it appends to `bin_PROGRAMS`, ordering/duplication issues can occur if other make fragments also manipulate the same list inconsistently.

## Study Notes
- Useful entry point for understanding tool surface area: exactly three executables are defined here.
- Shared `_LDADD` indicates a deliberate design to keep helper logic in common libraries rather than duplicated in tool C files.
