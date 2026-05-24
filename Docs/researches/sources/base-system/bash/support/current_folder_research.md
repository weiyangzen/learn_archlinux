# Folder Research: sources/base-system/bash/support

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 32
- Recursive files: 32
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/support/Makefile.in`

- Status: `OK`
- Template makefile for the `support/` subtree. It primarily builds `man2html` using build-host compiler settings, and provides cleanup targets for generated helper artifacts.
- - Autoconf substitutions: `@top_srcdir@`, `@srcdir@`, `@BUILD_DIR@`, `@CC_FOR_BUILD@`, `@CFLAGS_FOR_BUILD@`, `@LDFLAGS_FOR_BUILD@`, `@EXEEXT@`.

### `sources/base-system/bash/support/SYMLINKS`

- Status: `OK`
- Static map of symlink relationships used to deduplicate shared source/header files within the bash tree.
- - Format: `<link name> <link target>`.

### `sources/base-system/bash/support/bash.pc.in`

- Status: `OK`
- `pkg-config` template for consumers building bash loadable builtins against installed bash headers and shared-object flags.
- - Prefix paths: `prefix`, `exec_prefix`, `includedir`, `libdir`, `loadablesdir`, `headersdir`.

### `sources/base-system/bash/support/bash.xbm`

- Status: `OK`
- Legacy X11 bitmap asset (`64x48`) for bash terminal/window icon usage.
- - Metadata/constants:

### `sources/base-system/bash/support/bashbug.sh`

- Status: `OK`
- Generated bug-report helper script that opens an editor with a template and mails report to correct address based on release status.
- - Build-time placeholders already concretized as `!MACHINE!`, `!RELEASE!`, etc. in this copy.

### `sources/base-system/bash/support/bashbug.sh.in`

- Status: `OK`
- Autoconf template for generating `bashbug.sh` with host/build/version metadata and release-specific bug-routing behavior.
- - Substitution tokens: `@host_cpu@`, `@host_os@`, `@CC@`, `@CFLAGS@`, `@BASHVERS@`, `@RELSTATUS@`, `@host@`.

### `sources/base-system/bash/support/bashversion.c`

- Status: `OK`
- Small CLI utility that prints selected bash version metadata in multiple formats.
- - Compile path switch: `#ifndef CROSS_COMPILING` uses `config.h`, otherwise `buildconf.h`.

### `sources/base-system/bash/support/checkbashisms`

- Status: `OK`
- Perl lint utility (derived from Debian devscripts) that scans `/bin/sh` scripts for non-POSIX bashisms.
- - CLI:

### `sources/base-system/bash/support/config.guess`

- Status: `OK`
- GNU config helper that guesses canonical build system triplet from host environment (`uname`, compiler probes, platform heuristics).
- - Version marker: `timestamp='2024-07-27'`.

### `sources/base-system/bash/support/config.rpath`

- Status: `OK`
- Computes platform-dependent linker/runtime path variables (rpath-related) and emits shell assignments for configure logic.
- - Input expectations: canonical `HOST`, plus env (`CC`, `GCC`, `LDFLAGS`, `LD`, `with_gnu_ld`).

### `sources/base-system/bash/support/config.sub`

- Status: `OK`
- GNU canonicalization script that validates and rewrites platform strings/aliases into canonical tuples (`cpu-vendor-os` or `cpu-vendor-kernel-os`).
- - Version marker: `timestamp='2024-05-27'`.

### `sources/base-system/bash/support/fixlinks`

- Status: `OK`
- Creates or removes source-tree link unification based on a link map (default `support/SYMLINKS`).
- - Options:

### `sources/base-system/bash/support/install-sh`

- Status: `OK`
- Portable replacement for `install` command from GNU Automake ecosystem, supporting file install, directory creation, permissions/ownership, and copy-on-change logic.
- - Version marker: `scriptversion=2024-12-03.03`.

### `sources/base-system/bash/support/man2html.c`

- Status: `OK`
- Large C converter that parses troff/mandoc manpages and emits HTML with formatting, links, tables, and generated index sections.
- - Compile/runtime constants: `NROFF`, string buffer limits (`HUGE_STR_MAX` etc.), `TIMEFORMAT`.

### `sources/base-system/bash/support/missing`

- Status: `OK`
- Legacy GNU "missing tool" shim that provides warnings and placeholder outputs when autotools-related programs are unavailable.
- - Supported pseudo-commands: `aclocal`, `autoconf`, `autoheader`, `automake`, `bison|yacc`, `flex|lex`, `makeinfo`.

