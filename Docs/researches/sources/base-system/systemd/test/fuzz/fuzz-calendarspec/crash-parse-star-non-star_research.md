# Research: sources/base-system/systemd/test/fuzz/fuzz-calendarspec/crash-parse-star-non-star

Source group: `group-008906-4b389333d3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/cant-parse-printed`
- **Purpose:** Regression fixture for a parse/print mismatch case in calendar spec handling.
- **Content signal:** `*:4,30:0..5,0` mixes wildcard date, minute list (`4,30`), and second range/list (`0..5,0`).
- **Important symbols/config:** Uses systemd calendar grammar tokens: `*`, `,`, `..`, `:`.
- **Dependencies:** `fuzz-calendarspec` harness, calendar parser, and formatter/round-trip logic.
- **Integration role:** Likely checks that a printed form from internal state is still parseable.
- **Risks:** Printer may emit syntactically ambiguous/invalid output; duplicate/overlapping second fields can expose normalization bugs.
- **Study notes:** Compare parser acceptance vs printer output canonicalization rules.

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/corpus`
- **Purpose:** Seed corpus entry to drive broad parser coverage.
- **Content signal:** Very dense token set (weekday aliases, numeric lists/ranges/steps, date/time fields), embedded NUL (`\0`), and huge numeric tail `900000000000000`.
- **Important symbols/config:** Exercises names (`Mon`, `Monday`, etc.), ranges (`2020..2030`), steps (`1/3`), wildcard date/time, and malformed suffix handling after NUL.
- **Dependencies:** Fuzzer input reader behavior around binary bytes; calendarspec tokenizer/parser; numeric conversion code.
- **Integration role:** High-entropy “kitchen sink” seed for mutation-based fuzzing.
- **Risks:** Integer overflow, truncation-at-NUL inconsistencies, and parser state confusion from mixed valid/invalid tokens.
- **Study notes:** Verify whether harness treats input as byte buffer length-aware (not C-string) and whether parser does.

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/crash-parse-star-non-star`
- **Purpose:** Crash reproducer focused on `*` + non-`*` mixed syntax edge case.
- **Content signal:** `*:4,30:0/01,0` includes step notation with leading-zero divisor/value (`0/01`) plus list tail.
- **Important symbols/config:** Combines wildcard context and explicit numeric constraints in one time component.
- **Dependencies:** Step parsing and validation logic in second-field parser.
- **Integration role:** Targeted regression input for previously crashing parse path.
- **Risks:** Divide-by-zero style logic errors, bad step normalization, or assertion failures when merging star/non-star semantics.
- **Study notes:** Check parser rule: is `0/01` valid, and how canonical form should be represented.

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/input1`
- **Purpose:** Simple baseline fuzz input with trailing binary junk.
- **Content signal:** `*-*-* 11:12:13\0 12345` (explicit full date wildcard + fixed time + NUL + extra bytes).
- **Important symbols/config:** Standard calendaring format plus embedded NUL boundary test.
- **Dependencies:** Input decoding path and parser termination behavior.
- **Integration role:** Ensures harness/parser robustness to binary payloads and post-NUL data.
- **Risks:** C-string truncation discrepancies between harness and parser; hidden untested bytes.
- **Study notes:** Confirm whether bytes after NUL are intentionally ignored or should be fuzz-relevant.

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/oss-fuzz-14108`
- **Purpose:** OSS-Fuzz issue reproducer (`14108`).
- **Content signal:** `@67767992554749550` uses `@` absolute timestamp-style syntax with extremely large value.
- **Important symbols/config:** `@` prefix path likely maps to epoch/microsecond-style parser branch.
- **Dependencies:** Large integer parsing, bounds checks, time conversion utilities.
- **Integration role:** Guards against previously reported overflow/undefined behavior from extreme timestamp literals.
- **Risks:** Signed/unsigned overflow, out-of-range time conversion, potential UB in arithmetic.
- **Study notes:** Inspect max accepted timestamp and conversion saturation/error behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/oss-fuzz-22208`
- **Purpose:** OSS-Fuzz issue reproducer (`22208`).
- **Content signal:** `4:3:2147..2` has descending/invalid range endpoint (`2147..2`) in seconds field context.
- **Important symbols/config:** Range operator with reversed bounds in time component.
- **Dependencies:** Range parser validation, normalization, and error propagation.
- **Integration role:** Regression lock for malformed range crash or logic fault.
- **Risks:** Underflow/negative span assumptions, parser loops expecting `start <= end`, improper rejection path.
- **Study notes:** Verify consistent failure mode (clean parse error, no assert/crash).

### `sources/base-system/systemd/test/fuzz/fuzz-calendarspec/print-loses-spec`
- **Purpose:** Fixture for round-trip fidelity issue where printing loses semantic detail.
- **Content signal:** `*:4,30:0..3` similar structure to other print/parse edge files.
- **Important symbols/config:** List + range composition likely sensitive to canonical printer simplification.
- **Dependencies:** calendarspec AST serialization and reparsing behavior.
- **Integration role:** Detects non-idempotent parse→print→parse transformations.
- **Risks:** Silent schedule broadening/narrowing after print, causing behavioral drift in timers.
- **Study notes:** Compare original AST vs reparsed AST from printed output, not just string equality.

