# Research: sources/base-system/bash/lib/glob/glob.c

## Purpose
`glob.c` is the top-level pathname expansion engine for Bash filename globbing. It expands patterns into matched path vectors, handles recursive directory traversal (including `**`), and coordinates quoting, dotfile rules, and directory/file filtering.

## Important symbols/config
- Global behavior knobs:
- `noglob_dot_filenames`, `glob_ignore_case`, `glob_always_skip_dot_and_dotdot`.
- Core APIs: `glob_pattern_p`, `glob_vector`, `glob_filename`.
- Internal flags from `glob.h` (`GX_*`) drive modes like `GX_MARKDIRS`, `GX_MATCHDIRS`, `GX_GLOBSTAR`, `GX_ALLDIRS`, `GX_NULLDIR`.
- Includes `glob_loop.c` twice (single-byte and wide) for pattern-detection helpers.
- Key helpers: `skipname`/`mbskipname`, `glob_testdir`, `glob_dir_to_array`, `finddirs`, `dequote_pathname` variants.

## Dependencies
- Filesystem APIs: `opendir/readdir/stat/lstat`.
- Shell/runtime integration: `interrupt_state`, `terminating_signal`, `QUIT`, pending trap handling.
- Matcher backend: `strmatch()` and `FNM_*` flags.
- Path utilities: `sh_makepath`, multibyte helpers from `shmbutil` and `xdupmbstowcs`.

## Integration role
- Bridges shell tokenized patterns to concrete filesystem traversal and returned argv-like vectors.
- Implements Bash-specific behavior beyond libc `glob()`: extglob awareness in directory scanning, globstar recursion policy, symlink handling in `**`, dot/dotdot safeguards, and quote removal.

## Risks
- Recursive expansion (`**`, nested extglobs) can be expensive in deep trees.
- Multiple memory allocation paths with mixed `alloca`/`malloc` increase complexity; interruption paths require careful cleanup.
- Locale + multibyte fallback logic can change matching outcomes between environments.

## Study notes
- `glob_filename` is the orchestration function; `glob_vector` handles one directory level.
- The `GX_ALLDIRS|GX_ADDCURDIR` path is central to globstar behavior and duplicate-avoidance logic.
- Error signaling uses sentinel `&glob_error_return`, not only `NULL`.
