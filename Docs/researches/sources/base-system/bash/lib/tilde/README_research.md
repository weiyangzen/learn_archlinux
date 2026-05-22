# Research: sources/base-system/bash/lib/tilde/README

## Purpose
Short integration note for building `libtilde` outside Bash/Readline umbrella.

## Important Symbols / Config
- Instructs adding `$(srcdir)/shell.c` to `CSOURCES` and `shell.o` to `OBJECTS` in `Makefile.in` when building separately.

## Dependencies
- Indicates `shell.c` provides utility functions otherwise supplied by Bash linkage.
- Notes limited usefulness without Readline or Bash runtime context.

## Integration Role
Acts as a guardrail for packagers/maintainers attempting partial extraction of this library; clarifies hidden link dependency boundary between `tilde.c` and shell/Bash helpers.

## Risks
- Easy to miss because it is a small plaintext note; failure to apply it can produce unresolved symbols (`sh_get_home_dir`, `sh_get_env_value` via wrappers).
- Advice is manual and brittle; no automated build toggle exists in this template.

## Study Notes
- If this repo has custom packaging scripts, they should encode this README rule rather than rely on manual edits.
