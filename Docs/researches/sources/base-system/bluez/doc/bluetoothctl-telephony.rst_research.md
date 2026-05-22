# Research: sources/base-system/bluez/doc/bluetoothctl-telephony.rst

- Purpose: Telephony submenu reference for HFP-like call control in `bluetoothctl`.
- Important symbols/config: `list`, `show`, `select`, `dial`, `hangup-all`, `list-calls`, `show-call`, `answer`, `hangup`.
- Dependencies: `org.bluez.Telephony(5)` and `org.bluez.Call(5)` interfaces and active gateway/call objects.
- Integration role: Call-plane control bridge between local CLI and remote audio gateway call states.
- Risks: Wrong call object path selection can target unintended calls; multi-device gateway contexts require explicit `select` discipline.
- Study notes: Prefer listing gateways/calls before acting, especially in concurrent call scenarios.
