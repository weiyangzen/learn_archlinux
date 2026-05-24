# Research: sources/base-system/iwd/autotests/testEAP/sim/ssidEAP-AKA-prime.8021x

Source group: `group-003408-977274ae9e73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testEAP/sim/aka.db`
- **Purpose:** Test fixture database for EAP-AKA/AKA' simulation vectors in iwd autotests.
- **Important symbols/config:** Header documents schema as `IMSI K OPC AMF SQN`; one record is present with IMSI-like id `12345678` and cryptographic parameters (`K`, `OPC`, `AMF`, `SQN`) separated by `:`.
- **Dependencies:** Consumed by the SIM/USIM test harness under `autotests/testEAP`; paired with `.8021x` profiles selecting `EAP-Method=AKA` or `AKA'`.
- **Integration role:** Provides deterministic AKA credentials/state so EAP auth flows can be validated without real modem/SIM hardware.
- **Risks:** Cleartext key material in repo (acceptable for tests but sensitive pattern); `SQN` drift/replay expectations can break auth tests if vectors and expected sequence handling diverge.
- **Study notes:** Verify parser expects exact field order and hex widths; confirm whether `SQN` is treated as static input or mutated across test runs.

## `sources/base-system/iwd/autotests/testEAP/sim/sim.db`
- **Purpose:** Test fixture database for EAP-SIM authentication material.
- **Important symbols/config:** Single colon-delimited record beginning with the same subscriber id `12345678`; includes three additional hex fields used by SIM auth logic.
- **Dependencies:** Used by EAP-SIM autotest path and linked to `ssidEAP-SIM.8021x` via method selection.
- **Integration role:** Supplies deterministic SIM-side values to drive challenge/response validation in tests.
- **Risks:** Schema is implicit (no inline header), so field-order assumptions are fragile; malformed hex lengths or delimiter issues will likely cause opaque test failures.
- **Study notes:** Cross-check expected field semantics in the corresponding test loader/parser source before editing values.

## `sources/base-system/iwd/autotests/testEAP/sim/ssidEAP-AKA-prime.8021x`
- **Purpose:** Network profile fixture selecting EAP-AKA' (AKA prime) for tests.
- **Important symbols/config:** `[Security] EAP-Method=AKA'`; `[Settings] AutoConnect=false`.
- **Dependencies:** Consumed by iwd config/profile parser and EAP test orchestration; relies on matching AKA data from `aka.db`.
- **Integration role:** Forces test execution down AKA' code path and disables autonomous connection behavior for deterministic control.
- **Risks:** Apostrophe in `AKA'` must match parser’s accepted token exactly; wrong token would silently test wrong path or fail method selection.
- **Study notes:** Keep `AutoConnect=false` for isolated test timing; compare behavior against plain AKA profile to validate prime-specific branches.

## `sources/base-system/iwd/autotests/testEAP/sim/ssidEAP-AKA.8021x`
- **Purpose:** Minimal network profile fixture for standard EAP-AKA tests.
- **Important symbols/config:** `[Security] EAP-Method=AKA` only.
- **Dependencies:** iwd profile parsing plus AKA credential fixture (`aka.db`).
- **Integration role:** Baseline AKA configuration to contrast with AKA' and verify standard method negotiation/auth path.
- **Risks:** Sparse config depends on defaults, so behavior can change if default settings change elsewhere.
- **Study notes:** Useful as a minimal repro profile when debugging AKA selection/parsing.

## `sources/base-system/iwd/autotests/testEAP/sim/ssidEAP-SIM.8021x`
- **Purpose:** Network profile fixture selecting EAP-SIM authentication.
- **Important symbols/config:** `[Security] EAP-Method=SIM`; `[Settings] AutoConnect=false`.
- **Dependencies:** SIM database fixture (`sim.db`) and iwd EAP-SIM implementation.
- **Integration role:** Drives test runs into SIM method handling with deterministic orchestration (no auto-connect side effects).
- **Risks:** If `AutoConnect` behavior changes globally, missing/extra settings can alter test determinism.
- **Study notes:** Keep method/profile naming aligned with test harness expectations to avoid mismatched fixture selection.

