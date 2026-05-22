# Research: sources/base-system/btrfs-progs/VERSION

## Purpose
Stores project version identifier consumed by release/build tooling.

## Important Symbols/Config
- Current value: `v7.0`.

## Dependencies
- Referenced by packaging/release scripts and potentially help/version output generation.

## Integration Role
Single-source version marker aligned with top changelog entry (`btrfs-progs-7.0`).

## Risks
- Version drift between this file, tags, and `CHANGES` can confuse downstream packaging.

## Study Notes
Tiny file but high release impact; should be updated atomically with changelog/tagging.
