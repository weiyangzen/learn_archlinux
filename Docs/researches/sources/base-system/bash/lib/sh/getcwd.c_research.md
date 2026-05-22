# Research: sources/base-system/bash/lib/sh/getcwd.c

## Purpose
Fallback `getcwd` implementation for systems lacking reliable libc `getcwd`.

## Important symbols/config
- Compiled only when `!HAVE_GETCWD`.
- Walks up directory tree (`..`) using `stat`/`readdir`, reconstructing absolute path backwards.
- Supports platforms without useful `dirent.d_fileno` via `_path_checkino` helper.
- Handles deep hierarchies by dynamically growing `dotlist` and path buffer.

## Dependencies
- `opendir/readdir/lstat/stat`, `sh_makepath`, allocation utilities.

## Integration role
Ensures shell can resolve current directory in constrained/legacy environments.

## Risks
- Complex control flow with multiple allocation/error paths.
- Susceptible to races if filesystem mutates during traversal.

## Study notes
Algorithm is inode/device based, not string-based, improving robustness versus naive `..` concatenation.
