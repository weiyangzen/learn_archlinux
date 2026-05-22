# Research: sources/base-system/bluez/doc/l2ping.rst

## Purpose
Manual for `l2ping`, an L2CAP echo diagnostic tool for reachability and payload verification.

## Important symbols/config
- Core controls: interface selection (`-i`), packet size (`-s`), count (`-c`), timeout (`-t`), delay (`-d`).
- Stress/behavior flags: flood (`-f`), reverse ping (`-r`), verify response payload (`-v`).
- Target input format: Bluetooth MAC (`bd_addr`) in colon-hex notation.

## Dependencies
- Active local Bluetooth adapter.
- Remote device responsiveness to L2CAP echo behavior.

## Integration role
Quick low-level connectivity sanity check before deeper profile/protocol debugging.

## Risks
- `-f` can be disruptive on constrained links/devices.
- Payload verification is non-mandatory per spec behavior, so `-v` failures are not always stack defects.

## Study notes
- Lightweight first-line diagnostic for timeout/latency issues.
- Reverse mode useful for specific interoperability testing scenarios.
