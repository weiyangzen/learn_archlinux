# Research: sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser11

Source group: `group-004577-d67f167b179e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser1`
- **Purpose:** Baseline expected `chage -l` style output for a normal account with no expiry.
- **Important symbols/configuration:** `Last password change: Jul 27, 2005`, `max days: 99999`, warning `7`, all expiry states `never`.
- **Dependencies:** Tied to `chage` date/aging formatting and locale-stable English strings.
- **Integration role:** Golden test fixture for “standard aging defaults” path.
- **Risks:** Any formatting/date localization change will break strict text comparison.
- **Study notes:** Serves as a reference point for many variant fixtures.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser10`
- **Purpose:** Expected output for account with disabled maximum password age.
- **Important symbols/configuration:** `Maximum number of days ...: -1` (sentinel), other fields mostly baseline.
- **Dependencies:** Correct interpretation/rendering of `-1` sentinel as numeric in this field.
- **Integration role:** Verifies special-case max-age handling distinct from large finite values.
- **Risks:** Confusion between `-1` and `never` display semantics across fields.
- **Study notes:** Compare directly with `myuser1` to isolate max-age sentinel behavior.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser11`
- **Purpose:** Expected output for fully unset/indefinite aging metadata.
- **Important symbols/configuration:** `Last password change: never`; min/max/warn all `-1`; all expiry fields `never`.
- **Dependencies:** Parser/formatter behavior for “unset” values across multiple fields.
- **Integration role:** Edge-case fixture for all-sentinel/uninitialized account aging state.
- **Risks:** Different code paths may map unset values inconsistently (`never` vs numeric `-1`).
- **Study notes:** Important for regressions in shadow field defaulting logic.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser2`
- **Purpose:** Expected output for non-default finite aging configuration.
- **Important symbols/configuration:** `Last change: Jul 28, 2005`; `min: 1`, `max: 99996`, warning `5`.
- **Dependencies:** Date arithmetic and direct rendering of non-default aging limits.
- **Integration role:** Validates non-baseline numeric values are preserved in output.
- **Risks:** Off-by-one handling in day calculations or fixture drift if source aging data changes.
- **Study notes:** Good contrast with `myuser1` baseline defaults.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser3`
- **Purpose:** Fixture for explicit account expiration at epoch day 0.
- **Important symbols/configuration:** `Account expires: Jan 01, 1970`; other fields baseline-like.
- **Dependencies:** Epoch-to-date conversion and handling of boundary expiration date.
- **Integration role:** Tests date formatting for earliest common epoch boundary.
- **Risks:** Timezone/epoch interpretation differences can alter rendered date.
- **Study notes:** Paired with `myuser4` to check day-boundary behavior.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser4`
- **Purpose:** Fixture for account expiration one day after epoch.
- **Important symbols/configuration:** `Account expires: Jan 02, 1970`.
- **Dependencies:** Date conversion correctness for low absolute day counts.
- **Integration role:** Confirms day increment is rendered correctly vs epoch baseline.
- **Risks:** Same timezone/epoch conversion fragility as `myuser3`.
- **Study notes:** Useful for detecting off-by-one date conversion bugs.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser5`
- **Purpose:** Additional baseline fixture identical to standard no-expiry account profile.
- **Important symbols/configuration:** Same values as `myuser1` (e.g., `99999`, warning `7`, all `never` expiry).
- **Dependencies:** Same as baseline output formatting dependencies.
- **Integration role:** Likely tied to separate test user/input path while expecting same rendered output.
- **Risks:** Duplication can hide intent unless mapped to distinct input conditions.
- **Study notes:** Treat as baseline-equivalent; investigate paired test script for why duplicate exists.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser6`
- **Purpose:** Another baseline-equivalent fixture.
- **Important symbols/configuration:** Same observable output as `myuser1`/`myuser5`.
- **Dependencies:** Output text stability.
- **Integration role:** Supports multi-case test matrix where different sources converge to same output.
- **Risks:** Duplicate fixtures can accumulate unnoticed drift if only some are updated.
- **Study notes:** Keep synchronized with other baseline duplicates intentionally.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser7`
- **Purpose:** Fixture for finite password expiry and inactivity dates.
- **Important symbols/configuration:** `Password expires: Dec 11, 2032`; `Password inactive: Dec 12, 2032`; `max: 9999`.
- **Dependencies:** Correct computation/formatting of future expiry and inactive dates.
- **Integration role:** Verifies positive finite expiry timeline rendering (not `never`/sentinel).
- **Risks:** Date arithmetic regressions or leap-year handling can shift outputs.
- **Study notes:** Key scenario for active aging policy enforcement behavior.

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser8`
- **Purpose:** Fixture where last change is unset but aging limits are finite.
- **Important symbols/configuration:** `Last password change: never`; `max: 9999`; warning `7`.
- **Dependencies:** Mixed-state handling (unset last-change with configured policy).
- **Integration role:** Tests partial initialization path in aging metadata.
- **Risks:** Implementations may infer/change unset last-change when policy fields exist.
- **Study notes:** Useful for distinguishing “never changed” from “must change now” (`myuser9`).

### `sources/base-system/shadow/tests/chage/10_chsh-l/data/myuser9`
- **Purpose:** Fixture for forced password change state.
- **Important symbols/configuration:** First three fields show `password must be changed`; account expiry `never`.
- **Dependencies:** Special rendering path for immediate-change sentinel condition.
- **Integration role:** Validates user-facing forced-rotation messaging in `chage -l` output.
- **Risks:** This phrase is highly string-sensitive; i18n or wording changes break golden tests.
- **Study notes:** Distinct from `never`; represents urgent state rather than indefinite/unset state.

