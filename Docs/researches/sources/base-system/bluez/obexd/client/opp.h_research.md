# Research: sources/base-system/bluez/obexd/client/opp.h

## Purpose
Declares OPP module lifecycle functions.

## Important symbols/config
- `int opp_init(void);`
- `void opp_exit(void);`

## Dependencies
- None in header body.

## Integration role
Invoked by client manager module table.

## Risks
- None in header.

## Study notes
- All ObjectPush D-Bus API details are in `opp.c`.
