# Research: `sources/arch-packaging/devtools/doc/man/sogrep.1.asciidoc`

## Purpose
- Check the soname links database for Arch Linux repositories containing packages linked to a given shared library.

## Important Symbols/Config
- Command identity: `sogrep - Find shared library links in an Arch Linux repository`
- Invocation pattern: `sogrep [options] repo libname`
- Key flags/subcommands: `-v, --verbose`, `-r, --refresh`, `-h, --help`
- Environment/config symbols: `HOME`, `SOCACHE_DIR`, `SOLINKS_MIRROR`, `XDG_CACHE_HOME`

## Dependencies
- Related tools/manpages: not explicitly enumerated in this source.

## Integration Role
- Documents package QA/introspection utilities that validate ABI, reproducibility, or runtime link correctness.

## Risks
- Manpage/source drift can mislead operators if implementation behavior changes without doc updates.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/sogrep.1.asciidoc` | size `1290` bytes | type `text/asciidoc`.
