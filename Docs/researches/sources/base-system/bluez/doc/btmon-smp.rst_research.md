# Research: sources/base-system/bluez/doc/btmon-smp.rst

## Purpose
Documents SMP pairing analysis in btmon, including phase breakdown, Secure Connections vs Legacy flows, key distribution, failure reasons, and reconnect expectations.

## Important symbols/config
- SMP phases:
  - Phase 1: Pairing Request/Response capability exchange.
  - Phase 2: Authentication (SC public key/DHKey or legacy confirm/random).
  - Phase 3: Key distribution (IRK/Identity, or legacy LTK/EDIV/Rand).
- Key auth flags: SC, MITM, CTKD indicators.
- Failure opcode: `Pairing Failed (0x05)` with reason map (`0x01`..`0x0e`).

## Dependencies
- L2CAP fixed CID `0x0006`/`0x0007` transport.
- HCI encryption transition events (`Encryption Change`).
- Bond persistence on both peers.

## Integration role
Core security-layer reference for interpreting why connections succeed/fail under authentication and encryption requirements.

## Risks
- IO capability mismatch can force weaker association models or hard fail.
- Lost bonds produce unnecessary re-pairing and user friction.
- SC/legacy path confusion can hide downgrade or policy problems.

## Study notes
- Explicit heuristic: presence of `Pairing Public Key` means SC path.
- Good operational guidance for detecting re-pairing regressions on reconnect.
