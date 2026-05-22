# Research: sources/base-system/bash/findcmd.h

## Purpose
Public interface for command/path search helpers implemented in `findcmd.c`.

## Important symbols/config
- Search flags: `CMDSRCH_HASH`, `CMDSRCH_STDPATH`, `CMDSRCH_TEMPENV` control hash use and path source.
- API exports: `search_for_command`, `find_user_command`, `find_in_path`, `find_path_file`, `path_value`, `user_command_matches`.
- Status APIs: `file_status`, `executable_file`, `is_directory`, `executable_or_directory`.
- Globals: `dot_found_in_search`, `check_hashed_filenames`.
- `setup_exec_ignore` hook for `EXECIGNORE` initialization.

## Dependencies
- Includes only `stdc.h`; relies on broader Bash type/config context from includers.

## Integration role
Defines the contract consumed by parser/execution/command-completion paths for command lookup and filesystem eligibility checks.

## Risks
- Exposed mutable globals can create hidden coupling.
- Flag combinations (`CMDSRCH_*`) need careful caller discipline to avoid incorrect hashing/path behavior.

## Study notes
Use this header as the map of stable lookup entry points; detailed semantics (fallback rules, hash invalidation) live in `findcmd.c`.
