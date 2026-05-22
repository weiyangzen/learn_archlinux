# Research: sources/base-system/bash/CWRU/audit-patch

## Purpose
Mail-thread patchset (2007) adding optional Linux audit integration to Bash 3.2 so root command execution can be logged via kernel audit (`AUDIT_USER_CMD`).

## Important Symbols / Config
- Build/config toggles:
- `AUDIT_SHELL` (new compile-time macro in `config.h.in`).
- `--enable-audit` (new `configure` flag via `configure.in`).
- `AUDIT_SHELL_NAME` set to `"aubash"` in `config-bot.h`.
- Linker integration:
- `AUDIT_LIB='-laudit'` set during configure and appended to `LIBRARIES` in `Makefile.in`.
- Runtime flags and entry points:
- Global `int audited` in `flags.c/flags.h`.
- `maybe_make_audited(char *name)` in `shell.c`, enabling audited mode when invoked as `aubash` or with `--audit`.
- Option table adds long option `audit` in `shell.c`.
- Execution hook path:
- `eval.c` adds `audit_start()` and `audit(cmd, result)` wrappers around `audit_open()` and `audit_log_user_command()`.
- `reader_loop()` audits only when `audited && interactive_shell && getuid() == 0`.
- Parser visibility change:
- `parse.y` exports `shell_input_line` (removes `static`) so `eval.c` can log raw command input.
- Documentation:
- `doc/bash.1` adds `--audit` option and `AUDIT SHELL` section.

## Dependencies
- External library dependency: Linux `libaudit` headers/library (`<libaudit.h>`, `-laudit`).
- Runtime dependency on Linux audit subsystem behavior and errno semantics (`EINVAL`, `EPROTONOSUPPORT`, `EAFNOSUPPORT`).
- Tight coupling to Bash internals: command loop in `eval.c`, invocation handling in `shell.c`, parser global state in `parse.y`.

## Integration Role
Implements an alternate shell personality (similar pattern to restricted shell) that can be selected by binary name (`aubash`) or startup option. It instruments the interactive command execution path to emit audit events, and wires feature enablement through configure/build/docs.

## Risks
- Security/log integrity risk: uses `shell_input_line`; potential mismatch between logged text and actual executed command after expansions/substitutions.
- Availability risk: on unexpected `audit_open` failures (outside specific errno allowlist), code returns `EXECUTION_FAILURE`, potentially aborting command loop.
- Portability risk: strongly Linux-specific; build/link or runtime behavior likely fails on non-Linux/without audit stack.
- Concurrency/lifecycle concern: `audit_fd` opened pre-command and closed after log call per command; error handling is minimal.
- Upstream drift risk: patch targets Bash 3.2 file layout and APIs.

## Study Notes
- This is a full-stack feature patch crossing configure, docs, parser, flags, and eval loop, not a localized tweak.
- Design mirrors restricted-shell mode enablement patterns (`*_SHELL_NAME`, `maybe_make_*`).
- Useful reference when studying historical shell command auditing, but requires substantial modernization for current Bash.
