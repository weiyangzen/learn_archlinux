# Research: sources/base-system/bash/examples/loadables/stat.c

## Purpose
Implements a loadable `stat` builtin that gathers file metadata and writes it into a Bash associative array (default array name `STAT`).

## Important symbols/config
- `stat_builtin(WORD_LIST *list)`: parses `-A`, `-L`, `-l`, `-F`.
- `getstat()`: handles `/dev/fd/N` specially with `fstat`; otherwise `stat`/`lstat`.
- `loadstat()`: iterates `arraysubs[]` and binds key/value pairs.
- Value builders: `statval()`, `statmode()`, `statperms()`, `octalperms()`, `stattime()`, `statlink()`.
- Key schema (`arraysubs`): `name`, `device`, `inode`, `type`, `nlink`, `uid`, `gid`, `rdev`, `size`, `atime`, `mtime`, `ctime`, `blksize`, `blocks`, `link`, `perms`.
- Compiles feature path only when `ARRAY_VARS` is enabled.

## Dependencies
- Bash internals: array variable APIs (`find_or_make_array_variable`, `bind_assoc_variable`), identifier validation, getopt framework.
- POSIX/libc: `stat/lstat/fstat`, `readlink`, time formatting with `strftime/localtime`.
- Platform macros from `posixstat.h` and file-type macros (`S_IS*`).

## Integration role
Acts as a shell-native metadata extraction primitive for scripts needing structured file state without parsing external `stat` command output.

## Risks
- Writes/overwrites associative array contents; can clobber expected variable state.
- Long-format time output depends on locale/timezone and caller-provided `-F` format correctness.
- Symlink and permission interpretation is platform-dependent for niche file types.

## Study notes
- `-L` here means "operate on links themselves" (lstat path), opposite naming from some other tools.
- If Bash lacks associative arrays, builtin fails with explicit "arrays not available".
