# Research: sources/base-system/acl/man/Makemodule.am

## Purpose
Top-level Automake fragment for ACL manpage build wiring. It delegates manpage build/install rules to section-specific module files instead of defining targets directly.

## Important symbols/config
- `include man/man1/Makemodule.am`
- `include man/man3/Makemodule.am`
- `include man/man5/Makemodule.am`

These are Automake `include` directives, indicating the authoritative rule definitions live in three subordinate files for sections 1, 3, and 5.

## Dependencies
- Build-system dependency on Automake’s include processing.
- Structural dependency on sibling module fragments:
  - `man/man1/Makemodule.am`
  - `man/man3/Makemodule.am`
  - `man/man5/Makemodule.am`

## Integration role
Acts as a composition node in the ACL package build graph. Higher-level `Makefile.am`/configure-generated build scripts can include this single file to pull in all supported manpage section modules in one step.

## Risks
- Relative include paths are sensitive to invocation context; moving this file or changing include roots can silently drop manpage sections.
- Missing subordinate `Makemodule.am` files would break `autoreconf`/`automake` generation.
- Coverage is explicit to sections 1/3/5; new manpage sections require manual include updates.

## Study notes
- File is intentionally minimal (93 bytes) and declarative.
- No targets, variables, or conditionals are defined locally; behavior is entirely delegated.
