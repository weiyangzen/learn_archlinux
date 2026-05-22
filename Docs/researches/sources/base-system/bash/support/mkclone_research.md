# Research: sources/base-system/bash/support/mkclone

## Purpose
Creates a clone tree by linking files listed in a MANIFEST from source directory into a target directory; can use symlinks or hardlinks.

## Important symbols/config
- Options:
  - `-m manifest`, `-s srcdir`, `-v`, `-d` (debug/echo), `-h` (hardlinks)
- Reads manifest rows: `fname type mode` where `type` is `d` (dir) or `f` (file).
- Auto-detects symlink support with temporary probe.
- Special post-step copies `parser-built`, `y.tab.c`, `y.tab.h`.

## Dependencies
- Requires `bash` (`#!/bin/bash`) and `getopts`.
- External tools: `mktemp`, `ln`, `cp`, `mkdir`.
- Depends on source `MANIFEST` schema.

## Integration role
Developer convenience for creating lightweight working clones of bash source layout.

## Risks
- Manifest-driven operations can fail silently for malformed entries beyond warning.
- Uses relative source paths inside subshell `cd`, sensitive to invocation directory assumptions.

## Study notes
- Good for workspace replication without full copies.
- `-d` mode is useful to preview link operations before mutating filesystem.
