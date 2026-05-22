# Research: sources/base-system/bash/examples/loadables/fdflags.c

## Purpose
`fdflags` builtin to inspect and modify open file descriptor flags inside the shell process.

## Important Symbols/Config
- Flag map table `file_flags[]` bridges human names (`append`, `cloexec`, etc.) to `O_*` bits.
- `-s` parses `+flag,-flag` specs (`parseflags`), `-v` toggles verbose display.
- `getflags` combines `F_GETFD` and `F_GETFL`; `setone` applies CLOEXEC separately via `F_SETFD`.
- `getmaxfd` scans max open descriptors when no fd args are supplied.

## Dependencies
- `fcntl`, `getdtablesize`, Bash argument parsing and write-status handling.

## Integration Role
Low-level debugging/tuning tool for descriptor state in advanced Bash scripts.

## Risks
- Cross-platform variability of `O_*` constants; fallback bit hacks may not map perfectly everywhere.
- Parsing uses `strtok` on mutable option string.

## Study Notes
Strong example of exposing kernel fd metadata through shell builtin APIs.
