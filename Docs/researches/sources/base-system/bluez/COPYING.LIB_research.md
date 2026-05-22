# Research: sources/base-system/bluez/COPYING.LIB

## Purpose
GNU LGPL version 2.1 license text for library-oriented portions.

## Important symbols/config
- Full LGPL-2.1 terms on linking, relinking rights, and distribution requirements.
- Details executable distribution options (shared-library mechanism/object-file offer).
- Includes warranty disclaimer and application guidance.

## Dependencies
- Legal regime for library components intended for broader linking scenarios.

## Integration role
Enables more permissive linking model than GPL for designated library pieces.

## Risks
- Incorrect static-link distribution practices can violate relinking/source obligations.
- Confusion between GPL and LGPL boundaries can affect downstream compliance.

## Study notes
- Must be interpreted per-file with SPDX tags and build outputs (`libbluetooth*` targets in makefiles).
