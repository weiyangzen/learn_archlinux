# Research: sources/base-system/bluez/obexd/client/map.h

## Purpose
Declares MAP module lifecycle entry points.

## Important symbols/config
- `int map_init(void);`
- `void map_exit(void);`

## Dependencies
- None in header body.

## Integration role
Used by client manager module bootstrap.

## Risks
- None in header.

## Study notes
- MAP runtime behavior spans both `map.c` (client profile) and `mns.c` (event receiver plugin).
