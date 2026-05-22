# Research: sources/base-system/bash/support/fixlinks

## Purpose
Creates or removes source-tree link unification based on a link map (default `support/SYMLINKS`).

## Important symbols/config
- Options:
  - `-s <srcdir>` source root
  - `-u` unfix mode (replace links with copied real files)
  - `-h` force hardlinks
- Auto-detects whether symlinks are supported using temporary probe.
- Reads map lines `name target`, ignores comment lines.

## Dependencies
- Shell utilities: `mktemp`, `ln`, `rm`, `cp`, `expr`.
- Link map format as provided by `SYMLINKS`.

## Integration role
Repository maintenance helper to enforce single-source file layout and optionally materialize full copies.

## Risks
- Operates destructively on mapped target paths (`rm -f $name` before recreate).
- Relative path assumptions in map must match current directory context.
- `-u` copies from `$dirname/$target`; incorrect map can propagate wrong files.

## Study notes
- Best run from project root or with explicit `-s`.
- Pair with version control checks to review link mutations.
