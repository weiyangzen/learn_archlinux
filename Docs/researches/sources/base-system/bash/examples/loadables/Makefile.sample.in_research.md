# Research: sources/base-system/bash/examples/loadables/Makefile.sample.in

## Purpose
Tiny example makefile showing how to build a single custom loadable (`example`) using the installed `Makefile.inc`.

## Important Symbols/Config
- Imports `$(DESTDIR)$(loadablesdir)/Makefile.inc`.
- Demonstrates shared object target pattern: `example: example.o` then `$(SHOBJ_LD) ...`.

## Dependencies
- Requires prior installation of loadables development files (`Makefile.inc`, headers).

## Integration Role
Documentation-by-example for third-party builtin authors.

## Risks
- Hardcoded target naming is instructional only; easy for users to forget to update.
- Assumes install paths and include fragment are reachable in local environment.

## Study Notes
Use as baseline skeleton; adapt only target names and module source list.
