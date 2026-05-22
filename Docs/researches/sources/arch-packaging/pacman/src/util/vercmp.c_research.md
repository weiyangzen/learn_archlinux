# Research: sources/arch-packaging/pacman/src/util/vercmp.c

## Purpose
Implements `vercmp`, a small command-line utility that compares two package version strings using pacman/libalpm version comparison semantics.

## Important Symbols / Config
- Forward declaration: `int alpm_pkg_vercmp(const char *a, const char *b);`
  - Comment states this comes from `version.o` linked directly (avoids runtime library dependency for this utility).
- `usage(void)`: prints help/behavior text and output interpretation.
- `main(...)`:
  - `argc == 1` => usage + exit code `2`.
  - `-h/--help` => usage + exit code `0`.
  - wrong arg count => stderr error + `EXIT_FAILURE`.
  - valid case => print integer comparison result and exit success.

## Dependencies
- Standard C libraries: `stdlib.h`, `stdio.h`, `string.h`.
- Build/link dependency on pacman's internal version comparison object code (`alpm_pkg_vercmp`).
- Macro dependency: `PACKAGE_VERSION`.

## Integration Role
Serves as a standalone compatibility/reference tool for package version ordering decisions, matching behavior used by pacman itself.

## Risks
- Manual forward declaration can drift if function signature changes upstream.
- Minimal CLI validation; it assumes raw version strings and exposes only numeric ordering result.
- Linking strategy (direct object linkage) can be fragile if build graph reorganizes internal libalpm objects.

## Study Notes
- Program output is machine-friendly (`-1/0/1` style int), making it useful in scripts.
- Help flow distinguishes “no args” (exit 2) from explicit help (exit 0), which can matter for automation.
