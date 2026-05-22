# Group Research: group-000656-1d3d6fa3ed91

## Scope Summary
This group covers Bash’s `examples/loadables/perl` proof-of-concept for embedding Perl as a loadable builtin. The files split cleanly into:
- build orchestration (`Makefile.in`),
- usage caveat (`README`),
- Bash builtin adapter (`bperl.c`),
- Perl runtime bridge (`iperl.c`).

The integration pattern is straightforward: `bperl` command in Bash forwards argv/env to `perl_main`; `iperl.c` creates/runs/destroys a Perl interpreter; Makefile composes Bash shared-object flags with Perl embed flags and generates `perlxsi.c` for XS init.

## Cross-File Risks
- Toolchain/environment sensitivity (Perl binary naming, linker search paths, `-lperl`/`rpath` requirements).
- Sparse error handling around Perl API calls and allocation points.
- Lifecycle assumptions around module unload and process-level Perl termination.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/examples/loadables/perl/Makefile.in_research.md`
- `Docs/researches/sources/base-system/bash/examples/loadables/perl/README_research.md`
- `Docs/researches/sources/base-system/bash/examples/loadables/perl/bperl.c_research.md`
- `Docs/researches/sources/base-system/bash/examples/loadables/perl/iperl.c_research.md`
