# Folder Research: sources/base-system/bash

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 116
- Recursive files: 1605
- Direct child folders: 11

## Direct Child Folders

- `sources/base-system/bash/CWRU`
- `sources/base-system/bash/builtins`
- `sources/base-system/bash/cross-build`
- `sources/base-system/bash/doc`
- `sources/base-system/bash/examples`
- `sources/base-system/bash/include`
- `sources/base-system/bash/lib`
- `sources/base-system/bash/m4`
- `sources/base-system/bash/po`
- `sources/base-system/bash/support`
- `sources/base-system/bash/tests`

## Direct File Signals

### `sources/base-system/bash/.git`

- Status: `OK`
- This is a gitlink pointer file used when `sources/base-system/bash` is checked out as a Git submodule or nested repo worktree. It tells Git where the actual metadata directory is.
- - Single directive: `gitdir: ../../../.git/modules/sources/base-system/bash`

### `sources/base-system/bash/.gitignore`

- Status: `OK`
- Defines ignore rules for generated artifacts in the Bash source tree to keep local builds, editor/OS debris, and derived files out of version control.
- - Global build artifacts: `*.o`, `*.a`, `.dSYM`, `.build`, `.made`.

### `sources/base-system/bash/ABOUT-NLS`

- Status: `OK`
- Provides GNU gettext/NLS guidance bundled with Bash: installer/runtime locale behavior, translation-team process, and a historical translation availability matrix.
- - Install-time controls:

### `sources/base-system/bash/AUTHORS`

- Status: `OK`
- Master authorship manifest mapping Bash distribution files to original/major contributors for attribution and provenance.
- - Header rules:

### `sources/base-system/bash/CHANGES`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bash/CHANGES`

### `sources/base-system/bash/COMPAT`

- Status: `OK`
- Detailed compatibility-change record across Bash versions (up to 5.3 in this copy), plus guidance on compatibility-level controls (`compatNN`, `BASH_COMPAT`).
- - Enumerates behavioral deltas (items 1–69), covering parsing, expansion, job control, POSIX mode, `test`, `bind`, `unset`, here-doc handling, etc.

### `sources/base-system/bash/COPYING`

- Status: `OK`
- Contains the full GNU General Public License, version 3 (29 June 2007), defining legal terms for copying, modification, conveyance, source obligations, patent clauses, and warranty disclaimers.
- - License identifier: GPLv3.

### `sources/base-system/bash/ChangeLog`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bash/ChangeLog`

### `sources/base-system/bash/INSTALL`

- Status: `OK`
- Autotools-centric installation/build guide for Bash: configure, compile, test, install, multi-arch builds, install paths, and feature toggles.
- - Core flow:

### `sources/base-system/bash/MANIFEST`

- Status: `OK`
- Master distribution manifest describing the packaged Bash tree: directories, files, selected permissions, and file-type markers.
- - Entry format: `path <tab> type [source|mode]`.

### `sources/base-system/bash/Makefile.in`

- Status: `OK`
- Autoconf-generated top-level build orchestration for Bash 5.3 (`Makefile for bash-5.3, version 5.10`). It defines how to compile the shell, build static support libraries, run tests, generate derived headers/sources,...
- - Core build identity: `Program=bash$(EXEEXT)`, `VERSPROG=bashversion$(EXEEXT)`, `Version=@BASHVERS@`, `PatchLevel` via `bashversion -p`.

### `sources/base-system/bash/NEWS`

- Status: `OK`
- Long-form release history describing user-visible changes in Bash and Readline across versions (latest section: Bash 5.3 over 5.2, then historical sections back to Bash 2.0).
- - Change-log scope includes new variables/options/features (examples from recent sections):

### `sources/base-system/bash/NOTES`

- Status: `OK`
- Platform-specific build and runtime notes, explicitly marked “very dated.” It records historical portability issues, toolchain caveats, and workaround recipes across many Unix-like systems.
- - Frequent configure/build guidance:

