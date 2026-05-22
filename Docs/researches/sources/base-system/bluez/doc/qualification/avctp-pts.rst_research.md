# Research: sources/base-system/bluez/doc/qualification/avctp-pts.rst

## Purpose
This file tracks AVCTP PTS outcomes (PTS 8.5.2 Build 5) and identifies which CT/TG test cases passed versus currently blank/unfilled.

## Important symbols/config
- Test matrix contains CT and TG suites:
- CT CCM/NFR cases: several PASS entries (`...BV-01/02/03`, `NFR/BV-01`).
- TG side: many CCM/NFR entries present but blank (no result/version populated).
- Known PASS on TG side includes `AVCTP/TG/NFR/BI-01-C`.
- Baseline for PASS rows: Kernel `6.1`, BlueZ `5.69`.
- Setup note: remove PTS device from Bluetooth devices.

## Dependencies
- Depends on `avctp-pics.rst` declared roles/features.
- Depends on PTS execution environment and pairing hygiene.

## Integration role
- Evidence document for actual AVCTP qualification progress.
- Highlights where implementation is validated (CT-heavy) and where certification execution remains incomplete (many TG blanks).

## Risks
- Coverage risk is explicit: unfilled TG entries can hide target-role regressions.
- Documentation ambiguity risk: blank rows may mean “untested” or “not applicable” unless externally clarified.

## Study notes
- Treat blank result rows as action items for qualification completion tracking.
- Align each blank TG case against selected TG capabilities in AVCTP PICS to decide whether testing is missing or out-of-scope.
