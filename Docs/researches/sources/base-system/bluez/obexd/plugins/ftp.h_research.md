# Research: sources/base-system/bluez/obexd/plugins/ftp.h

## Purpose
Public function declarations for FTP plugin operations, enabling wrappers (notably PCSuite) to delegate behavior.

## Important symbols/config
- Session lifecycle: `ftp_connect`, `ftp_disconnect`.
- Request handlers: `ftp_get`, `ftp_chkput`, `ftp_put`, `ftp_setpath`, `ftp_action`.

## Dependencies
- Depends on `struct obex_session` definitions from OBEX headers.

## Integration role
- Used by `pcsuite.c` to re-expose FTP semantics under Nokia-specific service identity.

## Risks
- No opaque type declaration for `ftp_session`; wrappers pass the returned pointer blindly.

## Study notes
- This header is purely an adapter surface, not a standalone module.