### `sources/base-system/bash/POSIX`

- Status: `OK`
- Defines Bash’s relationship to POSIX and documents exact behavior deltas in Bash POSIX mode. It is the authoritative in-tree explanation of how `--posix`, `set -o posix`, or invoking as `sh` changes shell semantics.
- - Mode entry points: `--posix`, `set -o posix`, invocation as `sh`.

### `sources/base-system/bash/RBASH`

- Status: `OK`
- Documents restricted-shell (`rbash`) behavior and its limitations, describing what operations are blocked and where restrictions do not apply.
- - Restricted mode entry: invocation name `rbash`, or options `--restricted` / `-r`.

### `sources/base-system/bash/README`

- Status: `OK`
- Top-level project introduction and maintainer guidance for Bash 5.3: feature positioning, build entrypoints, compatibility pointers, bug-report channels, and bundled extras.
- - Positioning: Bash is a full POSIX-shell implementation with additional interactive and GNU features.

### `sources/base-system/bash/Y2K`

- Status: `OK`
- Very short statement on Year-2000 safety posture for Bash.
- - Core claim: Bash does not manipulate date strings and is therefore Y2K-safe.

### `sources/base-system/bash/aclocal.m4`

- Status: `OK`
- `aclocal.m4` defines Bash-specific Autoconf macros used by `configure` to detect platform behavior, libc quirks, headers, types, signal/job-control semantics, readline versioning, multibyte support, and fallback-objec...
- - Core helper macros: `BASH_CHECK_TYPE`, `BASH_CHECK_DECL`, `BASH_HEADER_INTTYPES`.

### `sources/base-system/bash/alias.c`

- Status: `OK`
- Implements Bash alias storage and expansion logic (hash table CRUD plus token-aware line expansion for readline builds).
- - Globals: `HASH_TABLE *aliases`, `int alias_expand_all`.

### `sources/base-system/bash/alias.h`

- Status: `OK`
- Declares alias data structures, flags, global alias table, and public alias manipulation/expansion interfaces.
- - `typedef struct alias { char *name; char *value; char flags; } alias_t;`

### `sources/base-system/bash/array.c`

- Status: `OK`
- Implements indexed arrays using a sparse doubly-linked list representation (default implementation when `ALT_ARRAY_IMPLEMENTATION` is not set).
- - Data-path macros: `ADD_BEFORE`, `ADD_AFTER`, `LASTREF*` optimization helpers.

### `sources/base-system/bash/array.h`

- Status: `OK`
- Defines portable indexed-array API and structure abstraction for both linked-list (`array.c`) and alternate dense (`array2.c`) implementations.
- - Types: `arrayind_t`, `ARRAY`, `ARRAY_ELEMENT`.

### `sources/base-system/bash/array2.c`

- Status: `OK`
- Alternate indexed-array backend (`ALT_ARRAY_IMPLEMENTATION`) using a sparse pointer array with dynamic resizing, instead of a linked list.
- - Capacity controls: `ARRAY_DEFAULT_SIZE`, `ARRAY_MAX_DOUBLE`, `array_alloc/resize/expand`.

### `sources/base-system/bash/arrayfunc.c`

- Status: `OK`
- Implements high-level shell-variable array/associative-array semantics: conversion, assignment parsing, subscript expansion, element binding/unsetting, and expansion-time value extraction.
- - Globals: `int array_expand_once`, `const char * const bash_badsub_errmsg`.

### `sources/base-system/bash/arrayfunc.h`

- Status: `OK`
- Declares high-level array semantic APIs and flag contracts used by parsing/expansion/assignment code.
- - `array_eltstate_t` captures typed element context (`ARRAY_SCALAR`, `ARRAY_INDEXED`, `ARRAY_ASSOC`, plus subtype/key/index/value).

### `sources/base-system/bash/assoc.c`

