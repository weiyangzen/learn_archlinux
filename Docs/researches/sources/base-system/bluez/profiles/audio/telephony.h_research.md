# Research: sources/base-system/bluez/profiles/audio/telephony.h

## Purpose
Defines telephony/call state enums, callback vtable, object structs, and lifecycle/state APIs used by telephony profile implementations.

## Important Symbols / Config
- Enums:
  - `connection_state` (`CONNECTING`, `SESSION_CONNECTING`, `CONNECTED`, `DISCONNECTING`).
  - `call_state` (`ACTIVE`, `HELD`, `DIALING`, `ALERTING`, `INCOMING`, `WAITING`, `RESPONSE_AND_HOLD`, `DISCONNECTED`).
- Callback vtable `telephony_callbacks`:
  - Telephony ops (dial/swap/hold/hangup/etc.) and per-call ops (`call_answer`, `call_hangup`).
- Struct declarations:
  - `struct telephony` opaque externally.
  - `struct call` concrete with line/name/state fields and pending message slot.
- API surface includes object construction/registration, getters, property setters, and call object state mutation.

## Dependencies
- DBus types (`DBusMessage`, `DBusConnection`) in callback signatures.
- Bluetooth address type `bdaddr_t` and BlueZ service/device refs.

## Integration Role
- Core contract for any BlueZ component that exposes telephony behavior to D-Bus clients via this abstraction.

## Risks / Edge Cases
- Exposed `struct call` internals increase coupling; external mutation outside helper functions could violate emission semantics.
- Callback implementations must return correct D-Bus replies/errors to preserve async method behavior.

## Study Notes
- Use this header as the authoritative checklist when wiring a new telephony backend module.
