# Research: `sources/base-system/bluez/profiles/audio/hfp-hf.c`

## Purpose
`hfp-hf.c` implements the HFP Hands-Free (HF) side behavior in BlueZ audio profiles, handling AT command exchanges, indicator/status tracking, call control actions, and SCO audio-session coordination for classic Bluetooth telephony integration.

## Important symbols/config
- HF session structure containing RFCOMM/SCO linkage, AG indicator cache, and call state.
- AT command handlers/parsers for:
  - service level connection sequence
  - indicator query/enable flow
  - call control operations (answer/hangup/dial/redial/DTMF per supported features)
- Feature bit negotiation constants for HF/AG compatibility.
- Event callbacks for transport connected/disconnected and state updates to upper layers.

## Dependencies
- RFCOMM transport and SCO audio plumbing in BlueZ.
- Shared telephony/audio control abstractions, possibly intersecting with `control.c`.
- Profile manager registration and D-Bus publication for external consumers.

## Integration role
- Classic Bluetooth telephony endpoint module that coexists with LE Audio profile stack.
- Provides hands-free call-control and call-audio lifecycle management for headsets/hands-free devices.

## Risks and maintenance concerns
- AT parser resilience: malformed/partial AG responses can corrupt state machine progression.
- Call-state synchronization errors can cause user-visible mismatches (stuck active call, missing ring state).
- SCO setup/teardown races can leak transport resources or cause one-way-audio edge cases.

## Study notes
- Build a command/response timeline for SLC establishment and common call scenarios.
- Validate behavior across AG variants; vendor AT quirks are common in HFP interoperability.

