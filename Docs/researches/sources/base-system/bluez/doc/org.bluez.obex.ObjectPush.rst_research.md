# File Research: sources/base-system/bluez/doc/org.bluez.obex.ObjectPush.rst

## Purpose
Defines `org.bluez.obex.ObjectPush1` client operations for file push and business-card workflows.

## Important Symbols / Config
- Methods: `SendFile`, `PullBusinessCard`, `ExchangeBusinessCards`.
- All transfer-producing methods return transfer object path plus initial properties.
- Empty target filename behavior supports auto-generated local temp file.

## Dependencies
- Runs on OBEX session configured for OPP target.
- Progress/status observed through `org.bluez.obex.Transfer1`.

## Integration Role
Implements classic OPP features used by phone/contact exchange utilities.

## Risks
- Business-card operations assume compatible remote support; fallback handling is required.
- Path handling for local files must prevent unsafe writes.

## Study Notes
- The API shape aligns with other OBEX interfaces, enabling shared transfer-monitoring code.
