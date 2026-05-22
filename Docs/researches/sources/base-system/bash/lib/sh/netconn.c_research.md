# Research: sources/base-system/bash/lib/sh/netconn.c

## Purpose
Detects whether an fd refers to a socket/network connection.

## Important symbols/config
- `isnetconn(int fd)`:
  - preferred path: `getpeername` result/errno classification.
  - SVR4 fallback: infer from `fstat` type (`S_ISCHR`) with tty/fifo exclusions.
  - other fallback: `S_ISSOCK` via `fstat` where available.

## Dependencies
- Socket APIs and platform feature macros.

## Integration role
Used by redirection and runtime logic needing special-case handling for network descriptors.

## Risks
- Heuristic branches vary significantly by platform; may misclassify on niche systems.

## Study notes
Comment explicitly ties include conditions to runtime branch conditions to avoid mismatched availability.