### `sources/base-system/bash/support/mkclone`

- Status: `OK`
- Creates a clone tree by linking files listed in a MANIFEST from source directory into a target directory; can use symlinks or hardlinks.
- - Options:

### `sources/base-system/bash/support/mkconffiles`

- Status: `OK`
- Extracts distribution and patchlevel info from `configure` and writes `_distribution` and `_patchlevel` helper files.
- - Options: `-s srcdir`, `-d outdir`, `-v`, `-n` (no-create dry-ish mode).

### `sources/base-system/bash/support/mkdirs`

- Status: `OK`
- Simple historical `mkdir -p` equivalent implemented in shell.
- - Iterates each argument path.

### `sources/base-system/bash/support/mkinstalldirs`

- Status: `OK`
- Directory hierarchy creator script (public domain) used by old build systems; supports optional mode setting.
- - CLI: `-h|--help`, `-m mode`, `--`.

### `sources/base-system/bash/support/mksignames.c`

- Status: `OK`
- Generator program for signal-name header content (`signames.h`-style output), sourced from runtime signal table.
- - Includes `config.h`, `signal.h` and uses `NSIG` fallback (`64`) with `LASTSIG = NSIG+2`.

### `sources/base-system/bash/support/mkversion.sh`

- Status: `OK`
- `mkversion.sh` generates C preprocessor version metadata for Bash (typically for `version.h`) so release/build info is reproducible from command-line inputs and local state.
- - CLI flags: `-d` (distribution version, required), `-p` (patch level), `-s` (release status), `-b` (increment build), `-o` (output file), `-S` (source dir for `patchlevel.h`).

### `sources/base-system/bash/support/printenv.c`

- Status: `OK`
- A minimal `printenv(1)` clone used by Bash support/build workflows.
- - Entry point: `main(int argc, char **argv)`.

### `sources/base-system/bash/support/printenv.sh`

- Status: `OK`
- Shell fallback implementation of `printenv`: prints all environment (`env`) or one variable by name.
- - Control flow:

### `sources/base-system/bash/support/recho.c`

- Status: `OK`
- `recho` (“real echo”) prints argv entries with visible delimiters and renders control bytes as caret notation for debugging quoting/escaping.
- - `main` prints each argument as `argv[i] = <...>`.

### `sources/base-system/bash/support/rlvers.sh`

- Status: `OK`
- Determines installed Readline library version by compiling/running a tiny C probe against configured include/lib directories.
- - Options: `-C` compiler, `-I` include dir, `-L` lib dir, `-T` termcap lib flags, `-v` verbose.

### `sources/base-system/bash/support/shobj-conf`

- Status: `OK`
- Generates platform-specific shell variable assignments describing how to build shared objects/libraries loadable by Bash (`enable -f`).
- - Inputs: `-c host_cpu`, `-o host_os`, `-v host_vendor`, optional `-C` compiler.

### `sources/base-system/bash/support/siglen.c`

- Status: `OK`
- Computes the maximum length of `strsignal(i)` strings across `0..NSIG-1`, optionally printing each length/message pair.
- - Verbose switch: `-l` prints per-signal line `length<TAB>message`.

### `sources/base-system/bash/support/signames.c`

- Status: `OK`
- Builds the `signal_names[]` table used by Bash for trap/signal name mapping, including portable aliases and synthetic names for unknown slots.
- - Core constants:

### `sources/base-system/bash/support/texi2dvi`

- Status: `OK`
- Comprehensive shell driver that compiles Texinfo/LaTeX inputs into DVI/PDF/PS/HTML/Info/Text outputs, iterating TeX toolchain passes until cross-references stabilize.
- - High-level actions/build modes: `compile`, `mostly-clean`; `local|tidy|clean`.

### `sources/base-system/bash/support/texi2html`

- Status: `OK`
- Legacy Perl converter (`texi2html 1.64`) transforming Texinfo into HTML, with optional `latex2html`-based rendering for `@math`/`@tex` fragments and extensive customizable layout hooks.
- - Embedded initialization/config system (`texi2html.init`) plus optional runtime init files:

### `sources/base-system/bash/support/xcase.c`

- Status: `OK`
- Stream filter that converts case (`upper`/`lower`) from stdin or a file, useful for testing/text preprocessing in support scripts.
- - Options:

### `sources/base-system/bash/support/zecho.c`

- Status: `OK`
- Minimal `echo` implementation for predictable argument printing in support/testing contexts.
- - `main` iterates over argv (excluding program name), prints tokens separated by a single space, then trailing newline.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
