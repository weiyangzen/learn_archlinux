# Research: sources/base-system/bash/configure.ac

## Purpose
Primary Autoconf recipe for Bash 5.3. It drives feature selection, platform detection, compiler/linker policy, library selection, and generation of `config.h`, `buildconf.h`, and many `Makefile` targets.

## Important Symbols / Config Knobs
- Version identity: `bashvers=5.3`, `relstatus=release`, `AC_REVISION([for Bash 5.3, version 5.080])`.
- Core options: `--enable-*`/`--with-*` flags map to `opt_*` variables and then to `AC_DEFINE(...)` feature macros (e.g., `JOB_CONTROL`, `READLINE`, `ARRAY_VARS`, `COND_COMMAND`, `ARITH_FOR_COMMAND`, `NETWORK_REDIRECTIONS`).
- Allocator policy: `opt_bash_malloc` controls `USING_BASH_MALLOC`, `MALLOC_*` build vars, and many host-specific defaults disabling custom malloc.
- Minimal profile: `--enable-minimal-config` aggressively disables most interactive/extended features.
- Readline/history selection: supports private bundled libs vs installed readline (version-gated to readline 8/9 in this script).
- Cross-build support: sets `CROSS_COMPILE`, `SIGNAMES_O`, and build-tool compiler variables (`CC_FOR_BUILD`, `CFLAGS_FOR_BUILD`, etc.).
- Shared object/loadables: executes `support/shobj-conf` and exports `SHOBJ_*` variables when `dlopen` is available.

## Dependencies
- Autoconf primitives (`AC_*`) and many local m4 macros (`BASH_*`, `gl_*`, `RL_*`, `AM_*`) from `m4/` and support scripts.
- External tools: C compiler, `ar`, `ranlib`, `yacc/bison`, install helpers.
- OS/platform probes for headers, libc/syscalls, struct members, and ABI properties.

## Integration Role
- Feeds compile-time feature matrix consumed by source files like `eval.c`, `copy_cmd.c`, `dispose_cmd.c`, and `error.c` through generated `config.h` macros.
- Establishes make variables used across subdirs (`builtins`, `lib/readline`, `lib/sh`, `examples/loadables`, `po`, etc.).
- Controls whether optional code paths guarded by `#if defined(...)` are compiled.

## Risks
- Extremely broad host-conditional logic can age badly; stale OS branches or heuristics may produce wrong defaults on modern derivatives.
- Feature toggles are interconnected; disabling one option can silently alter parser/runtime behavior elsewhere.
- Cross-compilation path is partially legacy/commented and may require manual intervention for new targets.
- Static-linking and dynamic-loadable settings differ by OS and can break plugin/loading behavior if misdetected.

## Study Notes
- Start from `opt_*` defaults and trace to `AC_DEFINE` to understand compile-time feature gates.
- For behavior questions in C files, verify whether the relevant macro is enabled here first.
- For build issues, inspect generated `config.h`, `config.log`, and exported `*_FOR_BUILD`/`SHOBJ_*` substitutions.
