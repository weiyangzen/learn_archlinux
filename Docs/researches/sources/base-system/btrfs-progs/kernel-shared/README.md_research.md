# Research: sources/base-system/btrfs-progs/kernel-shared/README.md

## Purpose
This file is a synchronization ledger for `kernel-shared/` code in btrfs-progs, tracking which files are fully synced from kernel, partially synced, local-modified, TODO, or not needed.

## Important Symbols / Config
- No code symbols; content is status bullets.
- Distinguishes progress states: `done`, `partial`, `todo`, `not needed`, and notes `local changes`.
- Notes UAPI scope: `uapi/btrfs.h`, `uapi/btrfs_tree.h`.

## Dependencies
- Human process dependency: contributors use it to prioritize sync work.
- Implicit dependency on the real file set under `kernel-shared/`.

## Integration Role
Acts as maintenance metadata for the kernel/userspace parity effort. It helps reviewers understand why adjacent files differ from upstream kernel behavior.

## Risks
- Can become stale and mislead maintainers if not updated with code changes.
- "partial"/"todo" labels may hide behavior drift in correctness-critical code.

## Study Notes
- Useful entry point before reading implementation files.
- Cross-check listed statuses against actual code before assuming feature completeness.
