# Research: sources/base-system/bash/examples/loadables/perl/bperl.c

## Purpose
Implements the Bash builtin command entrypoint `bperl`, forwarding shell arguments/environment into the embedded Perl runtime and returning Perl’s exit status.

## Important Symbols / Config
- `bperl_builtin(WORD_LIST *list)`: converts Bash word list to argv via `make_builtin_argv`, invokes `perl_main`, frees argv, returns status.
- `bperl_builtin_unload(char *s)`: unload hook calling `perl_close` for Perl subsystem termination.
- `bperl_doc[]`: builtin help text (`"An interface to a perl5 interpreter."`).
- `struct builtin bperl_struct`: registers builtin name, function pointer, enabled state, usage string.
- External interfaces used:
  - `make_builtin_argv` from Bash internals.
  - `export_env` for process environment forwarding.
  - `perl_main` and `perl_close` defined in companion unit (`iperl.c`).

## Dependencies
- Bash internal headers/APIs: `builtins.h`, `shell.h`, `common.h`, `WORD_LIST`, builtin registration ABI.
- Perl bridge functions from local module (`iperl.c`).

## Integration Role
This is the Bash-facing adapter layer. It does not perform Perl embedding directly; it maps shell invocation semantics to the Perl runtime helper and wires module lifecycle (load/unload).

## Risks
- No explicit error-path handling around `make_builtin_argv` allocation failures.
- Relies on global `export_env`; behavior follows current shell export state and may differ from user expectations for isolated execution.
- Unload handler ignores argument `s` and assumes `perl_close` is safe at any unload point.

## Study Notes
- Design is intentionally thin: argument marshaling and module registration only, with interpreter lifecycle delegated to `iperl.c`.
- Return value passthrough means Perl script/program status controls Bash builtin status directly.
