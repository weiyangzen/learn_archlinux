# Research: sources/base-system/bluez/test/exchange-business-cards

## Purpose
Tiny OBEX Object Push example for exchanging vCards with a peer.

## Important Symbols / Config
- Creates OBEX session with target `OPP` via `org.bluez.obex.Client`.
- Calls `ObjectPush.ExchangeBusinessCards(local_file, remote_file)`.

## Dependencies
- `dbus.SessionBus()` and running `obexd` (`org.bluez.obex`).

## Integration Role
- Minimal quick-start utility for OPP business card exchange path.

## Risks / Caveats
- No callback/error handling and no session cleanup logic.
- CLI validation only checks arg count.

## Study Notes
Good for confirming end-to-end session creation semantics with minimal code.
