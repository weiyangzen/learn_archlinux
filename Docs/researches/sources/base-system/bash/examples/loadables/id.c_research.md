# Research: sources/base-system/bash/examples/loadables/id.c

## Purpose
Implements POSIX-like `id` builtin with user/group identity output modes.

## Important Symbols/Config
- Flag mask model (`ID_ALLGROUPS`, `ID_GIDONLY`, `ID_USENAME`, `ID_USEREAL`, `ID_USERONLY`).
- `inituser` selects current or named user identity baseline.
- Printers: `id_pruser`, `id_prgrp`, `id_prgroups`, `id_prall`.

## Dependencies
- passwd/group database calls (`getpwuid`, `getgrgid`, `getpwnam`) and Bash group array helper.

## Integration Role
Avoids external `id` command for identity introspection in scripts.

## Risks
- Source explicitly marks supplementary groups for arbitrary other users as unimplemented.
- Some formatting/details differ from GNU coreutils `id`.

## Study Notes
Good example of option-combination validation and multiple output mode dispatch.
