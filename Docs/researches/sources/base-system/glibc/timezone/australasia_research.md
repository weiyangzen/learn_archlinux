# Research: sources/base-system/glibc/timezone/australasia

Source group: `group-003274-7af14de98519`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/timezone/Makefile`
- **Purpose:** Builds timezone tools (`zic`, `zdump`, `tzselect`), prepares timezone regression test data, wires install/test behavior into glibc build system.
- **Important symbols/config:** `enable-timezone-tools`, `run-built-tests`, `test-zones`, `tz-cflags`, `zic-deps`, `build-testdata`, per-test `*-ENV=TZDIR=$(testdata)`.
- **Dependencies:** Includes `../Makeconfig` and `../Rules`; uses generated `config.make`, `config.h`, `version.h`, placeholder `tzdir.h`, source tzdata files (`northamerica`, `asia`, `etcetera`, etc.), helper `yearistype`, optional `leapseconds`.
- **Integration role:** Connects raw tz source files to compiled tz binaries and deterministic test fixtures under `$(objpfx)testdata`; ensures tests run against generated zone files instead of host `/usr/share/zoneinfo`.
- **Risks:** Test fragility from parallel rule interactions (explicitly mitigated with dual-target pattern for `UTC`/`Universal`); stale assumptions in fixed test fixtures; `tzselect` generated via `sed` substitutions can drift if script template changes.
- **Study notes:** Read `build-testdata` flow carefully; note why `tzdir.h` is empty in glibc (macros injected via `tz-cflags`); inspect `tests-special` host-side `zic` runs when reproducing CI behavior.

### `sources/base-system/glibc/timezone/README`
- **Purpose:** Provenance and scope statement for glibc `timezone/` subtree.
- **Important symbols/config:** Distinguishes `tzcode` files (`zic.c`, `zdump.c`, etc.) vs `tzdata` files (`africa`, `asia`, `europe`, etc.); references `version` file as imported tzcode version marker.
- **Dependencies:** External upstreams are IANA tz releases; points to glibc shared-source documentation.
- **Integration role:** Clarifies that bundled tzdata here is for regression testing, not installation payload freshness.
- **Risks:** Explicitly states tzdata snapshot is old (`tzdata 2009i`) and intentionally not updated here, so it is unsuitable for current civil-time correctness expectations.
- **Study notes:** Treat these files as test corpus/history fixtures inside glibc, not as authoritative current timezone definitions.

### `sources/base-system/glibc/timezone/africa`
- **Purpose:** Region-specific tz source defining African timezone history via `Rule` and `Zone` records.
- **Important symbols/config:** Rule sets like `Algeria`, `Egypt`, `Libya`, `Morocco`, `Tunisia`, `Namibia`; many `Zone Africa/...` and `Indian/...` entries with historical offsets and DST transitions.
- **Dependencies:** Parsed by `zic`; test generation in Makefile references this file directly for zones such as `Africa/Cairo`, `Africa/Casablanca`, `Africa/Windhoek`, etc.
- **Integration role:** Primary input data for generating binary zoneinfo files used by tz regression tests.
- **Risks:** Content includes dated assumptions/guesses and source disputes in comments; policy volatility (Ramadan-linked DST changes, emergency government decrees) can quickly invalidate predictions.
- **Study notes:** Comments are part of historical rationale; when auditing behavior, correlate specific `Rule` names to `Zone` `RULES` columns and cutoff years.

### `sources/base-system/glibc/timezone/antarctica`
- **Purpose:** Antarctic and subantarctic timezone definitions for permanently occupied bases and key stations.
- **Important symbols/config:** Borrowed rule sets (`RussAQ`, `ArgAQ`, `ChileAQ`, `NZAQ`); zones such as `Antarctica/McMurdo`, `Antarctica/Palmer`, `Antarctica/Vostok`, plus `Link Antarctica/McMurdo Antarctica/South_Pole`.
- **Dependencies:** Cross-file semantic dependency on rule logic “stolen” from `europe`, `southamerica`, `australasia`.
- **Integration role:** Enables `zic` to compile named Antarctic zones and aliases needed for compatibility and historical calculations.
- **Risks:** Sparse authoritative data; multiple entries are acknowledged guesses or convenience mappings based on logistics (supply-line time) rather than legal statute.
- **Study notes:** Distinguish “station practice time” from geographic solar/legal time; this file intentionally models operational convention.

### `sources/base-system/glibc/timezone/asia`
- **Purpose:** Large Asia region tz source covering historical offsets, DST rules, and political transitions.
- **Important symbols/config:** Shared rule sets (`EUAsia`, `RussiaAsia`, `E-EurAsia`) and many country-specific sets (`Iran`, `Jordan`, `Syria`, `Zion`, `Pakistan`, etc.); extensive `Zone Asia/...` timeline chains.
- **Dependencies:** Depends on `zic` parser semantics; references rules conceptually borrowed from other regional files (`europe`, `africa`, `southamerica`).
- **Integration role:** Core zoneinfo input for many widely used IDs (`Asia/Tokyo`, `Asia/Shanghai`, `Asia/Jerusalem`, `Asia/Kolkata`, etc.) in glibc timezone tests.
- **Risks:** High policy volatility and documented uncertainty; several future-rule expansions are generated assumptions (e.g., algorithmic DST projections) and may diverge from later real policy.
- **Study notes:** For debugging a zone, follow `Zone` row sequence chronologically and resolve each `RULES` token to matching `Rule` blocks; comments often explain why data contradicts other sources.

### `sources/base-system/glibc/timezone/australasia`
- **Purpose:** Timezone definitions for Australia, New Zealand, Pacific islands, and related territories.
- **Important symbols/config:** Rule families (`Aus`, `AW`, `AQ`, `AS`, `AT`, `AV`, `AN`, `LH`, `NZ`, `Chatham`, `Tonga`, etc.); many `Zone Australia/...`, `Pacific/...`, `Indian/...` entries.
- **Dependencies:** `zic` input; includes many historical/legal notes at file end that justify transitions and abbreviations.
- **Integration role:** Supplies compiled zone files and validates edge cases like half-hour/45-minute offsets, date-line jumps, and regional DST divergence.
- **Risks:** Known ambiguity around abbreviations (`EST`/`AEST` etc.), informal local practices, and one-off political exceptions; some transitions are explicitly best-effort guesses.
- **Study notes:** The long NOTES section is essential context for interpreting why rules look inconsistent across Australian states and Pacific jurisdictions.

### `sources/base-system/glibc/timezone/backward`
- **Purpose:** Compatibility alias map from legacy timezone IDs to canonical modern IDs.
- **Important symbols/config:** Pure `Link TARGET LINKNAME` records (e.g., `Asia/Calcutta -> Asia/Kolkata`, `US/Eastern -> America/New_York`, `UTC -> Etc/UTC`).
- **Dependencies:** Consumed by `zic` to emit alias files; depends on canonical zones existing in other regional files.
- **Integration role:** Preserves backward compatibility for old `TZ` names and legacy software/database values.
- **Risks:** Alias targets can mask semantic expectations if users assume old names imply independent rule sets; removal would break long-lived configs.
- **Study notes:** Treat as ABI surface for timezone naming; audit impact before any alias edits.

### `sources/base-system/glibc/timezone/etcetera`
- **Purpose:** Defines generic UTC/GMT-family zones and fixed-offset `Etc/GMT±N` names.
- **Important symbols/config:** Core zones `Etc/GMT`, `Etc/UTC`, `Etc/UCT`; links (`GMT`, `Etc/Universal`, `Etc/Zulu`, etc.); explicit POSIX-sign-convention warning.
- **Dependencies:** Parsed by `zic`; interacts with consumers expecting `GMT`/`UTC` files for generic conversion paths (notably `gmtime` behavior mentioned in comments).
- **Integration role:** Provides stable non-geopolitical fallback zones and preserves historical naming behavior.
- **Risks:** `Etc/GMT+N` sign direction is counterintuitive (POSIX-west-positive), a frequent operator/user misconfiguration source.
- **Study notes:** When users need human-expected ISO-style sign semantics, prefer explicit POSIX `TZ` strings or canonical region zones instead of ambiguous `GMT+N` names.

