# Research: sources/base-system/bluez/src/shared/hfp.h

## Purpose
Declares HFP shared constants, enums, parser helpers, GW/HF object APIs, callback interfaces, session registration, and call-control helpers.

## Important symbols/config
- Feature masks: `HFP_HF_FEAT_*`, `HFP_AG_FEAT_*`.
- CHLD capability bits: `HFP_CHLD_*`.
- Enums for result/error/indicator/call states.
- Parser API around `struct hfp_context` (`get_number/string/range/container` etc.).
- Gateway APIs (`hfp_gw_*`) and Hands-Free APIs (`hfp_hf_*`).
- HF callback bundle `struct hfp_hf_callbacks` for session and call/indicator updates.

## Dependencies
- Uses generic bool type and shared callback/data ownership conventions.

## Integration role
Defines external contract for modules integrating AT-based HFP signaling while reusing BlueZ parser/state engine.

## Risks / usage pitfalls
- Feature/indicator enums and mask bits are protocol-coupled; mismatched AG capability handling can break SLC logic.
- Context parser helpers require caller to advance fields correctly; misuse leads to parse drift.
- Some HF call control APIs require prior capability discovery (`CHLD`) and current call state.

## Study notes
- Header is broad; most practical understanding comes from mapping each API group to its implementation section in `hfp.c`.