- Status: `OK`
- Implements associative-array operations as wrappers around Bash hash tables: insertion/replacement/removal, transformations, serialization, and list conversion.
- - Lifecycle: `assoc_dispose`, `assoc_flush`.

### `sources/base-system/bash/assoc.h`

- Status: `OK`
- Declares associative-array constants/macros and public API over `HASH_TABLE`.
- - Default bucket count: `ASSOC_HASH_BUCKETS`.

### `sources/base-system/bash/bashansi.h`

- Status: `OK`
- Compatibility header that normalizes basic ANSI/C environment assumptions across compilers and platforms.
- - Conditional includes for `string.h`, `strings.h`, `stdlib.h` (or fallback `ansi_stdlib.h`).

### `sources/base-system/bash/bashhist.c`

- Status: `OK`
- Implements Bash’s integration layer with GNU Readline history: initialization, persistence, filtering, history expansion (`!`), multiline handling, and optional syslog export.
- - Global controls: `remember_on_history`, `enable_history_list`, `history_lines_this_session`, `history_lines_in_file`, `history_control`, `command_oriented_history`, `literal_history`.

### `sources/base-system/bash/bashhist.h`

- Status: `OK`
- Declares public history subsystem flags, globals, and callable interfaces from `bashhist.c`.
- - `history_control` bit flags: `HC_IGNSPACE`, `HC_IGNDUPS`, `HC_ERASEDUPS`, `HC_IGNBOTH`.

### `sources/base-system/bash/bashintl.h`

- Status: `OK`
- Defines i18n convenience macros and locale capability fallbacks used across Bash.
- - Message macros: `_`, `N_`, `D_`, `P_` wrapping gettext-family calls.

### `sources/base-system/bash/bashjmp.h`

- Status: `OK`
- Wraps jump-buffer types and declares shell-wide longjmp environments plus jump reason codes.
- - Global jump environments: `top_level`, `subshell_top_level`, `return_catch`, `wait_intr_buf`.

### `sources/base-system/bash/bashline.c`

- Status: `OK`
- Implements Bash's full Readline integration layer (interactive editing, completion routing, quoting/dequoting, history/alias expansion hooks, and keymap-bound shell command execution). This is the central adapter betw...
- - Compile gate: `#if defined (READLINE)`.

### `sources/base-system/bash/bashline.h`

- Status: `OK`
- Public interface for Bash's Readline integration module (`bashline.c`). Declares runtime toggles and completion/editing API used by other Bash components.
- - Global state declarations:

### `sources/base-system/bash/bashtypes.h`

- Status: `OK`
- Defines portable baseline type/header setup for Bash, including integer format fallback logic across non-uniform toolchains/platforms.
- - Includes `<sys/types.h>` unconditionally (with CRAY `word` macro workaround).

### `sources/base-system/bash/bracecomp.c`

- Status: `OK`
- Implements completion mode that collapses multiple filename matches into a single csh-style brace expression for insertion into the command line.
- - Compile gate: `#if defined (BRACE_EXPANSION) && defined (READLINE)`.

### `sources/base-system/bash/braces.c`

- Status: `OK`
- Implements Bash brace expansion engine (`{a,b}`, `{1..10}`, `{a..z..2}`) executed before most other shell expansions.
- - Compile gate: `#if defined (BRACE_EXPANSION)`.

### `sources/base-system/bash/buildconf.h.in`

- Status: `OK`
- Template for build-tool-time configuration header (`buildconf.h`) used when compiling helper tools during build, especially in cross-compiling contexts.
- - Sets conservative POSIX environment defaults if not already defined:

### `sources/base-system/bash/builtins.h`

- Status: `OK`
- Declares builtin command metadata model and builtin registry globals used by command lookup/execution.
- - `struct builtin` fields:

### `sources/base-system/bash/command.h`

- Status: `OK`
- Defines Bash internal AST/data model for parsed commands, redirections, words, and execution flags, plus copy-function declarations.
- - Redirection model:

