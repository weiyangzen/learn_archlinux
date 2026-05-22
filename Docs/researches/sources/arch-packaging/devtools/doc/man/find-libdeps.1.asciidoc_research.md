# Research: `sources/arch-packaging/devtools/doc/man/find-libdeps.1.asciidoc`

## Purpose
- Finds soname dependencies of a package and prints out a list in the following format '<soname>=<soversion>-<soarch>'.

## Important Symbols/Config
- Command identity: `find-libdeps - Find soname dependencies for a package`
- Invocation pattern: `find-libdeps [options]`
- Key flags/subcommands: `--ignore-internal`

## Dependencies
- Related tools/manpages: not explicitly enumerated in this source.

## Integration Role
- Documents package QA/introspection utilities that validate ABI, reproducibility, or runtime link correctness.

## Risks
- Manpage/source drift can mislead operators if implementation behavior changes without doc updates.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/find-libdeps.1.asciidoc` | size `387` bytes | type `text/asciidoc`.
