# Research: sources/base-system/shadow/tests/chage/01/run1.exp

Source group: `group-004550-d895e582eb12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/01/run`

**Purpose**
- End-to-end functional test for `chage` option handling (read/list, write/set, interactive mode, and help output) against controlled account database fixtures.

**Important symbols / configuration**
- `set -e`: fail-fast on command errors.
- `save()` / `restore()`: snapshot and restore `/etc/{passwd,group,shadow,gshadow}` and backup variants to `tmp/`.
- `trap '...; restore' 0`: always restore system account files on exit; prints `FAIL` on non-zero status.
- Fixture injection: copies `data/passwd|group|shadow|gshadow` into `/etc`.
- Assertions:
  - `diff -au data/chage* tmp/out` for `chage -l/--list` and `-h` output.
  - Exact `getent shadow myuser7` string equality after each mutation option (`-d/-E/-I/-m/-M/-W` + long forms).
  - Combined-options test and two interactive tests via `run1.exp` and `run2.exp`.

**Dependencies**
- External tools: `chage`, `getent`, `diff`, `cp`, `mkdir`, shell (`/bin/sh`).
- Local test assets: `data/*`, `run1.exp`, `run2.exp`.
- Requires privilege to overwrite `/etc/*` files.

**Integration role**
- Acts as the orchestration entrypoint for this test case (`chage/01`), validating both CLI output formatting and persisted shadow-field semantics.

**Risks**
- High host impact if run outside isolated test env (direct writes to `/etc`).
- Locale/output-format sensitivity for `chage -l` and regex-driven interactive prompts.
- Time/date conversion assumptions (days since epoch) can differ across implementations.
- Comments indicate known behavior ambiguities (`-1` handling, undocumented acceptance paths), so tests may encode current behavior rather than spec intent.

**Study notes**
- Good map of shadow field order via expected strings: `lastchg:min:max:warn:inactive:expire`.
- Explicitly documents edge behaviors (`-1`, `0`) useful for compatibility audits.
- Interactive coverage is delegated to Expect scripts to validate prompt-driven mode.

---

### `sources/base-system/shadow/tests/chage/01/run1.exp`

**Purpose**
- Validates interactive `chage myuser7` editing by supplying explicit new values for each prompted field.

**Important symbols / configuration**
- `set timeout 5`: each expect step must match quickly.
- `spawn /usr/bin/chage myuser7`: launches interactive session.
- `expect -re ...` + `send "... \r"` sequence updates:
  - min age `13`, max age `14`, last change `2005-07-26`, warn `9`, inactive `35`, expire `2012-07-27`.
- Final `expect { eof ... default FAIL }` ensures clean termination.

**Dependencies**
- `expect` runtime and `/usr/bin/chage`.
- Prompt text must match expected English strings/punctuation patterns.

**Integration role**
- Called by `run`; its successful completion is followed by a `getent shadow` assertion in `run` to verify persisted values.

**Risks**
- Fragile against prompt wording/localization/format changes.
- Short timeout can create flaky failures on slow systems.
- Regex workarounds (`.` instead of literal `[` in comments) may accidentally overmatch.

**Study notes**
- Encodes the prompt order and default-value presentation contract of interactive `chage`.
- Keeps state validation outside script (in `run`), so this file focuses only on dialogue correctness.

---

### `sources/base-system/shadow/tests/chage/01/run2.exp`

**Purpose**
- Validates interactive `chage` default-preservation path by pressing Enter for every prompt.

**Important symbols / configuration**
- Same structure as `run1.exp` (`timeout`, `spawn`, `expect -re`).
- Sends only `"\r"` at each prompt to accept defaults currently shown (13/14/2005-07-26/9/35/2012-07-27).
- EOF check and PASS/FAIL signaling identical to `run1.exp`.

**Dependencies**
- `expect`, `/usr/bin/chage`, stable prompt formatting/default rendering.

**Integration role**
- Secondary interactive regression check from `run`; followed by `getent` and `chage -l` diff in `run` to confirm no unintended state change and expected listing output.

**Risks**
- Same localization/wording and timeout fragility as `run1.exp`.
- If default display format changes, regex expectations fail even if behavior is correct.

**Study notes**
- Complements `run1.exp` by testing idempotent “accept current settings” flow, which is important for operator-driven workflows.