### `sources/base-system/bash/config-bot.h`

- Status: `OK`
- Post-autoconf adjustment layer that derives, unsets, or constrains feature macros based on detected platform quirks and prerequisite relationships.
- - Derives convenience feature macros from lower-level probes:

### `sources/base-system/bash/config-top.h`

- Status: `OK`
- Static policy/default configuration header for Bash features not directly controlled by autoconf probing.
- - Behavior defaults and UX policies:

### `sources/base-system/bash/config.h.in`

- Status: `OK`
- Primary autoconf template for Bash runtime configuration header (`config.h`), declaring feature switches, system probes, type fallbacks, library/header/function availability, and including policy overlays.
- - Top-level feature switches (compile-time capabilities):

### `sources/base-system/bash/configure`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bash/configure`

### `sources/base-system/bash/configure.ac`

- Status: `OK`
- Primary Autoconf recipe for Bash 5.3. It drives feature selection, platform detection, compiler/linker policy, library selection, and generation of `config.h`, `buildconf.h`, and many `Makefile` targets.
- - Version identity: `bashvers=5.3`, `relstatus=release`, `AC_REVISION([for Bash 5.3, version 5.080])`.

### `sources/base-system/bash/configure~`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bash/configure~`

### `sources/base-system/bash/conftypes.h`

- Status: `OK`
- Small portability header defining canonical runtime strings for `HOSTTYPE`, `OSTYPE`, and `MACHTYPE` from configure-provided constants.
- - Include guard: `_CONFTYPES_H_`.

### `sources/base-system/bash/copy_cmd.c`

- Status: `OK`
- Implements deep-copy utilities for Bash AST/execution structures (`COMMAND`, redirects, words, function defs). Primarily used where command trees must be duplicated safely.
- - Public entry points:

### `sources/base-system/bash/dispose_cmd.c`

- Status: `OK`
- Defines destruction/freeing logic for Bash command AST objects and related containers, ensuring parser/executor allocations are reclaimed correctly.
- - Core teardown APIs:

### `sources/base-system/bash/dispose_cmd.h`

- Status: `OK`
- Public header exposing command/tree disposal APIs implemented in `dispose_cmd.c`.
- - Include guard: `_DISPOSE_CMD_H_`.

### `sources/base-system/bash/error.c`

- Status: `OK`
- Central error/reporting implementation for Bash: user-facing errors, parser errors, fatal paths, internal diagnostics, and command-type internal failures.
- - Name/context helpers: `get_name_for_error`, internal `error_prolog`.

### `sources/base-system/bash/error.h`

- Status: `OK`
- External interface for Bash error and diagnostic routines in `error.c`.
- - Include guard: `_ERROR_H_`.

### `sources/base-system/bash/eval.c`

- Status: `OK`
- Implements core read-parse-execute loops and prompt-time command execution for Bash, including timeout handling and some interactive integration behavior.
- - Main loops:

### `sources/base-system/bash/execute_cmd.c`

- Status: `OK`
- `execute_cmd.c` is Bash's core command execution engine. It dispatches parsed `COMMAND` nodes, handles redirections, pipelines, subshells, builtins/functions/external commands, timing (`time`), job-control-sensitive a...
- - Core entrypoints:

### `sources/base-system/bash/execute_cmd.h`

- Status: `OK`
- `execute_cmd.h` is the public interface for `execute_cmd.c`. It exports core execution globals, subsystem hooks (coprocess, async helpers), and function prototypes used across Bash runtime modules.
- - Structures:

### `sources/base-system/bash/expr.c`

- Status: `OK`
- `expr.c` implements Bash arithmetic evaluation (`$((...))`, `((...))`, `let`) via a recursive-descent parser over `intmax_t`. It handles tokenization, precedence, variable/array reference evaluation, assignment operat...
- - External entrypoint:

### `sources/base-system/bash/externs.h`

