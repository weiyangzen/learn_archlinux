# Research: sources/base-system/bash/examples/loadables/README

## Purpose
Human guide to the sample loadable builtin suite, build expectations, and loading workflow (`enable -f`).

## Important Symbols/Config
- Explains reference-counting behavior of `enable` for multi-builtin shared objects.
- Points developers to `hello.c` and `template.c` patterns.
- Documents `Makefile.inc` intent for external development.

## Dependencies
- Conceptually depends on Bash dynamic loading support (`dlopen` family) and configured build outputs.

## Integration Role
Top-level orientation document for maintainers and users of `examples/loadables`.

## Risks
- Text can lag behind implementation details (e.g., newly added builtins/options).

## Study Notes
Use this file first to map file purpose before reading individual implementations.
