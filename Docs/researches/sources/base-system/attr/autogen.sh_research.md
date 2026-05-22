# Research: sources/base-system/attr/autogen.sh

## Purpose
Bootstraps autotools/gettext build system for developer checkouts before running `./configure`.

## Important Symbols / Config
- Shebang/options: `#!/bin/sh -ex`.
  - `-e` aborts on first failing command.
  - `-x` traces executed commands.
- Command sequence:
  1. `po/update-potfiles`
  2. `autopoint --force`
  3. `am_libdir=$(automake --print-libdir)`
  4. `cp "${am_libdir}/INSTALL" doc/`
  5. `exec autoreconf -f -i`

## Dependencies
- Requires shell tools: `autopoint`, `automake`, `autoreconf`, and script `po/update-potfiles`.
- Depends on writable `doc/` directory for copying `INSTALL` template.

## Integration Role
Standardizes bootstrap flow so generated files/macros/gettext assets are refreshed consistently before configuration.

## Risks
- Tool version mismatches can regenerate incompatible files.
- Forced `autopoint` may overwrite local gettext macro adjustments.
- Script assumes `po/update-potfiles` exists and is executable.

## Study Notes
- This is a maintainer/developer entrypoint, not usually needed for release tarballs that already ship generated configure assets.
- Copying `INSTALL` from automake library indicates upstream expects authoritative INSTALL text from automake.
