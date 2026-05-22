# File Research: sources/base-system/bash/lib/sh/tmpfile.c

## Purpose
Creates temporary names/files/directories for shell internals with portability and basic race-resistance mechanisms.

## Important Symbols/Config
- Name/file/dir APIs: `sh_mktmpname`, `sh_mktmpfd`, `sh_mktmpfp`, `sh_mktmpdir`
- Directory selection: `get_tmpdir`, `get_sys_tmpdir`
- Randomization helpers/state: `sh_seedrand`, `filenum`, `ntmpfiles`
- Feature gates: `USE_MKSTEMP`, `USE_MKDTEMP`, `USE_MKTEMP`, `USE_URANDOM32`

## Dependencies
- Filesystem calls: `open`, `mkstemp`, `mkdtemp`, `mkdir`, `unlink`, `lstat/stat`
- Shell env/file helpers: `get_string_value("TMPDIR")`, `file_iswdir`, `get_urandom32`

## Integration Role
Central temp-object factory used by shell features that need scratch storage.

## Risks
- Security posture depends on available APIs; `mktemp` fallback is weaker than `mkstemp/mkdtemp`.
- Global mutable counters/state are process-wide.

## Study Notes
Audit platform config paths first; behavior differs substantially by compile-time feature set.
