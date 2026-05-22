# pkghash.h Research

## Purpose
Declares package hash-table structure and public internal operations.

## Important Symbols And Config
- Struct fields: `hash_table`, `list`, bucket/entry counts, resize limit.
- APIs: create/add/add_sorted/remove/free/find.
- Include guard: `ALPM_PKGHASH_H`.

## Dependencies
- Includes `alpm.h`, `alpm_list.h`, `stdlib.h`.

## Integration Role
- Shared cache primitive used by db implementations.

## Risks
- Ownership boundaries between container nodes and package payloads must remain clear.

## Study Notes
- Header explicitly states dual goals: fast lookup and easy iteration.
