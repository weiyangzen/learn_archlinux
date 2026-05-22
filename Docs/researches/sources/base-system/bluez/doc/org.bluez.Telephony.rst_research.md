# File Research: sources/base-system/bluez/doc/org.bluez.Telephony.rst

## Purpose
Defines experimental `org.bluez.Telephony1` Audio Gateway call-control API for HFP telephony operations.

## Important Symbols / Config
- Outgoing call: `Dial(uri)` with URI scheme rules and number character constraints.
- Call handling: `SwapCalls`, `ReleaseAndAnswer`, `ReleaseAndSwap`, `HoldAndAnswer`, `Hangup*`, `CreateMultiparty`, `SendTones`.
- Properties expose link/call state and indicators: `State`, `Service`, `Signal`, `Roaming`, `BattChg`, `OperatorName`, `InbandRingtone`, `SupportedURISchemes`.

## Dependencies
- Tied to HFP AG stack and modem/network backends.
- Example tooling: `bluetoothctl-telephony(1)`.

## Integration Role
Provides higher-level telephony command surface above raw AT exchange.

## Risks
- Marked experimental; interface stability is weaker.
- GSM state rules can invalidate commands depending on active/held/waiting mix.
- URI/DTMF input validation errors are common integration failures.

## Study Notes
- `Dial` may auto-hold existing active call on success; call state machines must model this transition.
