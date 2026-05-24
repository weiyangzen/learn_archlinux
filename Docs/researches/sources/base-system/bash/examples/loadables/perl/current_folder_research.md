# Folder Research: sources/base-system/bash/examples/loadables/perl

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/examples/loadables/perl/Makefile.in`

- Status: `OK`
- Autoconf-templated GNU make file for building a Bash loadable builtin named `bperl5` that embeds a Perl 5 interpreter. It coordinates shell object build flags from Bash and embed flags from Perl.
- - `PERL5 = perl5`: interpreter binary used to query embed flags and generate XS init glue.

### `sources/base-system/bash/examples/loadables/perl/README`

- Status: `OK`
- Short context note for the Perl-in-Bash loadable example. It explicitly frames the feature as proof-of-concept rather than production functionality.
- - No code symbols.

### `sources/base-system/bash/examples/loadables/perl/bperl.c`

- Status: `OK`
- Implements the Bash builtin command entrypoint `bperl`, forwarding shell arguments/environment into the embedded Perl runtime and returning Perl’s exit status.
- - `bperl_builtin(WORD_LIST *list)`: converts Bash word list to argv via `make_builtin_argv`, invokes `perl_main`, frees argv, returns status.

### `sources/base-system/bash/examples/loadables/perl/iperl.c`

- Status: `OK`
- Provides the Perl embedding runtime functions used by `bperl.c`: interpreter initialization/teardown and per-invocation execution.
- - Includes Perl distribution headers: `EXTERN.h`, `perl.h`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
