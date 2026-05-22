# Research: sources/base-system/bash/examples/loadables/perl/iperl.c

## Purpose
Provides the Perl embedding runtime functions used by `bperl.c`: interpreter initialization/teardown and per-invocation execution.

## Important Symbols / Config
- Includes Perl distribution headers: `EXTERN.h`, `perl.h`.
- `#define iperl my_perl`: aliases interpreter symbol name expected by Perl embedding conventions.
- `extern void xs_init (pTHX);`: XS initializer generated from `perlxsi.c`.
- `static PerlInterpreter *iperl;`: interpreter instance pointer.
- `static int first = 1;`: one-time gate for `PERL_SYS_INIT3` process-level initialization.
- `perl_main(int argc, char **argv, char **env)`:
  - first call: `PERL_SYS_INIT3`.
  - every call: `perl_alloc`, `perl_construct`, `perl_parse(xs_init, ...)`, `perl_run`, flush stdout/stderr, `perl_destruct`, `perl_free`.
  - returns Perl run status.
- `perl_close(void)`: calls `PERL_SYS_TERM`.

## Dependencies
- Perl embed runtime and development ABI.
- Generated `xs_init` symbol from Makefile-produced `perlxsi.c`.
- Called by Bash builtin wrapper in `bperl.c`.

## Integration Role
Acts as the Perl-facing execution engine for the loadable builtin. It isolates direct Perl API usage from Bash-specific code.

## Risks
- `PERL_SYS_TERM` is only called on module unload; repeated load/unload or abnormal unload ordering could expose lifecycle edge cases.
- Minimal error checking: `perl_alloc`, `perl_parse`, and other calls are not validated before continued execution.
- Global static state (`first`, `iperl`) is not concurrency-safe; assumes Bash builtin execution model is single-threaded.

## Study Notes
- Interpreter object is created and destroyed per invocation, so startup overhead is paid each `bperl` call.
- Explicit `PerlIO_flush` on both stdout and stderr reduces buffering surprises when output is routed back to shell.
