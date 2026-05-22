# Research: `sources/arch-packaging/devtools/doc/man/lddd.1.asciidoc`

## Purpose
- Scans '$PATH', '/lib', '/usr/lib', '/usr/local/lib' and '/etc/ld.so.conf.d/*.conf' directories for ELF files with references to missing shared libraries, and suggests which packages might need to be rebuilt.

## Important Symbols/Config
- Command identity: `lddd - Find broken library links on your system`
- Invocation pattern: `lddd`
- Hardcoded/mentioned paths: `/etc/ld.so.conf.d/*.conf`, `/lib`, `/usr/lib`, `/usr/local/lib`
- Environment/config symbols: `PATH`

## Dependencies
- Related tools/manpages: `ldd(1)`
- See-also links: `ldd(1)`

## Integration Role
- Documents package QA/introspection utilities that validate ABI, reproducibility, or runtime link correctness.

## Risks
- Manpage/source drift can mislead operators if implementation behavior changes without doc updates.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/lddd.1.asciidoc` | size `470` bytes | type `text/asciidoc`.
