# Research: sources/base-system/acl/test/getfacl-recursive.test

## Purpose
Checks recursive path handling of `getfacl` under symlink topologies, comparing physical (`-P`), default, and logical (`-L`) traversal modes.

## Important Symbols / Config
- Constructs nested tree with symlink from `1/2/link` to `1/link`.
- Core invocations: `getfacl -P -R`, `getfacl -R`, `getfacl -R -L` across subpaths and root path.
- Output normalization via helper `sort-getfacl-output`.
- Uses `%TUSER` / `%TGROUP` substitutions from harness.

## Dependencies
- `getfacl`, shell mkdir/touch/ln, custom sorter script.
- Harness variable substitution and deterministic sorting.

## Integration Role
Regression safety net for recursion/link-following behavior, including avoidance of missing/duplicate traversal artifacts.

## Risks
- Subtle filesystem symlink behavior or tool version changes can shift expected file list.
- Path ordering depends on sorter splitting by blank records.

## Study Notes
- Demonstrates explicit expected differences between `-P` and `-L` in link expansion depth.
