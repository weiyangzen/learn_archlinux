# Research: `sources/base-system/bluez/doc/qualification/rfcomm-pics.rst`

## Purpose
Declares RFCOMM protocol capabilities and supported procedures for qualification scoping.

## Important symbols/config
- Version selection: `TSPC_RFCOMM_0_2` (RFCOMM v1.2) selected; v1.1 not selected.
- Core transport: BR/EDR supported (`0a_1`); LE support (`0a_2`) not selected/excluded.
- Procedure coverage is broad and mostly selected, including session setup/shutdown, DLC lifecycle, MSC, PN/RPN handling, and credit-based flow control (`1_22`).
- Optional omissions: e.g., send RLS command (`1_15`) not selected.

## Dependencies
- Depends on BR/EDR stack capabilities and RFCOMM multiplexer semantics.
- Conditional rules reference CORE configuration constraints.

## Integration role
Acts as the RFCOMM capability contract that dictates which PTS RFCOMM cases are mandatory/optional.

## Risks
- Large selected procedure surface means wider regression blast radius for RFCOMM changes.
- No LE path declared for RFCOMM in this profile.

## Study notes
- Good checklist for expected command-path support in RFCOMM state machine implementations.
