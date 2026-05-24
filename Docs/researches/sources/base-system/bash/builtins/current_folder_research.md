# Folder Research: sources/base-system/bash/builtins

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 56
- Recursive files: 56
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/builtins/Makefile.in`

- Status: `OK`
- Purpose: Autoconf-generated make template for building Bash builtin objects, `mkbuiltins`, help artifacts, and `libbuiltins.a`.
- Important symbols/config:

### `sources/base-system/bash/builtins/alias.def`

- Status: `OK`
- Purpose: Defines generated `alias.c` implementation for `alias` and `unalias` builtins.
- Important symbols/config:

### `sources/base-system/bash/builtins/bashgetopt.c`

- Status: `OK`
- Purpose: Internal option parser for builtins operating on `WORD_LIST` instead of `argv`.
- Important symbols/config:

### `sources/base-system/bash/builtins/bashgetopt.h`

- Status: `OK`
- Purpose: Public declarations/constants for builtin-local getopt engine.
- Important symbols/config:

### `sources/base-system/bash/builtins/bind.def`

- Status: `OK`
- Purpose: Generated implementation of `bind` builtin for readline keymaps, bindings, variables, and `-x` shell-command hooks.
- Important symbols/config:

### `sources/base-system/bash/builtins/break.def`

- Status: `OK`
- Purpose: Implements loop-flow builtins `break` and `continue`.
- Important symbols/config:

### `sources/base-system/bash/builtins/builtin.def`

- Status: `OK`
- Purpose: Implements `builtin` command that directly invokes shell builtins bypassing normal lookup layers.
- Important symbols/config:

### `sources/base-system/bash/builtins/caller.def`

- Status: `OK`
- Purpose: Implements debugger-oriented `caller` builtin for call-stack context output.
- Important symbols/config:

### `sources/base-system/bash/builtins/cd.def`

- Status: `OK`
- Purpose: Implements directory-state builtins `cd` and `pwd`, including logical/physical path semantics and variable updates.
- Important symbols/config:

### `sources/base-system/bash/builtins/colon.def`

- Status: `OK`
- Purpose: Implements trivial status builtins `:`, `true`, and `false`.
- Important symbols/config:

### `sources/base-system/bash/builtins/command.def`

- Status: `OK`
- Purpose: Implements `command` builtin for command description (`-v/-V`) and no-function execution semantics.
- Important symbols/config:

### `sources/base-system/bash/builtins/common.c`

- Status: `OK`
- Purpose: Shared utility implementation used by many builtins: diagnostics, option validation helpers, argument/state manipulation, CWD tracking, job/signal utilities, builtin lookup wrappers, and variable-binding help...
- Important symbols/config:

### `sources/base-system/bash/builtins/common.h`

- Status: `OK`
- Purpose: Shared builtin header defining macros, flags, externs, and cross-file interfaces for builtins subsystem.
- Important symbols/config:

### `sources/base-system/bash/builtins/complete.def`

- Status: `OK`
- Purpose: Implements programmable completion builtins `complete`, `compgen`, and `compopt`.
- Important symbols/config:

### `sources/base-system/bash/builtins/declare.def`

- Status: `OK`
- Purpose: Implements variable-attribute builtins `declare`/`typeset` and local-scoping builtin `local`.
- Important symbols/config:

### `sources/base-system/bash/builtins/echo.def`

- Status: `OK`
- Purpose: Implements `echo` builtin with optional System V / XPG backslash semantics.
- Important symbols/config:

### `sources/base-system/bash/builtins/enable.def`

- Status: `OK`
- Purpose: Implements `enable` builtin for listing/enabling/disabling builtins and optionally dynamic load/unload.
- Important symbols/config:

### `sources/base-system/bash/builtins/eval.def`

- Status: `OK`
- Purpose: Implements `eval` builtin front-end.
- Important symbols/config:

### `sources/base-system/bash/builtins/evalfile.c`

- Status: `OK`
- Purpose: Reads file content (or mapped fd), validates/preprocesses it, and executes via parser/eval engine (`source`, startup, fc paths).
- Important symbols/config:

### `sources/base-system/bash/builtins/evalstring.c`

- Status: `OK`
- Purpose: Central string-eval engine for parsing/executing shell code fragments and command strings.
- Important symbols/config:

### `sources/base-system/bash/builtins/exec.def`

- Status: `OK`
- Purpose: Implements `exec` builtin that replaces current shell process image or applies redirections when no command is given.
- Important symbols/config:

### `sources/base-system/bash/builtins/exit.def`

- Status: `OK`
- Purpose: Implements `exit` and `logout` builtins, including job-control safety checks and logout-file execution.
- Important symbols/config:

### `sources/base-system/bash/builtins/fc.def`

- Status: `OK`
- Implements Bash `fc` builtin (history listing, editing, substitution-reexecute). Supports both `fc [-e/-lnr] [first] [last]` and `fc -s [pat=rep] [command]` workflows.
- - Entry point: `int fc_builtin(WORD_LIST *list)`.

### `sources/base-system/bash/builtins/fg_bg.def`

- Status: `OK`
- Implements job-control builtins `fg` and `bg`, including argument parsing and transition of jobs to foreground/background execution.
- - Entry points: `fg_builtin`, `bg_builtin`.

### `sources/base-system/bash/builtins/gen-helpfiles.c`

- Status: `OK`
- Build helper that emits one external help file per builtin from generated builtin tables (`tmpbuiltins.h`/`shell_builtins`).
- - Entry point: `main` parses `-noproduction`, `-H`, `-S`.

### `sources/base-system/bash/builtins/getopt.c`

- Status: `OK`
- Provides Bash-internal option parser `sh_getopt` used by builtins and by `getopts` implementation, independent from system `getopt`.
- - Public state vars: `sh_optarg`, `sh_optind`, `sh_opterr`, `sh_optopt`, `sh_badopt`.

### `sources/base-system/bash/builtins/getopt.h`

- Status: `OK`
- Declares Bash-private getopt interface and parser state contract shared across builtins.
- - Extern parser variables: `sh_optarg`, `sh_optind`, `sh_opterr`, `sh_optopt`, `sh_badopt`.

### `sources/base-system/bash/builtins/getopts.def`

- Status: `OK`
- Implements shell builtin `getopts`, which parses positional parameters/argument vectors and writes results into shell variables (`OPTIND`, `OPTARG`, caller name var).
- - Entry points: `getopts_builtin`, internal `dogetopts`.

### `sources/base-system/bash/builtins/hash.def`

- Status: `OK`
- Implements `hash` builtin for command path caching: list, add, remove, clear, and print remembered command path targets.
- - Entry point: `hash_builtin`.

### `sources/base-system/bash/builtins/help.def`

- Status: `OK`
- Implements `help` builtin display modes: topic list, summary (`-d`), pseudo-manpage (`-m`), and short synopsis (`-s`) with glob/prefix matching.
- - Entry points: `help_builtin`, `builtin_help`.

### `sources/base-system/bash/builtins/history.def`

- Status: `OK`
- Implements `history` builtin for listing, deleting, clearing, persisting, loading, and expansion-print operations over Bash history list.
- - Entry point: `history_builtin`.

### `sources/base-system/bash/builtins/jobs.def`

- Status: `OK`
- Implements `jobs` and `disown` builtins for job table reporting, command substitution (`jobs -x`), and job ownership/removal control.
- - Entry points: `jobs_builtin`, `disown_builtin`.

### `sources/base-system/bash/builtins/kill.def`

- Status: `OK`
- Implements `kill` builtin with signal decoding/listing and support for both PIDs and shell jobspecs.
- - Entry point: `kill_builtin`.

### `sources/base-system/bash/builtins/let.def`

- Status: `OK`
- Implements `let` arithmetic-evaluation builtin over one or more expressions.
- - Entry point: `let_builtin`.

### `sources/base-system/bash/builtins/mapfile.def`

- Status: `OK`
- Implements `mapfile`/`readarray` builtins that bulk-load delimited input records into indexed arrays, optionally with periodic callbacks.
- - Entry point: `mapfile_builtin`; worker: `mapfile(...)`.

### `sources/base-system/bash/builtins/mkbuiltins.c`

- Status: `OK`
- Generator tool that parses `.def` builtin source files and emits build artifacts (`builtins.c`, extern declarations, long-doc arrays, optional texinfo/helpfiles).
- - Entry point: `main` with flags such as `-externfile`, `-structfile`, `-includefile`, `-noproduction`, `-nofunctions`, `-document`, `-documentonly`, `-H`, `-S`, `-D`.

### `sources/base-system/bash/builtins/printf.def`

- Status: `OK`
- Implements Bash `printf` builtin with standard C conversions plus Bash extensions (`%b`, `%q`, `%Q`, `%(fmt)T`, `-v` assignment target).
- - Entry point: `printf_builtin`.

### `sources/base-system/bash/builtins/psize.c`

- Status: `OK`
- Auxiliary utility to estimate system pipe capacity by writing fixed-size chunks until SIGPIPE/EPIPE.
- - Global counter: `int nw` bytes written.

### `sources/base-system/bash/builtins/psize.sh`

- Status: `OK`
- Shell script wrapper that runs `psize.aux` and emits C header text defining `PIPESIZE`.
- - Tempfile strategy:

### `sources/base-system/bash/builtins/pushd.def`

- Status: `OK`
- Implements directory stack builtins `pushd`, `popd`, and `dirs` plus helper APIs for dirstack access and mutation.
- - Entry points: `pushd_builtin`, `popd_builtin`, `dirs_builtin`.

### `sources/base-system/bash/builtins/read.def`

- Status: `OK`
- Implements `read` builtin with extensive input modes: delimiter control, char-count modes, timeout, readline editing/completion, array assignment, and standard IFS field splitting.
- - Entry point: `read_builtin`.

### `sources/base-system/bash/builtins/reserved.def`

- Status: `OK`
- Defines help metadata blocks for shell reserved words and pseudo-topics (not a direct C production unit). Used by build tooling to populate builtin/help tables.
- - Repeated directive blocks: `$BUILTIN`, optional `$DOCNAME`, `$SHORT_DOC`, long documentation lines, `$END`.

### `sources/base-system/bash/builtins/return.def`

- Status: `OK`
- Implements Bash special builtin `return` (`return_builtin`) used to exit a shell function or sourced script with a status code.
- - `return_builtin(WORD_LIST *list)`: parses optional numeric status via `get_exitstat` and stores to global `return_catch_value`.

### `sources/base-system/bash/builtins/set.def`

- Status: `OK`
- Implements `set` and `unset` builtins, including shell flag toggling, `set -o` long options, positional parameter assignment, and environment-facing `SHELLOPTS` synchronization.
- - `o_options[]`: mapping of `set -o` names to short flags or direct variables/setters/getters.

### `sources/base-system/bash/builtins/setattr.def`

- Status: `OK`
- Implements attribute-oriented builtins `export` and `readonly` through shared attribute engine `set_or_show_attributes`.
- - Entry points: `export_builtin`, `readonly_builtin`.

### `sources/base-system/bash/builtins/shift.def`

- Status: `OK`
- Implements `shift` builtin for positional parameter rotation.
- - `shift_builtin(WORD_LIST *list)`: parses optional count using `get_numeric_arg`.

### `sources/base-system/bash/builtins/shopt.def`

- Status: `OK`
- Implements `shopt` builtin and its option registry, including bridge operations with `set -o` and `BASHOPTS` environment mirror.
- - `shopt_vars[]`: name -> backing variable -> optional setter callback.

### `sources/base-system/bash/builtins/source.def`

- Status: `OK`
- Implements `source` and `.` builtins for executing another script in current shell context.
- - `source_builtin`: parses `-p path`, resolves file via absolute path / supplied path list / `$PATH`.

### `sources/base-system/bash/builtins/suspend.def`

- Status: `OK`
- Implements `suspend` builtin (JOB_CONTROL builds only) to stop the current shell until `SIGCONT`.
- - `suspend_builtin`: supports `-f` override for login shell or no job-control contexts.

### `sources/base-system/bash/builtins/test.def`

- Status: `OK`
- Implements `test` and `[` builtins as frontends to Bash expression evaluator.
- - `test_builtin`: converts `WORD_LIST` to argv (`make_builtin_argv`) and delegates to `test_command(argc, argv)`.

### `sources/base-system/bash/builtins/times.def`

- Status: `OK`
- Implements `times` builtin to report accumulated user/system CPU times for shell and child processes.
- - `times_builtin`: no-argument command; rejects options via `no_options`.

### `sources/base-system/bash/builtins/trap.def`

- Status: `OK`
- Implements `trap` builtin for signal and pseudo-signal handlers (`EXIT`, `ERR`, `DEBUG`, `RETURN`).
- - `trap_builtin`: parses `-l`, `-p`, `-P`; validates mutually exclusive options.

### `sources/base-system/bash/builtins/type.def`

- Status: `OK`
- Implements `type` builtin and shared command-description routine used by `type`/`command` style lookups.
- - `type_builtin`: options `-a/-f/-p/-t/-P`, including obsolete option compatibility rewriting (`-type/-path/-all`).

### `sources/base-system/bash/builtins/ulimit.def`

- Status: `OK`
- Implements `ulimit` builtin for querying and setting process resource limits with broad platform-compatibility fallbacks.
- - `limits[]`: option -> RLIMIT parameter -> scaling factor -> description/units map.

### `sources/base-system/bash/builtins/umask.def`

- Status: `OK`
- Implements `umask` builtin for displaying or setting file-creation mask in octal or symbolic form.
- - `umask_builtin`: handles `-S` symbolic output and `-p` reusable-format output.

### `sources/base-system/bash/builtins/wait.def`

- Status: `OK`
- Implements `wait` builtin for child/job completion status retrieval, with separate behavior depending on `JOB_CONTROL` support.
- - `wait_builtin`: options include `-n`, `-f`, `-p var` in job-control builds.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
