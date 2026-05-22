# Research: `sources/base-system/bluez/doc/qualification/sdp-pts.rst`

## Purpose
Lists SDP PTS conformance results across service attribute/search/search-attribute categories.

## Important symbols/config
- `:PTS version:` `8.5.2 Build 5`.
- Baseline pass floor: kernel `6.1`, BlueZ `5.69`.
- Setup is simple: remove PTS device pairing.
- Entire listed matrix passes, including representative groups:
  - `SDP/SR/SA/*`
  - `SDP/SR/SS/*`
  - `SDP/SR/SSA/*`

## Dependencies
- BlueZ SDP server behavior and PTS request sequencing.

## Integration role
Provides direct execution confirmation for the SDP declarations in `sdp-pics.rst`.

## Risks
- Result table lacks per-case operator notes, so reproducing edge failures may require deeper logs.

## Study notes
- Strong signal of stable SDP baseline in this branch (all listed cases PASS).
