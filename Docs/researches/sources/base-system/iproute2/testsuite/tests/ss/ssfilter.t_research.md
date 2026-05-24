# Research: sources/base-system/iproute2/testsuite/tests/ss/ssfilter.t

Source group: `group-003370-eeec0ff990e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/testsuite/tests/ss/ss1.dump`

**Purpose**
- Binary fixture used as deterministic input for `ss` tests, instead of querying live kernel socket state.

**Important symbols / configuration**
- No in-file symbols (non-text binary content).
- Referenced externally via `TCPDIAG_FILE` in test scripts.

**Dependencies**
- Consumed by the `ss` test path (`./misc/ss` through test harness wrappers).
- Coupled to whatever binary format `ss` expects for diag input (likely inet/tcp diag dump records).

**Integration role**
- Provides stable socket dataset that includes entries matching the assertions in `ssfilter.t` (e.g., `0.0.0.0:22`, `10.0.0.1:22`, `10.0.0.2:50312`).

**Risks**
- Opaque fixture: hard to review or regenerate safely.
- Format/version sensitivity: parser or dump-format changes can break tests with low diagnosability.
- Silent corruption risk due to binary nature.

**Study notes**
- Read together with `ssfilter.t` to infer intended socket rows.
- If deeper analysis is needed, inspect with `hexdump`/binary parser tools and compare against expected `ss -Htna` lines.

---

## FILE: `sources/base-system/iproute2/testsuite/tests/ss/ssfilter.t`

**Purpose**
- Regression test for `ss` filter parsing/evaluation syntax over a fixed diag dump.

**Important symbols / configuration**
- `. lib/generic.sh`: imports harness helpers.
- `export TCPDIAG_FILE="$(dirname $0)/ss1.dump"`: binds test input fixture.
- Harness calls:
  - `ts_log`: test suite logging.
  - `ts_ss "$0" "<case>" -Htna ...`: run `ss` with filter expression.
  - `test_on "<expected line>"`: assert expected output presence.

**Dependencies**
- POSIX shell runtime.
- `testsuite/lib/generic.sh` helper functions.
- `misc/ss` executable behavior and output format.

**Integration role**
- Validates equivalent filter forms:
  - `dport = 22` vs `dport 22`
  - `src = X` vs `src X`
  - boolean composition: `and`, `or`, parentheses groupings.
- Confirms parser accepts multiple syntactic variants and matches correct rows from fixture data.

**Risks**
- Assertions are formatting-sensitive (spacing, escaped `*`), so cosmetic output changes may fail tests.
- Coverage is narrow: mostly positive cases; no explicit negative/invalid-syntax checks.
- Data/expectation coupling to one fixture limits protocol/address-family breadth.

**Study notes**
- This file is effectively a mini grammar conformance suite for `ss` filter expressions.
- Good extension targets: operator precedence edge cases, negation, unmatched-parenthesis errors, and no-match assertions.

