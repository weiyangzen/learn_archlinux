# Folder Research: sources/base-system/bash/examples/loadables

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 52
- Recursive files: 56
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/bash/examples/loadables/perl`

## Direct File Signals

### `sources/base-system/bash/examples/loadables/Makefile.in`

- Status: `OK`
- Autoconf template for building and installing Bash sample loadable builtins as shared objects.
- - `ALLPROG` and `OTHERPROG` enumerate supported vs extra sample modules.

### `sources/base-system/bash/examples/loadables/Makefile.inc.in`

- Status: `OK`
- Reusable makefile fragment installed with Bash loadables to help external developers compile custom builtins with matching flags.
- - Captures `@...@` configure substitutions for compilers, flags, include paths, and shared-object linker settings.

### `sources/base-system/bash/examples/loadables/Makefile.sample.in`

- Status: `OK`
- Tiny example makefile showing how to build a single custom loadable (`example`) using the installed `Makefile.inc`.
- - Imports `$(DESTDIR)$(loadablesdir)/Makefile.inc`.

### `sources/base-system/bash/examples/loadables/README`

- Status: `OK`
- Human guide to the sample loadable builtin suite, build expectations, and loading workflow (`enable -f`).
- - Explains reference-counting behavior of `enable` for multi-builtin shared objects.

### `sources/base-system/bash/examples/loadables/accept.c`

- Status: `OK`
- Implements `accept` builtin to open a listening TCP socket, accept one client, and return connected FD via shell variable.
- - Options: `-b bind_addr`, `-t timeout`, `-v fdvar`, `-r rhostvar`.

### `sources/base-system/bash/examples/loadables/asort.c`

- Status: `OK`
- Adds `asort` builtin for sorting indexed arrays in place, and producing sorted index/key lists from indexed or associative arrays.
- - Flags: `-n` numeric sort (`strtod`), `-r` reverse, `-i dest source` key/index extraction mode.

### `sources/base-system/bash/examples/loadables/basename.c`

- Status: `OK`
- `basename` builtin implementing POSIX basename path reduction semantics.
- - `basename_builtin` strips trailing slashes, extracts final path component, optionally removes suffix.

### `sources/base-system/bash/examples/loadables/cat.c`

- Status: `OK`
- Minimal `cat` replacement builtin (no option parsing), optimized for avoiding process spawn overhead.
- - `cat_main` iterates file args (`-` maps to stdin), opening files and delegating to `fcopy`.

### `sources/base-system/bash/examples/loadables/chmod.c`

- Status: `OK`
- Implements `chmod` builtin supporting octal and symbolic mode changes over file arguments.
- - Accepts option scan but intentionally falls back (`EX_DISKFALLBACK`) for unsupported flag set.

### `sources/base-system/bash/examples/loadables/csv.c`

- Status: `OK`
- `csv` builtin parses one CSV record string into an indexed Bash array.
- - Default target array: `CSV` (`-a ARRAY` overrides).

### `sources/base-system/bash/examples/loadables/cut.c`

- Status: `OK`
- Modern `cut`/`lcut` loadable builtins for selecting byte/char/field subsets from strings or files, optionally storing output in arrays.
- - Core structs: `cutpos` (range specs), `cutop` (execution options).

### `sources/base-system/bash/examples/loadables/dirname.c`

- Status: `OK`
- `dirname` builtin implementing POSIX dirname component extraction.
- - `dirname_builtin` strips trailing slashes, handles all-slash and no-slash edge cases, prints directory component.

### `sources/base-system/bash/examples/loadables/dsv.c`

- Status: `OK`
- Generalized delimiter-separated parser (`dsv`) for one record into indexed array, with optional shell-style quote behavior.
- - Options: `-a ARRAY`, `-d DELIMS(first char used)`, `-S` shell quote semantics, `-g` greedy delimiters, `-p` preserve quotes.

### `sources/base-system/bash/examples/loadables/fdflags.c`

- Status: `OK`
- `fdflags` builtin to inspect and modify open file descriptor flags inside the shell process.
- - Flag map table `file_flags[]` bridges human names (`append`, `cloexec`, etc.) to `O_*` bits.

### `sources/base-system/bash/examples/loadables/finfo.c`

- Status: `OK`
- `finfo` builtin prints file stat metadata in summary or single-attribute modes.
- - Option mask constants (`OPT_*`) drive selected output fields/time formats.

### `sources/base-system/bash/examples/loadables/fltexpr.c`

- Status: `OK`
- Implements `fltexpr` builtin: recursive-descent floating-point expression evaluator with variable assignment and math-function calls.
- - Token set includes arithmetic/logical/comparison/ternary/comma and pre/post inc/dec.

### `sources/base-system/bash/examples/loadables/getconf.c`

- Status: `OK`
- `getconf` builtin exposing `sysconf`, `pathconf`, `confstr`, and constant system configuration variables.
- - Massive static table `vars[]` maps variable names to query class (`SYSCONF`, `PATHCONF`, `CONFSTR`, `CONSTANT`, `UNDEFINED`).

### `sources/base-system/bash/examples/loadables/getconf.h`

- Status: `OK`
- Compatibility header supplying fallback macro definitions for POSIX and type limit constants used by `getconf.c`.
- - Defines missing `_POSIX_*` and `_POSIX2_*` minima when system headers omit them.

### `sources/base-system/bash/examples/loadables/head.c`

- Status: `OK`
- `head` builtin that outputs first N lines from stdin/files.
- - Accepts `-n num`; `munge_list` converts legacy `-NUM` form into `-n NUM`.

### `sources/base-system/bash/examples/loadables/hello.c`

- Status: `OK`
- Canonical sample loadable builtin used as teaching template (`hello`).
- - `hello_builtin`, `hello_builtin_load`, `hello_builtin_unload` demonstrate execution/load/unload hooks.

### `sources/base-system/bash/examples/loadables/id.c`

- Status: `OK`
- Implements POSIX-like `id` builtin with user/group identity output modes.
- - Flag mask model (`ID_ALLGROUPS`, `ID_GIDONLY`, `ID_USENAME`, `ID_USEREAL`, `ID_USERONLY`).

### `sources/base-system/bash/examples/loadables/kv.c`

- Status: `OK`
- `kv` builtin ingests key/value records from stdin and populates an associative array.
- - Options: `-A ARRAY`, `-s SEPARATORS`, `-d RS` (record separator char).

### `sources/base-system/bash/examples/loadables/ln.c`

- Status: `OK`
- `ln` builtin for hard/symbolic link creation with limited option set.
- - Flags: `-f` unlink destination, `-s` symlink mode, `-n/-h` do not follow destination symlink.

### `sources/base-system/bash/examples/loadables/loadables.h`

- Status: `OK`
- Common umbrella include for loadable builtin sources.
- - Pulls in `config.h` (if available) and core Bash interfaces: `builtins.h`, `shell.h`, `bashgetopt.h`, `common.h`.

### `sources/base-system/bash/examples/loadables/logname.c`

- Status: `OK`
- Minimal `logname` builtin printing login name from `getlogin()`.
- - Enforces no-option usage via `no_options`.

### `sources/base-system/bash/examples/loadables/mkdir.c`

- Status: `OK`
- `mkdir` builtin with optional parent creation (`-p`) and mode specification (`-m`).
- - Parses symbolic/octal modes via `parse_symbolic_mode`/`read_octal`.

### `sources/base-system/bash/examples/loadables/mkfifo.c`

- Status: `OK`
- `mkfifo` builtin creates named pipes with optional explicit mode.
- - Option `-m mode` accepts octal or symbolic mode.

### `sources/base-system/bash/examples/loadables/mktemp.c`

- Status: `OK`
- `mktemp` builtin generates and optionally creates unique temp files/directories, with variable assignment support.
- - Options: `-d` dir, `-q` quiet, `-t prefix`, `-u` dry-name/unlink, `-v varname` assign.

### `sources/base-system/bash/examples/loadables/mypid.c`

- Status: `OK`
- Demonstrates enabling a dynamic shell variable `${MYPID}` via a loadable builtin and proper unload cleanup.
- - `enable_mypid_builtin` installs variable using `INIT_DYNAMIC_VAR` macro.

### `sources/base-system/bash/examples/loadables/necho.c`

- Status: `OK`
- Alternative `echo` builtin (`necho`) that prints args literally separated by spaces and newline-terminated.
- - `necho_struct` registers under name `echo`, so loading can replace builtin behavior.

### `sources/base-system/bash/examples/loadables/ocut.c`

- Status: `OK`
- Older `cut`/`lcut` implementation retained as alternate sample; similar feature set but different array output semantics.
- - Shares parsing model (`cutpos`, `cutop`, `getlist`) with older assignment behavior.

### `sources/base-system/bash/examples/loadables/pathchk.c`

- Status: `OK`
- `pathchk` builtin validates pathname portability/validity and optional strict POSIX portability checks.
- - Option `-p` enables portable-char and POSIX minimum limit checks.

### `sources/base-system/bash/examples/loadables/print.c`

- Status: `OK`
- Ksh93-style `print` builtin clone for formatted and escaped output control.
- - Options include `-f format` (delegates to `printf_builtin`), `-u fd`, `-n`, raw modes `-r/-R`, etc.

### `sources/base-system/bash/examples/loadables/printenv.c`

- Status: `OK`
- Minimal `printenv` clone builtin.
- - No options; zero args prints exported environment list.

### `sources/base-system/bash/examples/loadables/push.c`

- Status: `OK`
- `push` builtin forks a child shell session that runs interactively until exit, then returns child status.
- - Uses `make_child`, adjusts shell vars (`SHLVL`, `$$`, `PPID`, `$!`), reinitializes job control/signals, enters `reader_loop`.

### `sources/base-system/bash/examples/loadables/realpath.c`

- Status: `OK`
- `realpath` builtin canonicalizes pathnames with optional existence checks, quiet mode, and array collection.
- - Options: `-a varname`, `-c`, `-q`, `-s` (dot-dot canonicalization without symlink resolution), `-v` verbose mapping.

### `sources/base-system/bash/examples/loadables/rm.c`

- Status: `OK`
- Implements a loadable `rm` builtin for Bash with support for file removal and recursive directory deletion (`-r`/`-R`), plus force mode (`-f`).
- - `rm_builtin(WORD_LIST *list)`: option parsing and main dispatch.

### `sources/base-system/bash/examples/loadables/rmdir.c`

- Status: `OK`
- Implements a simple loadable `rmdir` builtin that removes empty directories named on the command line.
- - `rmdir_builtin(WORD_LIST *list)`: validates options and iterates over directory arguments.

### `sources/base-system/bash/examples/loadables/seq.c`

- Status: `OK`
- Provides a loadable `seq` builtin that prints numeric sequences with integer and floating-point paths, optional format string, separator, and equal-width padding.
- - `seq_builtin(WORD_LIST *list)`: parses `-f`, `-s`, `-w` and positional numeric args.

### `sources/base-system/bash/examples/loadables/setpgid.c`

- Status: `OK`
- Implements a loadable `setpgid` builtin that exposes the `setpgid(2)` system call to shell scripts.
- - `setpgid_builtin(WORD_LIST *list)`: expects exactly two numeric args (`pid`, `pgrpid`).

### `sources/base-system/bash/examples/loadables/sleep.c`

- Status: `OK`
- Implements a loadable `sleep` builtin supporting fractional seconds and GNU-style interval expressions like `2m30s`.
- - `sleep_builtin(WORD_LIST *list)`: validates single non-option argument and sleeps.

### `sources/base-system/bash/examples/loadables/stat.c`

- Status: `OK`
- Implements a loadable `stat` builtin that gathers file metadata and writes it into a Bash associative array (default array name `STAT`).
- - `stat_builtin(WORD_LIST *list)`: parses `-A`, `-L`, `-l`, `-F`.

### `sources/base-system/bash/examples/loadables/strftime.c`

- Status: `OK`
- Implements a loadable `strftime` builtin that formats current or specified epoch seconds using `strftime(3)`.
- - `strftime_builtin(WORD_LIST *list)`: accepts `format [seconds]`.

### `sources/base-system/bash/examples/loadables/strptime.c`

- Status: `OK`
- Implements a loadable `strptime` builtin that parses date-time strings into epoch seconds, with optional explicit format and a large built-in fallback format list.
- - `strptime_builtin(WORD_LIST *list)`: supports `-f format`; otherwise attempts many common formats.

### `sources/base-system/bash/examples/loadables/sync.c`

- Status: `OK`
- Implements a loadable `sync` builtin that either calls global `sync()` or `fsync()` on each provided file.
- - `sync_builtin(WORD_LIST *list)`: no args => `sync()`, args => per-file `open` + `fsync`.

### `sources/base-system/bash/examples/loadables/tee.c`

- Status: `OK`
- Implements a loadable `tee` builtin that copies stdin to stdout and optionally to one or more files.
- - `tee_builtin(WORD_LIST *list)`: parses `-a` (append) and `-i` (ignore interrupts).

### `sources/base-system/bash/examples/loadables/template.c`

- Status: `OK`
- Provides a minimal template for authoring Bash loadable builtins, including optional load/unload hooks.
- - `template_builtin(WORD_LIST *list)`: skeletal option loop and usage/error return pattern.

### `sources/base-system/bash/examples/loadables/truefalse.c`

- Status: `OK`
- Implements builtin `true` and `false` commands returning fixed success/failure statuses.
- - `true_builtin(...)` returns `EXECUTION_SUCCESS`.

### `sources/base-system/bash/examples/loadables/tty.c`

- Status: `OK`
- Implements a loadable `tty` builtin that reports terminal name for stdin or silent-check mode.
- - `tty_builtin(WORD_LIST *list)`: parses `-s` for status-only output suppression.

### `sources/base-system/bash/examples/loadables/uname.c`

- Status: `OK`
- Implements a loadable `uname` builtin that prints selected system identity fields.
- - `uname_builtin(WORD_LIST *list)`: parses `-a -m -n -p -r -s -v`.

### `sources/base-system/bash/examples/loadables/unlink.c`

- Status: `OK`
- Implements a loadable `unlink` builtin to remove a single directory entry.
- - `unlink_builtin(WORD_LIST *list)`: requires one argument-like entry; runs `unlink()` on first word.

### `sources/base-system/bash/examples/loadables/whoami.c`

- Status: `OK`
- Implements a loadable `whoami` builtin that prints the current user name.
- - `whoami_builtin(WORD_LIST *list)`: rejects options/extra args, then prints `current_user.user_name`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