- Status: `OK`
- `externs.h` is a broad declaration hub for Bash functions/macros that do not have dedicated per-module headers. It centralizes cross-module function prototypes and compatibility declarations.
- - Exposes `evalexp` and `EXP_EXPANDED` from arithmetic engine.

### `sources/base-system/bash/findcmd.c`

- Status: `OK`
- Implements Bash command/file lookup across `PATH`, including executable checks, command hashing integration, fallback behavior, and completion-style match iteration.
- - `file_status`, `executable_file`, `is_directory`, `executable_or_directory`: canonical file capability checks using `stat`, `eaccess/access`, and mode bits.

### `sources/base-system/bash/findcmd.h`

- Status: `OK`
- Public interface for command/path search helpers implemented in `findcmd.c`.
- - Search flags: `CMDSRCH_HASH`, `CMDSRCH_STDPATH`, `CMDSRCH_TEMPENV` control hash use and path source.

### `sources/base-system/bash/flags.c`

- Status: `OK`
- Owns runtime shell option flags (`set -/+<flag>`), default/reset behavior, and special-case side effects when toggling options.
- - Global flag variables: `errexit_flag`, `hashing_enabled`, `noclobber`, `privileged_mode`, `jobs_m_flag`, `function_trace_mode`, `error_trace_mode`, etc.

### `sources/base-system/bash/flags.h`

- Status: `OK`
- Declares shell flag constants, global option variables, and the API for flag lookup/mutation/state capture.
- - Control constants: `FLAG_ON ('-')`, `FLAG_OFF ('+')`, `FLAG_ERROR`, `FLAG_UNKNOWN`.

### `sources/base-system/bash/general.c`

- Status: `OK`
- Provides shared shell utility implementations: POSIX-mode toggling, identifier/assignment validation, fd/pipe helpers, path helpers, tilde expansion wiring, group membership handling, and misc defaults.
- - POSIX option machinery: `posix_initialize`, `save_posix_options`, `get/set_posix_options` with `posix_vars[]` bitmap.

### `sources/base-system/bash/general.h`

- Status: `OK`
- Global utility header defining widely used macros, type aliases, file-status/path constants, and prototypes for cross-cutting helpers in `general.c` (and related modules).
- - Utility macros: `savestring`, `STREQ`, `STREQN`, `FREE`, `RESIZE_MALLOCED_BUFFER`.

### `sources/base-system/bash/hashcmd.c`

- Status: `OK`
- Implements Bash’s command hash cache adapter: maps command names to resolved paths and enforces cache correctness rules around current-directory precedence.
- - Global table: `hashed_filenames` (`HASH_TABLE *`).

### `sources/base-system/bash/hashcmd.h`

- Status: `OK`
- Declares Bash command-hash cache structures, flags, global table, and public operations.
- - `FILENAME_HASH_BUCKETS` fixed at 256 (power-of-two requirement).

### `sources/base-system/bash/hashlib.c`

- Status: `OK`
- Provides generic hash table implementation used throughout Bash, including create/copy/search/insert/remove/flush/walk and dynamic rehashing.
- - Data model: `HASH_TABLE`, `BUCKET_CONTENTS` from `hashlib.h`.

### `sources/base-system/bash/hashlib.h`

- Status: `OK`
- Defines the generic hash table ABI and data structures used by Bash subsystems.
- - Structs: `BUCKET_CONTENTS` (linked-list node with `key`, `data`, `khash`, `times_found`) and `HASH_TABLE`.

### `sources/base-system/bash/input.c`

- Status: `OK`
- Implements robust input ingestion primitives: EINTR-safe character reads and a custom buffered-stream layer keyed by file descriptor, synchronized with parser input state and redirection operations.
- - Restarting stdio bridge: `getc_with_restart`, `ungetc_with_restart` with internal `localbuf`.

### `sources/base-system/bash/input.h`

