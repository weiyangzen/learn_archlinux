# pkghash.c Research

## Purpose
Implements package hash table with list iteration support, including resize, add/remove, and lookup behavior.

## Important Symbols And Config
- `_alpm_pkghash_create`, `_alpm_pkghash_add`, `_alpm_pkghash_add_sorted`, `_alpm_pkghash_remove`, `_alpm_pkghash_find`, `_alpm_pkghash_free`.
- Prime bucket growth list and linear probing (`stride = 1`).
- Load thresholds: initial load factor and max load factor.

## Dependencies
- `pkghash.h`, `util.h`, and list helpers (`join`, `mmerge`, removal APIs).

## Integration Role
- Primary index for db package caches, combining fast name lookup with list traversal.

## Risks
- Open-addressing delete repair is subtle; errors can break probe-chain reachability.
- Rehash failure paths must be handled to avoid cache inconsistency.

## Study Notes
- Each occupied bucket points to a list node also linked into global package list.
- Remove path updates both hash table and list while repairing potential holes.
