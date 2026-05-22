# Research: sources/base-system/bluez/obexd/client/ftp.h

## Purpose
Declares FTP module lifecycle hooks.

## Important symbols/config
- `int ftp_init(void);`
- `void ftp_exit(void);`

## Dependencies
- None in header body.

## Integration role
Called by `manager.c` module bootstrap/shutdown.

## Risks
- None in header.

## Study notes
- FTP and PCSuite driver registration is implemented inside `ftp_init()`.