- Status: `OK`
- Declares parser-input stream abstractions, buffered stream structures/flags, and APIs for low-level input state management.
- - Stream typing: `enum stream_type` (`st_stdin`, `st_stream`, `st_string`, `st_bstream`).

### `sources/base-system/bash/jobs.c`

- Status: `OK`
- Implements Bash job control runtime: child creation, process-group/terminal management, SIGCHLD reaping, job table lifecycle, notifications, and wait semantics (`wait`, `fg`, `bg`, async pipelines, process substitutio...
- - Core globals: `jobs`, `js` (`struct jobstats`), `shell_pgrp`, `terminal_pgrp`, `pipeline_pgrp`, `last_made_pid`, `last_asynchronous_pid`, `job_control`, `running_in_background`.

### `sources/base-system/bash/jobs.h`

- Status: `OK`
- Declares job-control/public process-management interfaces and shared data structures used by `jobs.c` (and compatibility users like `nojobs.c`).
- - Listing modes: `JLIST_*` (`STANDARD`, `LONG`, `PID_ONLY`, `POSIX`, etc.).

### `sources/base-system/bash/list.c`

- Status: `OK`
- Provides minimal generic linked-list utilities shared across Bash structures.
- - `global_error_list`: sentinel object for failed list-removal patterns.

### `sources/base-system/bash/locale.c`

- Status: `OK`
- Manages locale initialization and runtime locale-variable updates, translation helpers for `$"..."`, and locale-sensitive lexer blank-character table updates.
- - Global locale state: `locale_utf8locale`, `locale_mb_cur_max`, `locale_shiftstates`, `singlequote_translations`.

### `sources/base-system/bash/mailcheck.c`

- Status: `OK`
- Implements periodic mail-file monitoring for `MAILCHECK`/`MAILPATH`/`MAIL`, including custom per-path notifications and "mail has been read" warnings.
- - `FILEINFO` cache (`name`, optional `msg`, access/mod times, size, flags).

### `sources/base-system/bash/mailcheck.h`

- Status: `OK`
- Declares mail-check subsystem API exported by `mailcheck.c`.
- - Scheduler/state control: `time_to_check_mail`, `reset_mail_timer`, `reset_mail_files`, `free_mail_files`.

### `sources/base-system/bash/make_cmd.c`

- Status: `OK`
- Constructs parser AST nodes and related objects (`COMMAND`, `WORD_DESC`, `WORD_LIST`, redirects, here-doc content) during parse-time assembly.
- - Object-cache setup: `cmd_init`, `wdcache`, `wlcache` (`ocache_*` usage).

### `sources/base-system/bash/make_cmd.h`

- Status: `OK`
- Declares parser-construction APIs from `make_cmd.c` for word, redirection, and command-node creation.
- - Initialization/state: `here_doc_first_line`, `cmd_init`.

### `sources/base-system/bash/mksyntax.c`

- Status: `OK`
- Standalone code generator that emits Bash lexical syntax tables (`sh_syntaxtab`, `sh_syntabsiz`) used for fast per-byte character classification.
- - `wordflags[]`: maps syntax flag bits (`CWORD`, `CSHMETA`, `CSHBRK`, `CQUOTE`, `CGLOB`, `CBLANK`, etc.) to names.

### `sources/base-system/bash/nojobs.c`

- Status: `OK`
- Implements non-job-control child management fallback: process tracking, waits, and minimal terminal/signal hooks for builds/modes where full job control is disabled.
- - Declares job-control-off globals (`job_control = 0`, `want_job_notifications = 0`, `running_in_background = 0`).

### `sources/base-system/bash/parse.y`

- Status: `OK`
- `parse.y` is Bash's core grammar and lexer implementation (Bison/Yacc source) for shell command parsing. It defines token classes, grammar productions, command AST construction hooks, and major parser-side runtime beh...
- - Grammar entrypoint: `%start inputunit`.

- ... 36 more direct files omitted from this compact folder note.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
