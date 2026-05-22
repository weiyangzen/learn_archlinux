# Research: sources/base-system/bash/examples/loadables/perl/Makefile.in

## Purpose
Autoconf-templated GNU make file for building a Bash loadable builtin named `bperl5` that embeds a Perl 5 interpreter. It coordinates shell object build flags from Bash and embed flags from Perl.

## Important Symbols / Config
- `PERL5 = perl5`: interpreter binary used to query embed flags and generate XS init glue.
- `SHOBJ_*` variables (`SHOBJ_CC`, `SHOBJ_LD`, `SHOBJ_LDFLAGS`, etc.): injected by Bash configure logic (`support/shobj-conf`) for platform-specific shared object builds.
- `PERL_LDOPTS = \`${PERL5} -MExtUtils::Embed -e ldopts\``: dynamic linker flags from Perl toolchain.
- `PERL_CFLAGS = ${CCFLAGS} \`${PERL5} -MExtUtils::Embed -e ccopts\``: compile flags/includes for Perl headers.
- `SRC/OBJ`: `bperl.c`, `iperl.c`, generated `perlxsi.c` and their objects.
- `BUILTIN = bperl5`: final loadable module artifact.
- `INC`: Bash internal include paths for builtin interface headers.

## Dependencies
- Bash source/build tree headers (`builtins.h`, shell internals) via `INC`.
- Perl 5 with `ExtUtils::Embed` and dev headers/libraries.
- Autoconf substitutions (`@...@`) provided by Bash configure.
- Platform dynamic loader toolchain support declared through `SHOBJ_STATUS` pipeline.

## Integration Role
Bridges two build systems:
- Bash loadable builtin ABI and shared-object tooling.
- Perl embed API compile/link requirements.
It also auto-generates `perlxsi.c` from Perl (`xsinit`) and compiles it into the builtin so `xs_init` is available to interpreter setup in `iperl.c`.

## Risks
- Hardcoded `perl5` executable may fail on hosts exposing only `perl` or versioned paths.
- `PERL_CFLAGS` prepends `${CCFLAGS}` (not defined in this file), which may expand empty or unexpectedly depending on parent make context.
- README-noted runtime/link path issues (`-rpath .../CORE`, `-lperl`) can still break loading if not aligned with system linker policy.
- `perlxsi.c` is generated at build-time and deleted on `distclean`; missing Perl tooling breaks reproducibility.

## Study Notes
- `bperl.o` uses Bash include set (`INC`) while `iperl.o`/`perlxsi.o` use Perl embed flags, showing clear separation of Bash-facing vs Perl-facing compilation units.
- Link line places Perl ldopts before `SHOBJ_LIBS`; ordering can matter on strict linkers.
