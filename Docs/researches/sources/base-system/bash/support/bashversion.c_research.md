# Research: sources/base-system/bash/support/bashversion.c

## Purpose
Small CLI utility that prints selected bash version metadata in multiple formats.

## Important symbols/config
- Compile path switch: `#ifndef CROSS_COMPILING` uses `config.h`, otherwise `buildconf.h`.
- Option flags bitmask:
  - `RFLAG` release major component
  - `VFLAG` version minor component
  - `MFLAG` `MACHTYPE`
  - `PFLAG` patch level
  - `SFLAG` short version string (default)
  - `LFLAG` long version
  - `XFLAG` extended version
- External symbols/functions: `dist_version`, `patch_level`, `shell_version_string()`, `show_shell_version(int)`.

## Dependencies
- Bash internal headers: `version.h`, `conftypes.h`.
- Standard libc (`getopt`, `strchr`, etc.).

## Integration role
Convenience introspection binary for build/packaging scripts and diagnostics that need parsed version components.

## Risks
- Uses fixed local buffer `char dv[128]`; safe for expected version strings but assumes bounded `dist_version` length.
- Behavior is strictly one-output-mode because branch chain is `if/else if`.

## Study notes
- Helpful when scripting version checks without running interactive shell startup.
- Cross-compile branch indicates this program is intended for both host/build contexts.
