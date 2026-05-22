# Research: sources/base-system/bash/examples/loadables/perl/README

## Purpose
Short context note for the Perl-in-Bash loadable example. It explicitly frames the feature as proof-of-concept rather than production functionality.

## Important Symbols / Config
- No code symbols.
- Mentions potential need for extra linker options: `-rpath /path/to/perl/CORE` and `-lperl` when compiling Bash.

## Dependencies
- Assumes Bash built with loadable builtin support.
- Assumes Perl core shared library and headers are installed in discoverable locations.

## Integration Role
Acts as operational guidance for the adjacent Makefile and C files by warning that successful module build/load may require host-specific linker configuration.

## Risks
- Guidance is intentionally minimal and non-portable (`/path/to/perl/CORE` placeholder).
- Could mislead users into expecting full Bash/Perl integration; text states no Bash internals are exposed.

## Study Notes
- This file is an important expectation-setting artifact: the example demonstrates embedding mechanics, not a rich scripting bridge.
