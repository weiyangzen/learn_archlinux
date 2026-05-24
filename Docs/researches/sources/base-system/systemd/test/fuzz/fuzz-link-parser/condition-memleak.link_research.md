# Research: sources/base-system/systemd/test/fuzz/fuzz-link-parser/condition-memleak.link

Source group: `group-008925-8bd95e0413f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-link-parser/99-default.link`
- **Purpose:** Baseline valid `.link` config seed for the link parser fuzzer.
- **Important symbols/config:** `[Link]`, `NamePolicy=keep kernel database onboard slot path`, `MACAddressPolicy=persistent`.
- **Dependencies:** `.link` grammar and enum/token parsing for link naming and MAC policy.
- **Integration role:** Provides a known-good parse path so fuzzing can mutate from valid structure, not only random bytes.
- **Risks:** If accepted tokens/policies change upstream, this seed can become stale and reduce effective coverage.
- **Study notes:** Cross-check with current parser tables for `NamePolicy`/`MACAddressPolicy` to confirm all listed tokens are still canonical.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-link-parser/advertise-segv.link`
- **Purpose:** Minimal malformed input likely kept as a crash/regression reproducer (`segv` hint in filename).
- **Important symbols/config:** `[Link]`, `Advertise=hoge foo` (nonstandard values).
- **Dependencies:** Directive-specific value parser and error handling for invalid token lists.
- **Integration role:** Guards against parser crashes on invalid `Advertise` content.
- **Risks:** Could silently degrade to “invalid input rejected” without exercising deeper paths if parser behavior changed.
- **Study notes:** Locate the bugfix commit tied to this seed to understand the exact historical fault path.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-link-parser/condition-memleak.link`
- **Purpose:** Condition-heavy `[Match]` sample likely targeting a memory leak path (`memleak` hint in filename).
- **Important symbols/config:** `OriginalName`, `Host`, `Virtualization`, `KernelCommandLine`, `KernelVersion`, `Architecture`.
- **Dependencies:** Match-condition parsing/allocation logic and cleanup on parse failure or overwrite.
- **Integration role:** Exercises multi-key condition parsing and object lifecycle across several match directives.
- **Risks:** Leak risks from partially parsed condition sets or repeated evaluation paths.
- **Study notes:** Review ownership/freeing behavior for parsed match entries, especially on early-return error paths.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-link-parser/oss-fuzz-13878`
- **Purpose:** Minimized OSS-Fuzz reproducer for issue `13878`.
- **Important symbols/config:** Repeated `KernelVersion` (first `t`, then empty), plus `Virtualization=q`.
- **Dependencies:** Duplicate-key handling, empty-value semantics, and state overwrite/reset logic.
- **Integration role:** Regression lock for parser behavior when the same key appears multiple times with conflicting/empty values.
- **Risks:** Use-after-free, stale-pointer, or incorrect merge state if replacement logic is fragile.
- **Study notes:** Trace how repeated assignments are stored and replaced for `[Match]` keys.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-link-parser/oss-fuzz-13882`
- **Purpose:** Large, heavily corrupted OSS-Fuzz corpus sample for robustness testing under arbitrary byte streams.
- **Important symbols/config:** Mixed binary/text payload, control chars/NULs, malformed section headers/keys, repeated `MTUBytes=...`, malformed `MACAddress`, noisy pseudo-directives.
- **Dependencies:** Lexer/tokenizer resilience, numeric/unit parsing, string sanitation, bounds checks, and recovery from malformed sections.
- **Integration role:** High-entropy stress input to trigger deep parser edge cases beyond simple invalid directives.
- **Risks:** Out-of-bounds reads/writes, integer parsing faults, excessive CPU on pathological text, or memory pressure from repeated malformed fields.
- **Study notes:** Useful for sanitizer-backed runs (ASan/UBSan/MSan) and for checking parser time/space behavior on adversarial inputs.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-link-parser/oss-fuzz-438513119`
- **Purpose:** Minimized OSS-Fuzz reproducer for issue `438513119`.
- **Important symbols/config:** `[Match]` with `Version=kernel` (appears intentionally noncanonical vs `KernelVersion`).
- **Dependencies:** Unknown-key handling in `[Match]` and diagnostic/error-path stability.
- **Integration role:** Ensures parser safely handles near-miss directive names without crashing or corrupting state.
- **Risks:** If unknown-key handling changes (warn/ignore/error), this seed’s coverage value may shift.
- **Study notes:** Compare parser behavior for unknown keys versus known keys with invalid values to map error taxonomy.

