# Research: sources/base-system/bluez/obexd/client/bip.h

## Purpose
Minimal module header declaring BIP client lifecycle hooks.

## Important symbols/config
- `int bip_init(void);`
- `void bip_exit(void);`

## Dependencies
- None beyond standard C declarations.

## Integration role
Imported by `manager.c` module loader to initialize/teardown BIP support.

## Risks
- None in header itself; behavior entirely in `bip.c`.

## Study notes
- Mirrors pattern used by other OBEX client feature modules (OPP/FTP/MAP/PBAP/SYNC).
