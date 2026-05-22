# group.c Research

## Purpose
Implements allocation and cleanup for package group objects.

## Important Symbols And Config
- `_alpm_group_new`
- `_alpm_group_free`

## Dependencies
- `group.h`, `alpm_list`, utility macros.

## Integration Role
- Used by group cache generation in database layer.

## Risks
- Frees group list nodes but not package payloads by design.

## Study Notes
- Simple helper with clear ownership semantics.
