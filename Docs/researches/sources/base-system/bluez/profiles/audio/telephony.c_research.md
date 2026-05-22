# Research: sources/base-system/bluez/profiles/audio/telephony.c

## Purpose
Implements D-Bus interfaces for telephony control/state exposure in BlueZ audio (`org.bluez.Telephony1` and per-call `org.bluez.Call1`), delegating call control operations to injected callback handlers.

## Important Symbols / Config
- Interfaces:
  - `TELEPHONY_INTERFACE` methods: `Dial`, `SwapCalls`, `ReleaseAndAnswer`, `ReleaseAndSwap`, `HoldAndAnswer`, `HangupAll`, `CreateMultiparty`, `SendTones`.
  - `TELEPHONY_CALL_INTERFACE` methods: `Answer`, `Hangup`.
- Stateful structs:
  - `telephony`: service/device refs, src/dst addresses, supported URI schemes, connection state, signal/service/roaming/battery/operator/inband-ringtone properties.
  - `call`: index/path plus line/incoming/name/multiparty/state.
- Property emission model:
  - Setter functions (`telephony_set_*`, `telephony_call_set_*`) mutate state and emit property-changed signals only on value transitions.
- Registration:
  - `telephony_register_interface` and `telephony_call_register_interface` validate callback presence before D-Bus interface registration.

## Dependencies
- BlueZ core service/device/profile utilities.
- GLib + gdbus wrapper.
- Callback contract from `telephony.h` (backend-provided operation handlers).

## Integration Role
- Serves as generic telephony D-Bus facade while backend logic (HFP/HF/AG domain) is provided by `telephony_callbacks`.
- Offers reusable helpers for profile modules to manage telephony/call object lifecycle and state publication.

## Risks / Edge Cases
- `telephony_new_call` has an unused `user_data` parameter; API may be evolving and can confuse integrators.
- `call_answer`/`call_hangup` assume callback pointers are valid once interface registered; missing runtime guards there.
- URI scheme list does not deduplicate inputs; repeated add calls can create duplicate entries.

## Study Notes
- Understand this file as a state+DBus adapter layer; protocol specifics are intentionally out-of-file.
- When debugging UI/client sync issues, inspect setter call paths and property emission conditions first.
