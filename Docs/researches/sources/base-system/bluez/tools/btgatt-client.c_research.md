# Research: sources/base-system/bluez/tools/btgatt-client.c

## Purpose
Interactive LE GATT client over ATT fixed channel with command-driven discovery/read/write/notify/security operations.

## Important Symbols and Config
- Core object: `struct client` (`bt_att`, `gatt_db`, `bt_gatt_client`, reliable session id).
- Console command table includes `services`, read/write variants, notify registration, security controls, and discovery helpers.
- Transport: `l2cap_le_att_connect()` with configurable adapter, dst addr/type, security, MTU.
- Retry policy toggle: `set-security-retry` controls post-security-error retry behavior.

## Dependencies
- BlueZ shared ATT/GATT layers (`att.h`, `gatt-client.h`, `gatt-helpers.h`, `gatt-db.h`).
- Linux LE L2CAP ATT CID socket.

## Integration Role
- Primary developer troubleshooting tool for remote GATT servers and ATT procedure behavior.

## Risks
- Manual command parsing (`strtol`, custom tokenization) is permissive and error-prone for malformed input.
- Long/reliable write workflows depend on session-id discipline and can be misused.
- Security settings and signing key operations can alter session behavior in subtle ways.

## Study Notes
- Prints discovered db at ready callback and updates on Service Changed indications.
- Supports both request/response writes and write without response/signed write.
- Includes direct ATT discovery helpers beyond db-cached service list.
