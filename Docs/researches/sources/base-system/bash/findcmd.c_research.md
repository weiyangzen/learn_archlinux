# Research: sources/base-system/bash/findcmd.c

## Purpose
Implements Bash command/file lookup across `PATH`, including executable checks, command hashing integration, fallback behavior, and completion-style match iteration.

## Important symbols/config
- `file_status`, `executable_file`, `is_directory`, `executable_or_directory`: canonical file capability checks using `stat`, `eaccess/access`, and mode bits.
- `search_for_command`: main resolver with hash-table fast path, POSIX/path-mode handling, and optional hash insertion (`CMDSRCH_*`).
- `find_user_command_in_path`, `find_in_path_element`: core PATH scanning engine with `FS_*` behavior from `general.h`.
- `check_hashed_filenames`, `dot_found_in_search`, static `file_to_lose_on`: policy/state globals influencing fallback and hashing safety.
- `execignore` + `setup_exec_ignore` + `exec_name_should_ignore`: `EXECIGNORE` blacklist filtering.

## Dependencies
- Shell/core: `shell.h`, `execute_cmd.h`, `flags.h`, `pathexp.h`, `general.h` macros.
- Hash layer: `hashlib.h`, `hashcmd.h` (`phash_*`).
- Pattern/expansion: `glob/strmatch.h`, `bash_tilde_expand`, `extract_colon_unit`.

## Integration role
This is the execution path resolver used before launching external commands and for `PATH`-based file discovery (`find_path_file`). It coordinates with temporary env vars, POSIX mode, and command hashing policy.

## Risks
- TOCTOU between status checks and execution remains possible.
- Multiple file-scope mutable globals (`file_to_lose_on`, `dot_found_in_search`) are non-reentrant.
- Behavior differences across `HAVE_EACCESS`, `AFS`, platform branches can diverge subtly.

## Study notes
Track `FS_EXEC_PREFERRED` semantics: resolver may return a non-executable fallback when no executable exists. Also note `absolute_program` shortcut bypasses PATH/hash.
