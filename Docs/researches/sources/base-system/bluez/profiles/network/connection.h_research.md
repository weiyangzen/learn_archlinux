# Research: `sources/base-system/bluez/profiles/network/connection.h`

## Purpose
Declares the service integration API for network connection handling in the BlueZ network profile.

## Important Symbols
- `int connection_register(struct btd_service *service);`
- `void connection_unregister(struct btd_service *service);`
- `int connection_connect(struct btd_service *service);`
- `int connection_disconnect(struct btd_service *service);`

## Dependencies
- Depends on `struct btd_service` from BlueZ service layer.
- Implemented by `connection.c`, consumed by `manager.c` via profile callbacks.

## Integration Role
Header defines how PAN profile entries delegate per-device lifecycle and connect/disconnect operations to the connection module.

## Risks and Observations
- Contract is narrow and does not document ownership or callback sequencing; readers must inspect `connection.c` for operational semantics.

## Study Notes
- This file is intentionally thin; key behavior lives entirely in implementation and profile registration wiring.
