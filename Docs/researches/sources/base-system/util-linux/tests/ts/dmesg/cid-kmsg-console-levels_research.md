# Research: sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-console-levels

Source group: `group-009415-66a2f775e7ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-input`
- **Purpose:** Synthetic classic `dmesg` text input with caller IDs (`[Tn]`) to validate caller-id-aware parsing/formatting paths.
- **Important symbols/config:** Priority prefix `<N>`, monotonic timestamps (`n^3` pattern), message payload `example[n]`, and caller token `[Tn]`.
- **Dependencies/integration:** Consumed by `cid-json` (and likely related CID tests) through `--file`.
- **Risks:** Contains outlier mapping (`<30> ... [T10] example[30]`) and high priority `<150>`; parser assumptions about range consistency may break.
- **Study notes:** Good corpus for testing width/padding, numeric edge values, and independence of priority/caller/message index fields.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-json`
- **Purpose:** Regression test for JSON output from CID-enhanced text input.
- **Important symbols/config:** `TS_DESC="cid-json"`, `TZ=GMT`, `DMESG_TEST_BOOTIME=1234567890.123456`, command: `--json --file cid-input`.
- **Dependencies/integration:** Uses harness (`functions.sh`, `ts_init`, `ts_finalize`, `TS_HELPER_DMESG`); writes to `TS_OUTPUT`.
- **Risks:** Suppresses stderr (`2>/dev/null`), so warning-path regressions may go unnoticed.
- **Study notes:** Compare with non-CID `json` test to isolate caller-id JSON field behavior.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-colors`
- **Purpose:** Verifies ANSI colorized output for CID data from kernel message-format input.
- **Important symbols/config:** `--color=always --kmsg-file ... --decode`; disables user color scheme via `ts_inhibit_custom_colorscheme`; post-process `sed` normalization for `[T`/`[C` padding.
- **Dependencies/integration:** Harness + `cid-kmsg-input`.
- **Risks:** Output-format brittle; relies on `sed -i` behavior and exact bracket formatting.
- **Study notes:** Normalization indicates expected nondeterminism in caller column width.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-console-levels`
- **Purpose:** Exercises `--level` filtering semantics on CID kmsg data, including invalid input.
- **Important symbols/config:** Iterates numeric `-1..8`, symbolic forms (`err+`, `emerg+`, `+err`, `+debug`, `debug`), plus invalid `+`; labels each section in output.
- **Dependencies/integration:** Harness + `cid-kmsg-input`; caller-padding normalization via `sed`.
- **Risks:** Bash brace expansion required; output combines valid/invalid cases, so parser of expected output must be exact.
- **Study notes:** Strong coverage of CLI parsing precedence and inclusive/exclusive level filtering.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-decode`
- **Purpose:** Validates `--decode` rendering from CID kmsg source.
- **Important symbols/config:** `--decode --kmsg-file cid-kmsg-input`; fixed timezone/boot time; caller-padding normalization.
- **Dependencies/integration:** Harness + CID kmsg fixture.
- **Risks:** Formatting-focused test can fail on harmless spacing changes.
- **Study notes:** Pair with non-CID `decode` to isolate caller metadata presentation differences.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-delta`
- **Purpose:** Verifies delta timestamp display (`--show-delta`) on CID kmsg input.
- **Important symbols/config:** `--show-delta --kmsg-file ...`; deterministic env; `sed` caller-space normalization.
- **Dependencies/integration:** Harness + CID kmsg fixture.
- **Risks:** Sensitive to timestamp rounding/format changes.
- **Study notes:** Useful to confirm delta calc survives mixed timestamp scales in fixture.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-facilities`
- **Purpose:** Tests facility filtering across numeric range for CID kmsg entries.
- **Important symbols/config:** Loop `-1..12`; `--facility "$I" --decode`; section labels; caller-space normalization.
- **Dependencies/integration:** Harness + CID kmsg fixture.
- **Risks:** Assumes stable mapping and behavior for out-of-range/negative facility values.
- **Study notes:** Check expected output for error vs empty-result handling on invalid facilities.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-indentation`
- **Purpose:** Checks multiline message indentation across time formats for CID kmsg input.
- **Important symbols/config:** Repeated runs against `cid-kmsg-newlines` with default + `delta/notime/reltime/ctime/iso`; logs stderr to `TS_ERRLOG`; caller-space normalization.
- **Dependencies/integration:** Harness + multiline kmsg fixture.
- **Risks:** Repeated identical default call may be intentional idempotence check; if accidental, can obscure failures.
- **Study notes:** Good for verifying continuation-line indentation when prefixes differ by time format.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-input`
- **Purpose:** Rich NUL-separated kmsg fixture containing caller IDs (`caller=T...`/`caller=C...`) for decode/filter/format tests.
- **Important symbols/config:** kmsg-like records `pri,seq,ts_usec,flags,caller=...;message`; includes metadata continuation lines (`SUBSYSTEM=`, `DEVICE=`), multiline entries, varying caller-id lengths, facilities/priorities across range.
- **Dependencies/integration:** Core input for all `cid-kmsg-*` scripts.
- **Risks:** Embedded NUL delimiters and escapes (`\x5c`) can be mishandled by editors/tools; mixed record shapes stress parser robustness.
- **Study notes:** Especially useful for width/padding and caller-token alignment tests (`T1`, `C1234567`, etc.).

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-json`
- **Purpose:** Verifies JSON serialization from CID kmsg source.
- **Important symbols/config:** `--json --kmsg-file cid-kmsg-input`; deterministic env.
- **Dependencies/integration:** Harness + CID kmsg fixture.
- **Risks:** stderr discarded; JSON schema drift may break expected snapshots.
- **Study notes:** Compare field set against `cid-json` to confirm parity between text/kmsg ingestion paths.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-limit`
- **Purpose:** Tests time-window filtering (`--since/--until`) on CID kmsg input.
- **Important symbols/config:** `--since @1234567890.124 --until @1234567991`; stderr captured to `TS_ERRLOG`; caller-space normalization.
- **Dependencies/integration:** Harness + CID kmsg fixture + synthetic boot time.
- **Risks:** Boundary inclusion rules are easy to regress; absolute `@epoch` parsing must remain stable.
- **Study notes:** Good case for checking interaction between boot offset and monotonic kmsg timestamps.

