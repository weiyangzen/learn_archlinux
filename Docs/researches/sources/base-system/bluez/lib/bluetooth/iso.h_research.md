# Research: sources/base-system/bluez/lib/bluetooth/iso.h

## Purpose
Defines Bluetooth ISO socket address structures and basic defaults for isochronous transport usage.

## Important Symbols and Config
- Defaults: `ISO_DEFAULT_MTU`, `ISO_MAX_NUM_BIS`.
- Broadcast addressing: `struct sockaddr_iso_bc` with SID and BIS list.
- Socket address: `struct sockaddr_iso` with optional flexible array `iso_bc[]` for broadcast parameters.

## Dependencies
- Uses `bdaddr_t` and `sa_family_t`; expects inclusion in socket-oriented Bluetooth code.

## Integration Role
- ABI contract for user-space applications configuring ISO unicast/broadcast socket endpoints.
- Supports LE Audio and broadcast isochronous patterns where BIS selection matters.

## Risks
- Flexible array usage requires careful allocation sizing.
- BIS count/content must match controller capability and kernel expectations.

## Study Notes
- Small header but strategically important for newer LE Audio transport layers.
