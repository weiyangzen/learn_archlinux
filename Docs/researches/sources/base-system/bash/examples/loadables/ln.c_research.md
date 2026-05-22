# Research: sources/base-system/bash/examples/loadables/ln.c

## Purpose
`ln` builtin for hard/symbolic link creation with limited option set.

## Important Symbols/Config
- Flags: `-f` unlink destination, `-s` symlink mode, `-n/-h` do not follow destination symlink.
- `dolink` handles destination-directory expansion, optional unlink, and chosen link syscall.
- `mkdirpath` helper builds destination path when linking into directory.

## Dependencies
- `stat/lstat`, `link/symlink/unlink`, Bash option parsing and diagnostics.

## Integration Role
Shell-native linking command for reduced process overhead.

## Risks
- Behavior is narrower than full GNU `ln`; fallback mechanics are absent here.
- Race windows exist between existence checks and operations.

## Study Notes
Demonstrates conditional syscall dispatch through function pointer `linkfn`.