## `sources/base-system/util-linux/tests/ts/dmesg/cid-kmsg-newlines`
- **Purpose:** Minimal CID kmsg multiline fixture targeting indentation/continuation handling.
- **Important symbols/config:** NUL-separated records, varying severities, `caller=T0..T3`, payloads spanning multiple physical lines.
- **Dependencies/integration:** Used by `cid-kmsg-indentation`.
- **Risks:** Very sensitive to newline normalization by tooling.
- **Study notes:** Small focused dataset for debugging line-wrap/continuation logic.

## `sources/base-system/util-linux/tests/ts/dmesg/colors`
- **Purpose:** Baseline (non-CID) color-output test for text input.
- **Important symbols/config:** `--color=always --file input --decode`; disables custom color scheme; fixed TZ/boot time.
- **Dependencies/integration:** Harness + `input` fixture.
- **Risks:** Terminal/color-code differences can cause brittle snapshot failures.
- **Study notes:** Acts as control versus `cid-kmsg-colors`.

## `sources/base-system/util-linux/tests/ts/dmesg/console-levels`
- **Purpose:** Baseline level-filter behavior test for classic text input.
- **Important symbols/config:** Numeric loop `-1..8`, symbolic filters (`err+`, `emerg+`, `+err`, `+debug`), and invalid `+`.
- **Dependencies/integration:** Harness + `input` fixture.
- **Risks:** No per-case label strings here (unlike CID variant), so diagnosing failures can be harder.
- **Study notes:** Compare with CID console-level test to spot ingestion-path differences.

## `sources/base-system/util-linux/tests/ts/dmesg/decode`
- **Purpose:** Baseline decode rendering test for standard text input.
- **Important symbols/config:** `--decode --file input`; fixed TZ/boot time.
- **Dependencies/integration:** Harness + `input`.
- **Risks:** stderr suppressed.
- **Study notes:** Reference output likely anchors many formatting expectations.

## `sources/base-system/util-linux/tests/ts/dmesg/delta`
- **Purpose:** Baseline delta timestamp output test for text input.
- **Important symbols/config:** `--show-delta --file input`; deterministic env.
- **Dependencies/integration:** Harness + `input`.
- **Risks:** Timestamp display format changes can cascade into multiple tests.
- **Study notes:** Useful counterpart to `timestamp-format` subtests.

## `sources/base-system/util-linux/tests/ts/dmesg/facilities`
- **Purpose:** Baseline facility filtering over numeric range on text input.
- **Important symbols/config:** Loop `-1..12`; `--facility "$I"`.
- **Dependencies/integration:** Harness + `input`.
- **Risks:** Out-of-range behavior expectation can be platform/version-sensitive.
- **Study notes:** CID variant adds decode/caller complexity; this one isolates facility logic.

## `sources/base-system/util-linux/tests/ts/dmesg/indentation`
- **Purpose:** Baseline multiline indentation behavior across decode/time formats for text input.
- **Important symbols/config:** Runs with default, `--decode`, and `time-format` values (`delta/notime/reltime/ctime/iso`); stderr logged.
- **Dependencies/integration:** Harness + `newlines`.
- **Risks:** Repeated formatting runs increase snapshot brittleness but improve coverage.
- **Study notes:** Directly parallel to CID kmsg indentation coverage.

## `sources/base-system/util-linux/tests/ts/dmesg/input`
- **Purpose:** Primary synthetic text `dmesg` fixture for non-CID tests.
- **Important symbols/config:** `<priority>[timestamp] example[n]` lines with cubic timestamp progression and broad priority range up to `<150>`.
- **Dependencies/integration:** Used by `json`, `decode`, `delta`, `facilities`, `console-levels`, `limit`, `timestamp-format`, etc.
- **Risks:** Nonstandard high priorities stress parser boundaries; if clamped silently, tests may mask bugs.
- **Study notes:** Mirrors `cid-input` minus caller token, enabling A/B comparisons.

## `sources/base-system/util-linux/tests/ts/dmesg/json`
- **Purpose:** Baseline JSON output test from text fixture.
- **Important symbols/config:** `--json --file input`; fixed TZ/boot time.
- **Dependencies/integration:** Harness + `input`.
- **Risks:** stderr dropped; schema or ordering changes may fail golden output.
- **Study notes:** Baseline for JSON behavior independent of kmsg/caller metadata.

## `sources/base-system/util-linux/tests/ts/dmesg/kmsg-file`
- **Purpose:** Baseline JSON output test from non-CID kmsg fixture.
- **Important symbols/config:** `--json --kmsg-file kmsg-input`; deterministic env.
- **Dependencies/integration:** Harness + `kmsg-input`.
- **Risks:** Focuses JSON only; decode/format regressions not covered here.
- **Study notes:** Companion to `json` validating alternative ingestion path.

## `sources/base-system/util-linux/tests/ts/dmesg/kmsg-input`
- **Purpose:** Main non-CID kmsg fixture with realistic boot/system messages.
- **Important symbols/config:** NUL-separated `pri,seq,timestamp,flags;message` records, multiline continuation data, varied priorities/facilities.
- **Dependencies/integration:** Used by `kmsg-file` and likely other kmsg-centric tests.
- **Risks:** Binary-ish format (NUL delimiters) is fragile under text tooling; escaped sequences and continuation lines can be mishandled.
- **Study notes:** Similar to CID kmsg fixture but without `caller=` extension, good for isolating baseline parser behavior.

## `sources/base-system/util-linux/tests/ts/dmesg/limit`
- **Purpose:** Baseline time-range filtering test on text input.
- **Important symbols/config:** `--since @1234567890.124 --until @1234567991`; stderr goes to `TS_ERRLOG`.
- **Dependencies/integration:** Harness + `input` + synthetic boot-time env.
- **Risks:** Boundary semantics and epoch parsing are common regression points.
- **Study notes:** Parallel CID variant checks same logic with caller-aware kmsg path.

## `sources/base-system/util-linux/tests/ts/dmesg/newlines`
- **Purpose:** Minimal multiline text fixture for indentation tests.
- **Important symbols/config:** Two records (`<10>`, `<20>`) with continuation lines after header lines.
- **Dependencies/integration:** Consumed by `indentation`.
- **Risks:** Any trimming or newline normalization alters expected continuation behavior.
- **Study notes:** Fast repro input for multiline rendering bugs.

## `sources/base-system/util-linux/tests/ts/dmesg/timestamp-format`
- **Purpose:** Dedicated option-precedence test for timestamp-format flags and aliases.
- **Important symbols/config:** Subtests (`multiple`, `delta`, `delta-ctime`, `delta-raw`, `delta-notime`, `notime-delta`) using mixed flags (`--time-format`, `--ctime`, `--reltime`, `--show-delta`, `--notime`).
- **Dependencies/integration:** Harness subtest API (`ts_init_subtest`/`ts_finalize_subtest`) + `input`.
- **Risks:** High sensitivity to CLI precedence rules; small parser changes can reorder effective format selection.
- **Study notes:** Key file for understanding backward-compatible option interactions in `dmesg` CLI.

